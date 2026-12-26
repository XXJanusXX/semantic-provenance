"""Bounded execution explainability linked to the existing LENS provenance record.

Execution traces document declared software execution. They do not establish
scientific validity, evidence sufficiency, authorization, or research admission.
"""
from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass
from datetime import datetime
from enum import StrEnum
from typing import Any

from semantic_provenance import ProvenanceRecord, build_provenance_record, sha256_digest


_DIGEST = re.compile(r"[0-9a-f]{64}\\Z")


class ExecutionStatus(StrEnum):
    """Recorded execution outcome for one declared step."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    ERROR = "ERROR"
    SKIPPED = "SKIPPED"
    NOT_RUN = "NOT_RUN"


@dataclass(frozen=True, slots=True)
class ExecutionStep:
    """Privacy-minimised step record; raw inputs and outputs are not retained."""

    step_id: str
    component: str
    component_version: str
    contract_id: str
    contract_version: str
    status: ExecutionStatus
    input_digest: str
    output_digest: str
    error_codes: tuple[str, ...] = ()
    provenance_record_digest: str | None = None

    def __post_init__(self) -> None:
        for field in (
            "step_id", "component", "component_version", "contract_id", "contract_version"
        ):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field} must be non-empty text")
        if not isinstance(self.status, ExecutionStatus):
            raise TypeError("status must be an ExecutionStatus")
        for field in ("input_digest", "output_digest"):
            if not isinstance(getattr(self, field), str) or not _DIGEST.fullmatch(
                getattr(self, field)
            ):
                raise ValueError(f"{field} must be a lowercase SHA-256 digest")
        if self.provenance_record_digest is not None and not _DIGEST.fullmatch(
            self.provenance_record_digest
        ):
            raise ValueError("provenance_record_digest must be a lowercase SHA-256 digest")
        if not isinstance(self.error_codes, tuple) or any(
            not isinstance(code, str) or not code.strip() for code in self.error_codes
        ):
            raise ValueError("error_codes must be a tuple of non-empty strings")


@dataclass(frozen=True, slots=True)
class ResearchExecutionTrace:
    """Ordered execution summary bound to one existing LENS provenance record."""

    schema_version: str
    execution_id: str
    runner_id: str
    runner_version: str
    steps: tuple[ExecutionStep, ...]
    input_manifest_digest: str
    output_manifest_digest: str
    provenance_record: ProvenanceRecord


@dataclass(frozen=True, slots=True)
class ExecutionTraceVerification:
    """Integrity and structural checks; never a scientific validity judgement."""

    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


def _required_text(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value


def _trace_payload(
    execution_id: str,
    runner_id: str,
    runner_version: str,
    steps: tuple[ExecutionStep, ...],
    input_manifest_digest: str,
    output_manifest_digest: str,
) -> dict[str, Any]:
    return {
        "schema_version": "0.1.0",
        "execution_id": execution_id,
        "runner_id": runner_id,
        "runner_version": runner_version,
        "steps": [
            asdict(step)
            | {"status": step.status.value, "error_codes": list(step.error_codes)}
            for step in steps
        ],
        "input_manifest_digest": input_manifest_digest,
        "output_manifest_digest": output_manifest_digest,
    }


def build_research_execution_trace(
    *,
    execution_id: str,
    runner_id: str,
    runner_version: str,
    steps: Iterable[ExecutionStep],
    input_manifest: Mapping[str, Any],
    output_manifest: Mapping[str, Any],
    agent: str,
    previous_record: ProvenanceRecord | None = None,
    created_at: datetime | None = None,
) -> ResearchExecutionTrace:
    """Build an explainability trace using the existing provenance record contract.

    Manifest contents are represented by digests only. Step order is execution
    order and is intentionally preserved rather than sorted.
    """
    execution_id = _required_text(execution_id, "execution_id")
    runner_id = _required_text(runner_id, "runner_id")
    runner_version = _required_text(runner_version, "runner_version")
    if not isinstance(input_manifest, Mapping) or not isinstance(output_manifest, Mapping):
        raise TypeError("input_manifest and output_manifest must be mappings")
    ordered_steps = tuple(steps)
    if not ordered_steps or any(not isinstance(step, ExecutionStep) for step in ordered_steps):
        raise ValueError("at least one valid ExecutionStep is required")
    step_ids = [step.step_id for step in ordered_steps]
    if len(step_ids) != len(set(step_ids)):
        raise ValueError("execution step IDs must be unique")
    input_digest = sha256_digest(dict(input_manifest))
    output_digest = sha256_digest(dict(output_manifest))
    trace_payload = _trace_payload(
        execution_id, runner_id, runner_version, ordered_steps, input_digest, output_digest
    )
    record = build_provenance_record(
        record_id=f"execution:{execution_id}",
        activity="research_execution_trace",
        input_value={"input_manifest_digest": input_digest},
        output_value=trace_payload,
        agent=agent,
        previous_record=previous_record,
        metadata={
            "execution_trace_schema": "0.1.0",
            "execution_id": execution_id,
            "step_count": len(ordered_steps),
            "limitations": [
                "software execution trace only",
                "not scientific validation",
                "not authorization or evidence admission",
            ],
        },
        created_at=created_at,
    )
    return ResearchExecutionTrace(
        "0.1.0", execution_id, runner_id, runner_version, ordered_steps,
        input_digest, output_digest, record
    )


def verify_research_execution_trace(
    trace: ResearchExecutionTrace,
) -> ExecutionTraceVerification:
    """Verify trace/record binding and structural integrity without rerunning steps."""
    errors: list[str] = []
    if trace.schema_version != "0.1.0":
        errors.append("UNSUPPORTED_EXECUTION_TRACE_SCHEMA")
    if not trace.steps:
        errors.append("EXECUTION_TRACE_EMPTY")
    step_ids = [step.step_id for step in trace.steps]
    if len(step_ids) != len(set(step_ids)):
        errors.append("DUPLICATE_EXECUTION_STEP_ID")
    for field in ("input_manifest_digest", "output_manifest_digest"):
        if not isinstance(getattr(trace, field), str) or not _DIGEST.fullmatch(
            getattr(trace, field)
        ):
            errors.append(f"INVALID_{field.upper()}")
    payload = _trace_payload(
        trace.execution_id, trace.runner_id, trace.runner_version, trace.steps,
        trace.input_manifest_digest, trace.output_manifest_digest
    )
    record = trace.provenance_record
    if record.activity != "research_execution_trace":
        errors.append("PROVENANCE_ACTIVITY_MISMATCH")
    if record.record_id != f"execution:{trace.execution_id}":
        errors.append("PROVENANCE_RECORD_ID_MISMATCH")
    if record.output_digest != sha256_digest(payload):
        errors.append("PROVENANCE_OUTPUT_DIGEST_MISMATCH")
    if record.input_digest != sha256_digest(
        {"input_manifest_digest": trace.input_manifest_digest}
    ):
        errors.append("PROVENANCE_INPUT_DIGEST_MISMATCH")
    if record.metadata.get("execution_id") != trace.execution_id:
        errors.append("PROVENANCE_EXECUTION_ID_MISMATCH")
    if record.metadata.get("step_count") != len(trace.steps):
        errors.append("PROVENANCE_STEP_COUNT_MISMATCH")
    if sha256_digest(record.payload()) != record.record_digest:
        errors.append("PROVENANCE_RECORD_DIGEST_MISMATCH")
    return ExecutionTraceVerification(tuple(dict.fromkeys(errors)))


__all__ = [
    "ExecutionStatus",
    "ExecutionStep",
    "ExecutionTraceVerification",
    "ResearchExecutionTrace",
    "build_research_execution_trace",
    "verify_research_execution_trace",
]

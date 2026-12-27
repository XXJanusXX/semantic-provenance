"""Assemble a complete, explicitly synthetic B3 execution evidence envelope."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

from b3_model_pipeline import B3ModelDevelopmentResult, B3SyntheticModelPipeline
from ollama_adapter import OllamaChatAdapter
from ollama_execution_evidence import build_b1_execution_evidence
from semantic_provenance import sha256_digest
from synthetic_cases import SyntheticBoundaryCase


class B3SyntheticExecutionError(ValueError):
    """Raised when synthetic B3 execution evidence cannot be assembled safely."""

@dataclass(frozen=True, slots=True)
class B3SyntheticExecutionResult:
    pipeline_result: B3ModelDevelopmentResult
    evidence_envelope: dict[str, Any]

def _require_digest(name: str, value: str) -> None:
    if not isinstance(value, str) or len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
        raise B3SyntheticExecutionError(f"{name} must be a lowercase SHA-256 digest")

def _timestamp(name: str, value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise B3SyntheticExecutionError(f"{name} must be a non-empty ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise B3SyntheticExecutionError(f"{name} must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise B3SyntheticExecutionError(f"{name} must include a timezone")
    return parsed

class B3SyntheticExecutionOrchestrator:
    """Run one registered synthetic fixture and assemble its v0.2 envelope."""
    RUNNER_ID = "lens-b3-synthetic-orchestrator"
    RUNNER_VERSION = "0.1.0"
    ADAPTER_ID = "ollama-chat-adapter"
    ADAPTER_VERSION = "0.1.0"
    VALIDATOR_VERSION = "semantic-validation/0.1.0"
    RECONCILIATION_VERSION = "semantic-reconciliation/0.1.0"

    def __init__(self, schema: Mapping[str, Any]) -> None:
        if not isinstance(schema, Mapping):
            raise B3SyntheticExecutionError("execution evidence schema must be an object")
        Draft202012Validator.check_schema(schema)
        self._schema = dict(schema)
        self._pipeline = B3SyntheticModelPipeline()

    def run_case(
        self, case: SyntheticBoundaryCase, *, adapter: OllamaChatAdapter,
        task_instruction: str, system_instruction: str,
        semantic_schema: Mapping[str, Any], invariant_registry: Mapping[str, Any],
        invariant_registry_schema: Mapping[str, Any], execution_id: str,
        comparison_pair_id: str, source_revision: str, dataset_manifest_digest: str,
        environment_digest: str, configuration_digest: str, started_at: str, completed_at: str,
    ) -> B3SyntheticExecutionResult:
        if not isinstance(execution_id, str) or not execution_id.strip():
            raise B3SyntheticExecutionError("execution_id must be non-empty")
        if not isinstance(comparison_pair_id, str) or not comparison_pair_id.strip():
            raise B3SyntheticExecutionError("comparison_pair_id must be non-empty")
        if not isinstance(source_revision, str) or len(source_revision) not in {40, 64} or any(
            c not in "0123456789abcdef" for c in source_revision
        ):
            raise B3SyntheticExecutionError("source_revision must be a lowercase Git SHA")
        for name, value in (
            ("dataset_manifest_digest", dataset_manifest_digest),
            ("environment_digest", environment_digest),
            ("configuration_digest", configuration_digest),
        ):
            _require_digest(name, value)
        started = _timestamp("started_at", started_at)
        completed = _timestamp("completed_at", completed_at)
        if completed < started:
            raise B3SyntheticExecutionError("completed_at cannot precede started_at")
        if not isinstance(semantic_schema, Mapping):
            raise B3SyntheticExecutionError("semantic_schema must be an object")
        if not isinstance(invariant_registry, Mapping):
            raise B3SyntheticExecutionError("invariant_registry must be an object")

        pipeline_result = self._pipeline.run_case(
            case, adapter=adapter, task_instruction=task_instruction,
            system_instruction=system_instruction, semantic_schema=dict(semantic_schema),
            invariant_registry=dict(invariant_registry),
            invariant_registry_schema=dict(invariant_registry_schema),
            comparison_pair_id=comparison_pair_id,
        )
        identity = adapter.model_identity
        if identity is None:
            raise B3SyntheticExecutionError("resolved Ollama model identity is required")
        model_binding = build_b1_execution_evidence(
            execution_id=execution_id, identity=identity, transform=pipeline_result.transform,
        )
        pipeline_payload = pipeline_result.to_evidence_dict()
        pipeline_digest = sha256_digest(pipeline_payload)
        artifacts = list(model_binding["artifacts"])
        for role, digest in (
            ("b3-pipeline-result", pipeline_digest),
            ("semantic-source", pipeline_result.source_digest),
            ("semantic-target", pipeline_result.target_digest),
        ):
            artifacts.append({
                "artifact_id": f"{execution_id}:{role}", "role": role, "sha256": digest,
                "media_type": "application/json", "locator": f"urn:sha256:{digest}",
            })
        envelope: dict[str, Any] = {
            "schema_version": "0.2.0", "execution_id": execution_id, "condition_id": "B3",
            "case_id": pipeline_result.case_id, "comparison_pair_id": comparison_pair_id,
            "source_revision": source_revision, "dataset_manifest_digest": dataset_manifest_digest,
            "environment_digest": environment_digest, "configuration_digest": configuration_digest,
            "runner": {
                "runner_id": self.RUNNER_ID, "runner_version": self.RUNNER_VERSION,
                "adapter_id": self.ADAPTER_ID, "adapter_version": self.ADAPTER_VERSION,
            },
            "started_at": started_at, "completed_at": completed_at, "status": "COMPLETED",
            "confirmatory": False, "attempt_number": 1, "model": model_binding["model"],
            "lens": {
                "semantic_contract_digest": sha256_digest(dict(semantic_schema)),
                "invariant_registry_digest": pipeline_result.registry_report.registry_digest,
                "validator_version": self.VALIDATOR_VERSION,
                "reconciliation_version": self.RECONCILIATION_VERSION,
            },
            "artifacts": artifacts,
        }
        errors = sorted(
            Draft202012Validator(self._schema, format_checker=FormatChecker()).iter_errors(envelope),
            key=lambda error: list(error.absolute_path),
        )
        if errors:
            first = errors[0]
            location = "$" + "".join(
                f"[{part}]" if isinstance(part, int) else f".{part}" for part in first.absolute_path
            )
            raise B3SyntheticExecutionError(
                f"assembled evidence envelope violates schema at {location}: {first.message}"
            )
        return B3SyntheticExecutionResult(pipeline_result, envelope)

__all__ = ["B3SyntheticExecutionError", "B3SyntheticExecutionOrchestrator", "B3SyntheticExecutionResult"]

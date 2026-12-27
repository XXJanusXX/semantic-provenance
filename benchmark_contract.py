"""Deterministic benchmark contracts with explicit ground-truth separation.

This module records reproducible benchmark inputs and outcomes. It does not
perform confirmatory statistical analysis or authorise experiment execution.
"""
from __future__ import annotations

import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from semantic_provenance import InvariantStatus, sha256_digest


class BenchmarkSplit(StrEnum):
    DEVELOPMENT = "DEVELOPMENT"
    VALIDATION = "VALIDATION"
    HELD_OUT = "HELD_OUT"


class CaseExecutionStatus(StrEnum):
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


@dataclass(frozen=True, slots=True)
class GroundTruthLabel:
    invariant_id: str
    status: InvariantStatus
    adjudication_ref: str

    def __post_init__(self) -> None:
        if not isinstance(self.invariant_id, str) or not self.invariant_id.strip():
            raise ValueError("ground-truth invariant_id must be a non-empty string")
        if not isinstance(self.status, InvariantStatus):
            raise TypeError("ground-truth status must be an InvariantStatus value")
        if not isinstance(self.adjudication_ref, str) or not self.adjudication_ref.strip():
            raise ValueError("adjudication_ref must be a non-empty string")


@dataclass(frozen=True, slots=True)
class BenchmarkCase:
    case_id: str
    condition_id: str
    split: BenchmarkSplit
    source_record: Mapping[str, Any]
    transformed_record: Mapping[str, Any]
    ground_truth: tuple[GroundTruthLabel, ...]
    metadata: Mapping[str, Any]

    def __post_init__(self) -> None:
        if not isinstance(self.case_id, str) or not self.case_id.strip():
            raise ValueError("case_id must be a non-empty string")
        if not isinstance(self.condition_id, str) or not self.condition_id.strip():
            raise ValueError("condition_id must be a non-empty string")
        if not isinstance(self.split, BenchmarkSplit):
            raise TypeError("split must be a BenchmarkSplit value")
        if not isinstance(self.source_record, Mapping) or not isinstance(
            self.transformed_record, Mapping
        ):
            raise TypeError("source_record and transformed_record must be mappings")
        label_ids = [label.invariant_id for label in self.ground_truth]
        if len(label_ids) != len(set(label_ids)):
            raise ValueError("duplicate ground-truth invariant IDs")


@dataclass(frozen=True, slots=True)
class DatasetManifest:
    schema_version: str
    dataset_id: str
    dataset_version: str
    license_id: str
    source_citations: tuple[str, ...]
    source_references: tuple[Mapping[str, str], ...]
    source_registry_digest: str
    case_ids: tuple[str, ...]
    case_digests: tuple[tuple[str, str], ...]
    manifest_digest: str


@dataclass(frozen=True, slots=True)
class ExperimentManifest:
    schema_version: str
    experiment_id: str
    protocol_version: str
    sap_version: str
    code_revision: str
    dataset_digest: str
    condition_id: str
    environment: Mapping[str, str]
    seed: int
    created_at: str
    manifest_digest: str


@dataclass(frozen=True, slots=True)
class CaseOutcome:
    case_id: str
    status: CaseExecutionStatus
    predictions: Mapping[str, str]
    ground_truth: Mapping[str, str]
    agreement_count: int
    compared_count: int
    error_type: str | None = None


@dataclass(frozen=True, slots=True)
class BenchmarkRun:
    schema_version: str
    run_id: str
    dataset_digest: str
    experiment_digest: str
    outcomes: tuple[CaseOutcome, ...]
    results_digest: str


def _require_non_empty(value: str, label: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")


def _digest_payload(payload: Mapping[str, Any]) -> str:
    return sha256_digest(dict(payload))


def _validated_source_registry(
    source_register: Mapping[str, Any],
) -> dict[str, Mapping[str, Any]]:
    """Validate a parsed source-register document and index entries by source_id."""
    if not isinstance(source_register, Mapping):
        raise TypeError("source_register must be a mapping")
    if source_register.get("schema_version") != "0.1.0":
        raise ValueError("source register schema_version must be 0.1.0")
    entries = source_register.get("sources")
    if not isinstance(entries, list) or not entries:
        raise ValueError("source register must contain a non-empty sources array")
    indexed: dict[str, Mapping[str, Any]] = {}
    for entry in entries:
        if not isinstance(entry, Mapping):
            raise ValueError("every source register entry must be an object")
        source_id = entry.get("source_id")
        citation = entry.get("citation")
        status = entry.get("status")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source register entry is missing source_id")
        if source_id in indexed:
            raise ValueError(f"duplicate source register ID: {source_id}")
        if not isinstance(citation, str) or not citation.strip():
            raise ValueError(f"source register entry {source_id} is missing citation")
        if status not in {"candidate", "admitted", "excluded", "synthetic-fixture", "reference-only"}:
            raise ValueError(f"source register entry {source_id} has invalid status: {status!r}")
        indexed[source_id] = entry
    return indexed


def _resolve_case_source_reference(
    case: BenchmarkCase,
    source_registry: Mapping[str, Mapping[str, Any]],
) -> tuple[str, str, str]:
    reference = case.metadata.get("source_reference")
    if not isinstance(reference, Mapping):
        raise ValueError(f"case {case.case_id} is missing metadata.source_reference")
    source_id = reference.get("source_id")
    record_id = reference.get("record_id")
    citation = reference.get("citation")
    if not all(isinstance(value, str) and value.strip() for value in (source_id, record_id, citation)):
        raise ValueError(
            f"case {case.case_id} source_reference requires source_id, record_id and citation"
        )
    registered = source_registry.get(source_id)
    if registered is None:
        raise ValueError(f"case {case.case_id} references unregistered source: {source_id}")
    if registered["status"] not in {"admitted", "synthetic-fixture"}:
        raise ValueError(
            f"source {source_id} is not admitted for benchmark use (status={registered['status']!r})"
        )
    if registered["citation"] != citation:
        raise ValueError(
            f"case {case.case_id} citation does not match source register entry {source_id}"
        )
    return source_id, record_id, citation


def build_dataset_manifest(
    cases: Sequence[BenchmarkCase],
    *,
    dataset_id: str,
    dataset_version: str,
    license_id: str,
    source_citations: Sequence[str],
    source_register: Mapping[str, Any],
) -> DatasetManifest:
    _require_non_empty(dataset_id, "dataset_id")
    _require_non_empty(dataset_version, "dataset_version")
    _require_non_empty(license_id, "license_id")
    if any(not isinstance(citation, str) or not citation.strip() for citation in source_citations):
        raise ValueError("source_citations must contain non-empty strings")
    if len(source_citations) != len(set(source_citations)):
        raise ValueError("duplicate source citations")
    source_registry = _validated_source_registry(source_register)
    ordered = sorted(cases, key=lambda case: case.case_id)
    if not ordered:
        raise ValueError("dataset manifest requires at least one benchmark case")
    resolved_references = sorted(
        {_resolve_case_source_reference(case, source_registry) for case in ordered}
    )
    source_references = tuple(
        {"source_id": source_id, "record_id": record_id, "citation": citation}
        for source_id, record_id, citation in resolved_references
    )
    resolved_citations = sorted({reference["citation"] for reference in source_references})
    if resolved_citations != sorted(source_citations):
        raise ValueError(
            "source_citations must exactly match citations resolved from case source references"
        )
    ids = [case.case_id for case in ordered]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate benchmark case IDs")
    case_digests = []
    for case in ordered:
        case_payload = {
            "case_id": case.case_id,
            "condition_id": case.condition_id,
            "split": case.split.value,
            "source_record": dict(case.source_record),
            "transformed_record": dict(case.transformed_record),
            "ground_truth": [
                {
                    "invariant_id": label.invariant_id,
                    "status": label.status.value,
                    "adjudication_ref": label.adjudication_ref,
                }
                for label in case.ground_truth
            ],
            "metadata": dict(case.metadata),
        }
        case_digests.append((case.case_id, sha256_digest(case_payload)))
    payload = {
        "schema_version": "0.1.0",
        "dataset_id": dataset_id,
        "dataset_version": dataset_version,
        "license_id": license_id,
        "source_citations": resolved_citations,
        "source_references": [dict(item) for item in source_references],
        "source_registry_digest": _digest_payload(source_register),
        "case_ids": ids,
        "case_digests": [list(item) for item in case_digests],
    }
    return DatasetManifest(
        schema_version=payload["schema_version"],
        dataset_id=dataset_id,
        dataset_version=dataset_version,
        license_id=license_id,
        source_citations=tuple(payload["source_citations"]),
        source_references=source_references,
        source_registry_digest=payload["source_registry_digest"],
        case_ids=tuple(ids),
        case_digests=tuple(case_digests),
        manifest_digest=_digest_payload(payload),
    )


def build_experiment_manifest(
    *,
    experiment_id: str,
    protocol_version: str,
    sap_version: str,
    code_revision: str,
    dataset_digest: str,
    condition_id: str,
    environment: Mapping[str, str],
    seed: int,
    created_at: datetime | None = None,
) -> ExperimentManifest:
    for label, value in (
        ("experiment_id", experiment_id),
        ("protocol_version", protocol_version),
        ("sap_version", sap_version),
        ("condition_id", condition_id),
    ):
        _require_non_empty(value, label)
    if not re.fullmatch(r"[0-9a-f]{40}", code_revision):
        raise ValueError("code_revision must be a 40-character lowercase Git commit SHA")
    if not re.fullmatch(r"[0-9a-f]{64}", dataset_digest):
        raise ValueError("dataset_digest must be a 64-character lowercase SHA-256 digest")
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("seed must be a non-negative integer")
    if not all(
        isinstance(key, str) and isinstance(value, str)
        for key, value in environment.items()
    ):
        raise TypeError("environment must map string keys to string values")
    timestamp = created_at or datetime.now(UTC)
    if timestamp.tzinfo is None:
        raise ValueError("created_at must be timezone-aware")
    payload = {
        "schema_version": "0.1.0",
        "experiment_id": experiment_id,
        "protocol_version": protocol_version,
        "sap_version": sap_version,
        "code_revision": code_revision,
        "dataset_digest": dataset_digest,
        "condition_id": condition_id,
        "environment": dict(sorted(environment.items())),
        "seed": seed,
        "created_at": timestamp.astimezone(UTC).isoformat().replace("+00:00", "Z"),
    }
    return ExperimentManifest(**payload, manifest_digest=_digest_payload(payload))


def verify_dataset_manifest(
    cases: Sequence[BenchmarkCase],
    manifest: DatasetManifest,
    source_register: Mapping[str, Any],
) -> bool:
    """Recompute case and dataset digests to detect changed benchmark inputs."""
    rebuilt = build_dataset_manifest(
        cases,
        dataset_id=manifest.dataset_id,
        dataset_version=manifest.dataset_version,
        license_id=manifest.license_id,
        source_citations=manifest.source_citations,
        source_register=source_register,
    )
    return (
        rebuilt.schema_version == manifest.schema_version
        and rebuilt.manifest_digest == manifest.manifest_digest
        and rebuilt.case_digests == manifest.case_digests
        and rebuilt.case_ids == manifest.case_ids
    )


def verify_experiment_manifest(manifest: ExperimentManifest) -> bool:
    """Recompute the experiment manifest digest from its declared fields."""
    payload = {
        "schema_version": manifest.schema_version,
        "experiment_id": manifest.experiment_id,
        "protocol_version": manifest.protocol_version,
        "sap_version": manifest.sap_version,
        "code_revision": manifest.code_revision,
        "dataset_digest": manifest.dataset_digest,
        "condition_id": manifest.condition_id,
        "environment": dict(sorted(manifest.environment.items())),
        "seed": manifest.seed,
        "created_at": manifest.created_at,
    }
    return _digest_payload(payload) == manifest.manifest_digest


def run_benchmark(
    cases: Sequence[BenchmarkCase],
    *,
    dataset_manifest: DatasetManifest,
    experiment_manifest: ExperimentManifest,
    evaluator: Callable[
        [Mapping[str, Any], Mapping[str, Any]], Mapping[str, InvariantStatus]
    ],
    run_id: str,
    source_register: Mapping[str, Any],
) -> BenchmarkRun:
    """Run development/validation fixtures only; held-out execution is prohibited.

    This generic contract runner has no institutional authorization verifier and
    must never be used for held-out or confirmatory cases. A separately reviewed
    authorized execution pathway is required before those cases can run.
    """
    _require_non_empty(run_id, "run_id")
    if any(case.split is BenchmarkSplit.HELD_OUT for case in cases):
        raise PermissionError(
            "generic benchmark runner is development-only; HELD_OUT execution "
            "requires a separately authorized execution pathway"
        )
    if not verify_dataset_manifest(cases, dataset_manifest, source_register):
        raise ValueError("benchmark cases do not match the dataset manifest digest")
    if not verify_experiment_manifest(experiment_manifest):
        raise ValueError("experiment manifest digest is invalid")
    if experiment_manifest.dataset_digest != dataset_manifest.manifest_digest:
        raise ValueError("experiment manifest references a different dataset digest")
    ordered = sorted(cases, key=lambda case: case.case_id)
    case_ids = [case.case_id for case in ordered]
    if len(case_ids) != len(set(case_ids)):
        raise ValueError("duplicate benchmark case IDs")
    if tuple(case_ids) != dataset_manifest.case_ids:
        raise ValueError("cases do not match the dataset manifest case inventory")

    outcomes: list[CaseOutcome] = []
    for case in ordered:
        if case.condition_id != experiment_manifest.condition_id:
            raise ValueError(f"case condition mismatch: {case.case_id}")
        truth = {label.invariant_id: label.status.value for label in case.ground_truth}
        try:
            predicted = evaluator(case.source_record, case.transformed_record)
            if not isinstance(predicted, Mapping):
                raise TypeError("evaluator must return a mapping of invariant IDs to statuses")
            if not all(
                isinstance(key, str) and isinstance(value, InvariantStatus)
                for key, value in predicted.items()
            ):
                raise TypeError("predictions must map string IDs to InvariantStatus values")
            unexpected = sorted(set(predicted) - set(truth))
            if unexpected:
                raise ValueError(f"predictions contain undeclared ground-truth IDs: {unexpected}")
            prediction_values = {key: value.value for key, value in sorted(predicted.items())}
            agreements = sum(prediction_values.get(key) == value for key, value in truth.items())
            outcomes.append(
                CaseOutcome(
                    case_id=case.case_id,
                    status=CaseExecutionStatus.COMPLETED,
                    predictions=prediction_values,
                    ground_truth=truth,
                    agreement_count=agreements,
                    compared_count=len(truth),
                )
            )
        except Exception as exc:
            outcomes.append(
                CaseOutcome(
                    case_id=case.case_id,
                    status=CaseExecutionStatus.FAILED,
                    predictions={},
                    ground_truth=truth,
                    agreement_count=0,
                    compared_count=len(truth),
                    error_type=type(exc).__name__,
                )
            )
    payload = {
        "schema_version": "0.1.0",
        "run_id": run_id,
        "dataset_digest": dataset_manifest.manifest_digest,
        "experiment_digest": experiment_manifest.manifest_digest,
        "outcomes": [asdict(outcome) for outcome in outcomes],
    }
    return BenchmarkRun(
        schema_version=payload["schema_version"],
        run_id=run_id,
        dataset_digest=dataset_manifest.manifest_digest,
        experiment_digest=experiment_manifest.manifest_digest,
        outcomes=tuple(outcomes),
        results_digest=_digest_payload(payload),
    )


__all__ = [
    "BenchmarkCase",
    "BenchmarkRun",
    "BenchmarkSplit",
    "CaseExecutionStatus",
    "CaseOutcome",
    "DatasetManifest",
    "ExperimentManifest",
    "GroundTruthLabel",
    "build_dataset_manifest",
    "build_experiment_manifest",
    "run_benchmark",
    "verify_dataset_manifest",
    "verify_experiment_manifest",
]

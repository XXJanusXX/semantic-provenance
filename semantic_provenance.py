"""Semantic preservation, canonicalization and provenance primitives."""
from __future__ import annotations

import hashlib
import json
import math
import unicodedata
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any


class InvariantStatus(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INTRODUCED = "INTRODUCED"


@dataclass(frozen=True, slots=True)
class InvariantDefinition:
    invariant_id: str
    description: str
    semantic_path: str
    criticality: str = "REQUIRED"
    comparison: str = "EXACT"
    tolerance: float | None = None

    def __post_init__(self) -> None:
        fields = (self.invariant_id, self.description, self.semantic_path)
        if not all(isinstance(value, str) and value.strip() for value in fields):
            raise ValueError(
                "invariant ID, description and semantic path must be non-empty strings"
            )
        if self.criticality not in {"REQUIRED", "OPTIONAL"}:
            raise ValueError("criticality must be REQUIRED or OPTIONAL")
        if self.comparison not in {"EXACT", "SET_EQUAL", "NUMERIC_TOLERANCE"}:
            raise ValueError("comparison must be EXACT, SET_EQUAL or NUMERIC_TOLERANCE")
        if self.comparison == "NUMERIC_TOLERANCE":
            if (
                isinstance(self.tolerance, bool)
                or not isinstance(self.tolerance, (int, float))
                or not math.isfinite(self.tolerance)
                or self.tolerance < 0
            ):
                raise ValueError("NUMERIC_TOLERANCE requires a finite non-negative tolerance")
        elif self.tolerance is not None:
            raise ValueError("tolerance is only valid with NUMERIC_TOLERANCE")


@dataclass(frozen=True, slots=True)
class InvariantObservation:
    invariant_id: str
    status: InvariantStatus
    source_value: Any = None
    target_value: Any = None
    rationale: str = ""
    evidence_ref: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.invariant_id, str) or not self.invariant_id.strip():
            raise ValueError("observation invariant ID must be a non-empty string")
        if not isinstance(self.status, InvariantStatus):
            raise TypeError("observation status must be an InvariantStatus value")
        if not isinstance(self.rationale, str):
            raise ValueError("observation rationale must be a string")
        if self.evidence_ref is not None and not isinstance(self.evidence_ref, str):
            raise ValueError("observation evidence_ref must be a string or None")


@dataclass(frozen=True, slots=True)
class EvaluationReport:
    total: int
    applicable: int
    passed: int
    failed: int
    unknown: int
    not_applicable: int
    semantic_fidelity: float | None
    semantic_loss: float | None
    observations: tuple[InvariantObservation, ...]
    critical_failed: int = 0
    introduced: int = 0

    @property
    def has_material_failure(self) -> bool:
        return self.failed > 0

    @property
    def has_critical_failure(self) -> bool:
        return self.critical_failed > 0

    @property
    def has_introduced_information(self) -> bool:
        return self.introduced > 0

    @property
    def metric_unknown(self) -> int:
        """Metric-spec UNKNOWN count, including non-applicable diagnostic states."""
        return self.unknown + self.not_applicable


def _normalise(value: Any, path: str = "$") -> Any:
    if value is None or isinstance(value, (bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"non-finite number at {path}")
        return value
    if isinstance(value, str):
        return unicodedata.normalize("NFC", value)
    if isinstance(value, list):
        return [_normalise(item, f"{path}[{index}]") for index, item in enumerate(value)]
    if isinstance(value, dict):
        result: dict[str, Any] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"non-string object key at {path}")
            normalized_key = unicodedata.normalize("NFC", key)
            if normalized_key in result:
                raise ValueError(f"duplicate object key after Unicode normalization at {path}")
            result[normalized_key] = _normalise(item, f"{path}.{normalized_key}")
        return result
    raise ValueError(f"unsupported JSON type at {path}: {type(value).__name__}")


def canonical_bytes(value: Any) -> bytes:
    """Constrained repository JSON profile; not a full RFC 8785/JCS implementation."""
    return json.dumps(
        _normalise(value),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def sha256_digest(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def compare_invariant_values(
    definition: InvariantDefinition,
    source_value: Any,
    target_value: Any,
    *,
    source_present: bool = True,
    target_present: bool = True,
    evidence_ref: str | None = None,
) -> InvariantObservation:
    """Compare structured values without inferring natural-language equivalence."""
    if not source_present or not target_present:
        return InvariantObservation(
            definition.invariant_id,
            InvariantStatus.UNKNOWN,
            source_value=source_value,
            target_value=target_value,
            rationale="Source or target value is unavailable.",
            evidence_ref=evidence_ref,
        )

    if definition.comparison == "EXACT":
        equivalent = canonical_bytes(source_value) == canonical_bytes(target_value)
    elif definition.comparison == "SET_EQUAL":
        if not isinstance(source_value, list) or not isinstance(target_value, list):
            equivalent = False
        else:
            equivalent = {
                canonical_bytes(item) for item in source_value
            } == {canonical_bytes(item) for item in target_value}
    else:
        numeric_values = (source_value, target_value)
        if any(
            isinstance(value, bool) or not isinstance(value, (int, float))
            for value in numeric_values
        ):
            equivalent = False
        else:
            equivalent = (
                math.isfinite(source_value)
                and math.isfinite(target_value)
                and abs(source_value - target_value) <= definition.tolerance
            )

    return InvariantObservation(
        definition.invariant_id,
        InvariantStatus.PASS if equivalent else InvariantStatus.FAIL,
        source_value=source_value,
        target_value=target_value,
        rationale=(
            f"Values satisfy {definition.comparison} comparison."
            if equivalent
            else f"Values do not satisfy {definition.comparison} comparison."
        ),
        evidence_ref=evidence_ref,
    )


def evaluate_invariants(
    definitions: Iterable[InvariantDefinition],
    observations: Iterable[InvariantObservation],
) -> EvaluationReport:
    defs = list(definitions)
    obs = list(observations)
    definition_ids = [item.invariant_id for item in defs]
    observation_ids = [item.invariant_id for item in obs]
    if len(definition_ids) != len(set(definition_ids)):
        raise ValueError("duplicate invariant definition IDs")
    if len(observation_ids) != len(set(observation_ids)):
        raise ValueError("duplicate invariant observation IDs")
    undeclared = sorted(set(observation_ids) - set(definition_ids))
    if undeclared:
        raise ValueError(f"observations contain undeclared invariant IDs: {undeclared}")
    by_id = {item.invariant_id: item for item in obs}
    reconciled = tuple(
        by_id.get(
            definition.invariant_id,
            InvariantObservation(
                definition.invariant_id,
                InvariantStatus.UNKNOWN,
                rationale="No observation supplied for declared invariant.",
            ),
        )
        for definition in defs
    )
    passed = sum(item.status is InvariantStatus.PASS for item in reconciled)
    failed = sum(item.status is InvariantStatus.FAIL for item in reconciled)
    unknown = sum(item.status is InvariantStatus.UNKNOWN for item in reconciled)
    not_applicable = sum(item.status is InvariantStatus.NOT_APPLICABLE for item in reconciled)
    introduced = sum(item.status is InvariantStatus.INTRODUCED for item in reconciled)
    definition_by_id = {item.invariant_id: item for item in defs}
    critical_failed = sum(
        item.status is InvariantStatus.FAIL
        and definition_by_id[item.invariant_id].criticality == "REQUIRED"
        for item in reconciled
    )
    denominator = passed + failed
    return EvaluationReport(
        total=len(defs),
        applicable=denominator + unknown + introduced,
        passed=passed,
        failed=failed,
        unknown=unknown,
        not_applicable=not_applicable,
        semantic_fidelity=passed / denominator if denominator else None,
        semantic_loss=failed / denominator if denominator else None,
        observations=reconciled,
        critical_failed=critical_failed,
        introduced=introduced,
    )


@dataclass(frozen=True, slots=True)
class ProvenanceRecord:
    schema_version: str
    record_id: str
    activity: str
    input_digest: str
    output_digest: str
    previous_record_digest: str | None
    created_at: str
    agent: str
    metadata: dict[str, Any]
    record_digest: str

    def payload(self) -> dict[str, Any]:
        content = asdict(self)
        content.pop("record_digest")
        return content

    def to_dict(self) -> dict[str, Any]:
        """Return the complete JSON-serializable provenance record."""
        return asdict(self)


def build_provenance_record(
    *,
    record_id: str,
    activity: str,
    input_value: Any,
    output_value: Any,
    agent: str,
    previous_record: ProvenanceRecord | None = None,
    metadata: dict[str, Any] | None = None,
    created_at: datetime | None = None,
) -> ProvenanceRecord:
    for label, value in (("record_id", record_id), ("activity", activity), ("agent", agent)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} must be a non-empty string")
    timestamp = created_at or datetime.now(UTC)
    if timestamp.tzinfo is None:
        raise ValueError("created_at must be timezone-aware")
    payload = {
        "schema_version": "0.1.0",
        "record_id": record_id,
        "activity": activity,
        "input_digest": sha256_digest(input_value),
        "output_digest": sha256_digest(output_value),
        "previous_record_digest": previous_record.record_digest if previous_record else None,
        "created_at": timestamp.astimezone(UTC).isoformat().replace("+00:00", "Z"),
        "agent": agent,
        "metadata": metadata or {},
    }
    return ProvenanceRecord(**payload, record_digest=sha256_digest(payload))


def verify_provenance_chain(records: Iterable[ProvenanceRecord]) -> list[str]:
    chain = list(records)
    if not chain:
        return ["CHAIN_EMPTY"]
    errors: list[str] = []
    expected_previous: str | None = None
    previous_record: ProvenanceRecord | None = None
    seen: set[str] = set()
    for record in chain:
        if record.record_id in seen:
            errors.append(f"RECORD_ID_DUPLICATE:{record.record_id}")
        seen.add(record.record_id)
        if record.previous_record_digest != expected_previous:
            errors.append(f"PREVIOUS_DIGEST_MISMATCH:{record.record_id}")
        if previous_record is not None and previous_record.output_digest != record.input_digest:
            errors.append(f"DATA_FLOW_MISMATCH:{record.record_id}")
        if sha256_digest(record.payload()) != record.record_digest:
            errors.append(f"RECORD_DIGEST_MISMATCH:{record.record_id}")
        expected_previous = record.record_digest
        previous_record = record
    return errors


__all__ = [
    "EvaluationReport",
    "InvariantDefinition",
    "InvariantObservation",
    "InvariantStatus",
    "ProvenanceRecord",
    "build_provenance_record",
    "canonical_bytes",
    "compare_invariant_values",
    "evaluate_invariants",
    "sha256_digest",
    "verify_provenance_chain",
]

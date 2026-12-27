"""B4 synthetic provenance binding and integrity verification helpers.

The chain binds a B3 invariant-evaluation digest to the same synthetic case,
comparison pair, source, target and registry. Hash-chain verification does not
establish signer identity, trusted-key status, or independent attestation.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from semantic_provenance import (
    ProvenanceRecord,
    build_provenance_record,
    sha256_digest,
    verify_provenance_chain,
)


@dataclass(frozen=True, slots=True)
class B4ProvenanceEvidence:
    case_id: str
    comparison_pair_id: str
    input_digest: str
    output_digest: str
    invariant_evaluation_digest: str
    registry_digest: str
    records: tuple[ProvenanceRecord, ...]
    chain_errors: tuple[str, ...]
    evidence_scope: str = "SYNTHETIC_PROVENANCE_INTEGRITY_ONLY"

    @property
    def valid(self) -> bool:
        return not self.chain_errors

    def to_evidence_dict(self) -> dict[str, Any]:
        return {
            "case_id": self.case_id,
            "comparison_pair_id": self.comparison_pair_id,
            "input_digest": self.input_digest,
            "output_digest": self.output_digest,
            "invariant_evaluation_digest": self.invariant_evaluation_digest,
            "registry_digest": self.registry_digest,
            "records": [record.to_dict() for record in self.records],
            "chain_errors": list(self.chain_errors),
            "evidence_scope": self.evidence_scope,
            "signer_identity_authenticated": False,
        }


def _required_text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")
    return value


def _b3_binding(
    b3_evidence: Mapping[str, Any],
    *,
    case_id: str,
    comparison_pair_id: str,
    input_value: Any,
    output_value: Any,
) -> tuple[str, str, str]:
    if not isinstance(b3_evidence, Mapping):
        raise TypeError("b3_evidence must be a mapping")
    if _required_text(b3_evidence.get("case_id"), "B3 case_id") != case_id:
        raise ValueError("B3/B4 case_id mismatch")
    model_fields = b3_evidence.get("model_condition_fields")
    if not isinstance(model_fields, Mapping):
        raise ValueError("B3 model_condition_fields are required")
    if _required_text(model_fields.get("comparison_pair_id"), "B3 comparison_pair_id") != comparison_pair_id:
        raise ValueError("B3/B4 comparison_pair_id mismatch")

    source_digest = _required_text(b3_evidence.get("source_digest"), "B3 source_digest")
    target_digest = _required_text(b3_evidence.get("target_digest"), "B3 target_digest")
    if source_digest != sha256_digest(input_value):
        raise ValueError("B3 source digest does not match B4 input value")
    if target_digest != sha256_digest(output_value):
        raise ValueError("B3 target digest does not match B4 output value")

    evaluation = b3_evidence.get("invariant_evaluation")
    if not isinstance(evaluation, Mapping):
        raise ValueError("B3 invariant_evaluation evidence is required")
    registry = evaluation.get("registry")
    if not isinstance(registry, Mapping):
        raise ValueError("B3 invariant-evaluation registry identity is required")
    registry_digest = _required_text(registry.get("registry_digest"), "B3 registry_digest")
    if evaluation.get("source_digest") != source_digest:
        raise ValueError("B3 invariant-evaluation source digest mismatch")
    if evaluation.get("target_digest") != target_digest:
        raise ValueError("B3 invariant-evaluation target digest mismatch")
    if registry.get("approved") is not False:
        raise ValueError("B4 synthetic binding accepts diagnostic, non-approved B3 registry evidence only")
    return sha256_digest(dict(evaluation)), registry_digest, source_digest


def build_b4_synthetic_provenance(
    *,
    case_id: str,
    comparison_pair_id: str,
    input_value: Any,
    output_value: Any,
    b3_evidence: Mapping[str, Any],
    created_at: datetime | None = None,
) -> B4ProvenanceEvidence:
    if not isinstance(case_id, str) or not case_id.startswith("SYN-"):
        raise ValueError("B4 development provenance accepts synthetic case IDs only")
    _required_text(comparison_pair_id, "comparison_pair_id")
    invariant_digest, registry_digest, source_digest = _b3_binding(
        b3_evidence,
        case_id=case_id,
        comparison_pair_id=comparison_pair_id,
        input_value=input_value,
        output_value=output_value,
    )
    target_digest = sha256_digest(output_value)
    linkage = {
        "case_id": case_id,
        "comparison_pair_id": comparison_pair_id,
        "source_digest": source_digest,
        "target_digest": target_digest,
        "invariant_evaluation_digest": invariant_digest,
        "registry_digest": registry_digest,
    }
    timestamp = created_at or datetime(2026, 12, 27, tzinfo=UTC)
    first = build_provenance_record(
        record_id=f"{case_id}:input",
        activity="B4_SYNTHETIC_INPUT_AND_B3_EVIDENCE_CAPTURE",
        input_value=input_value,
        output_value=linkage,
        agent="lens-b4-development-harness",
        metadata={"case_id": case_id, "comparison_pair_id": comparison_pair_id},
        created_at=timestamp,
    )
    second = build_provenance_record(
        record_id=f"{case_id}:transformation",
        activity="B4_SYNTHETIC_OUTPUT_CAPTURE",
        input_value=linkage,
        output_value=output_value,
        agent="lens-b4-development-harness",
        previous_record=first,
        metadata=linkage,
        created_at=timestamp,
    )
    records = (first, second)
    return B4ProvenanceEvidence(
        case_id=case_id,
        comparison_pair_id=comparison_pair_id,
        input_digest=source_digest,
        output_digest=target_digest,
        invariant_evaluation_digest=invariant_digest,
        registry_digest=registry_digest,
        records=records,
        chain_errors=tuple(verify_provenance_chain(records)),
    )


def verify_b4_synthetic_provenance(evidence: B4ProvenanceEvidence) -> tuple[str, ...]:
    if not isinstance(evidence, B4ProvenanceEvidence):
        raise TypeError("evidence must be B4ProvenanceEvidence")
    errors = list(verify_provenance_chain(evidence.records))
    if len(evidence.records) != 2:
        errors.append("CHAIN_RECORD_COUNT_INVALID")
    else:
        first, second = evidence.records
        expected_metadata = {
            "case_id": evidence.case_id,
            "comparison_pair_id": evidence.comparison_pair_id,
            "source_digest": evidence.input_digest,
            "target_digest": evidence.output_digest,
            "invariant_evaluation_digest": evidence.invariant_evaluation_digest,
            "registry_digest": evidence.registry_digest,
        }
        if first.input_digest != evidence.input_digest:
            errors.append("INPUT_BINDING_MISMATCH")
        if second.output_digest != evidence.output_digest:
            errors.append("OUTPUT_BINDING_MISMATCH")
        if first.output_digest != second.input_digest:
            errors.append("B3_EVIDENCE_DATA_FLOW_MISMATCH")
        if second.metadata != expected_metadata:
            errors.append("B3_EVIDENCE_METADATA_MISMATCH")
        if first.metadata.get("case_id") != evidence.case_id:
            errors.append("CASE_ID_BINDING_MISMATCH")
        if first.metadata.get("comparison_pair_id") != evidence.comparison_pair_id:
            errors.append("PAIR_ID_BINDING_MISMATCH")
    return tuple(dict.fromkeys(errors))


__all__ = ["B4ProvenanceEvidence", "build_b4_synthetic_provenance", "verify_b4_synthetic_provenance"]

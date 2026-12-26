"""B4 synthetic provenance binding and integrity verification helpers.

Hash-chain verification detects alteration of represented records. It does not
establish signer identity, trusted-key status, or independent attestation.
"""
from __future__ import annotations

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
    input_digest: str
    output_digest: str
    records: tuple[ProvenanceRecord, ...]
    chain_errors: tuple[str, ...]
    evidence_scope: str = "SYNTHETIC_PROVENANCE_INTEGRITY_ONLY"

    @property
    def valid(self) -> bool:
        return not self.chain_errors

    def to_evidence_dict(self) -> dict[str, Any]:
        return {
            "input_digest": self.input_digest,
            "output_digest": self.output_digest,
            "records": [record.to_dict() for record in self.records],
            "chain_errors": list(self.chain_errors),
            "evidence_scope": self.evidence_scope,
            "signer_identity_authenticated": False,
        }


def build_b4_synthetic_provenance(
    *,
    case_id: str,
    input_value: Any,
    output_value: Any,
    created_at: datetime | None = None,
) -> B4ProvenanceEvidence:
    if not isinstance(case_id, str) or not case_id.startswith("SYN-"):
        raise ValueError("B4 development provenance accepts synthetic case IDs only")
    timestamp = created_at or datetime(2026, 12, 27, tzinfo=UTC)
    first = build_provenance_record(
        record_id=f"{case_id}:input",
        activity="B4_SYNTHETIC_INPUT_CAPTURE",
        input_value=input_value,
        output_value=input_value,
        agent="lens-b4-development-harness",
        created_at=timestamp,
    )
    second = build_provenance_record(
        record_id=f"{case_id}:transformation",
        activity="B4_SYNTHETIC_OUTPUT_CAPTURE",
        input_value=input_value,
        output_value=output_value,
        agent="lens-b4-development-harness",
        previous_record=first,
        metadata={"case_id": case_id},
        created_at=timestamp,
    )
    records = (first, second)
    return B4ProvenanceEvidence(
        input_digest=sha256_digest(input_value),
        output_digest=sha256_digest(output_value),
        records=records,
        chain_errors=tuple(verify_provenance_chain(records)),
    )


def verify_b4_synthetic_provenance(evidence: B4ProvenanceEvidence) -> tuple[str, ...]:
    if not isinstance(evidence, B4ProvenanceEvidence):
        raise TypeError("evidence must be B4ProvenanceEvidence")
    errors = list(verify_provenance_chain(evidence.records))
    if not evidence.records:
        errors.append("CHAIN_EMPTY")
    else:
        if evidence.records[0].input_digest != evidence.input_digest:
            errors.append("INPUT_BINDING_MISMATCH")
        if evidence.records[-1].output_digest != evidence.output_digest:
            errors.append("OUTPUT_BINDING_MISMATCH")
    return tuple(dict.fromkeys(errors))


__all__ = ["B4ProvenanceEvidence", "build_b4_synthetic_provenance", "verify_b4_synthetic_provenance"]

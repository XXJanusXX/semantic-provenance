"""Bind synthetic B4 provenance integrity evidence to condition manifest fields.

The helper records trust-store inventory integrity, not signer authentication.
No private key, signature, identity provider, KMS or timestamp authority is used.
"""
from __future__ import annotations

from typing import Any

from b4_synthetic_provenance import (
    B4ProvenanceEvidence,
    verify_b4_synthetic_provenance,
)
from semantic_provenance import sha256_digest
from trust_store import TrustStore, verify_trust_store


def build_b4_condition_fields(
    *,
    evidence: B4ProvenanceEvidence,
    trust_store: TrustStore,
) -> dict[str, Any]:
    """Return B4 crypto/provenance manifest fields after integrity verification."""
    if not isinstance(evidence, B4ProvenanceEvidence):
        raise TypeError("evidence must be B4ProvenanceEvidence")
    if not isinstance(trust_store, TrustStore):
        raise TypeError("trust_store must be TrustStore")
    errors = verify_b4_synthetic_provenance(evidence)
    if errors:
        raise ValueError(f"B4 provenance evidence failed verification: {list(errors)}")
    if not verify_trust_store(trust_store):
        raise ValueError("trust store digest verification failed")
    return {
        "canonicalization_profile": "LENS-CONSTRAINED-JSON-NFC-SORTED-V1",
        "digest_algorithm": "sha256",
        "provenance_schema_version": evidence.records[-1].schema_version,
        "trust_store_digest": trust_store.store_digest,
        "provenance_chain_digest": sha256_digest(
            [record.to_dict() for record in evidence.records]
        ),
        "provenance_record_count": len(evidence.records),
        "case_id": evidence.case_id,
        "comparison_pair_id": evidence.comparison_pair_id,
        "b3_invariant_evaluation_digest": evidence.invariant_evaluation_digest,
        "b3_registry_digest": evidence.registry_digest,
        "b3_source_digest": evidence.input_digest,
        "b3_target_digest": evidence.output_digest,
        "provenance_integrity_verified": True,
        "signer_identity_authenticated": False,
        "evidence_scope": evidence.evidence_scope,
    }


__all__ = ["build_b4_condition_fields"]

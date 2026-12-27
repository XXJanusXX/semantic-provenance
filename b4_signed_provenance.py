"""Bind B4 provenance chains to existing Ed25519 signatures and trust lifecycle.

A trusted key pin verifies a caller-managed key label/fingerprint association.
It does not independently authenticate a natural-person or institutional identity.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any

from b4_synthetic_provenance import B4ProvenanceEvidence, verify_b4_synthetic_provenance
from semantic_provenance import ProvenanceRecord, sha256_digest
from semantic_provenance_crypto import (
    SignatureEnvelope,
    SignatureStatus,
    sign_provenance_record,
    verify_provenance_signature,
)
from trust_store import TrustStore, verify_trust_store


class B4SignedProvenanceError(ValueError):
    """Raised when B4 signed provenance cannot be built or verified."""


@dataclass(frozen=True, slots=True)
class B4SignedProvenanceEvidence:
    records: tuple[ProvenanceRecord, ...]
    signatures: tuple[SignatureEnvelope, ...]
    trust_store_digest: str
    key_lifecycle_digest: str
    verification_time: str
    provenance: dict[str, Any]
    artifacts: tuple[dict[str, str], ...]
    evidence_scope: str = "SYNTHETIC_SIGNED_PROVENANCE_AND_TRUST_PIN_VERIFICATION_ONLY"

    def to_evidence_dict(self) -> dict[str, Any]:
        return {
            "records": [record.to_dict() for record in self.records],
            "signatures": [asdict(item) for item in self.signatures],
            "trust_store_digest": self.trust_store_digest,
            "key_lifecycle_digest": self.key_lifecycle_digest,
            "verification_time": self.verification_time,
            "provenance": dict(self.provenance),
            "artifacts": [dict(item) for item in self.artifacts],
            "evidence_scope": self.evidence_scope,
        }


def _require_aware(value: datetime) -> str:
    if not isinstance(value, datetime):
        raise TypeError("verification_at must be a datetime")
    if value.tzinfo is None or value.utcoffset() is None:
        raise B4SignedProvenanceError("verification_at must be timezone-aware")
    return value.isoformat().replace("+00:00", "Z")


def _lifecycle_payload(store: TrustStore, verification_time: str) -> dict[str, Any]:
    return {
        "schema_version": store.schema_version,
        "store_digest": store.store_digest,
        "verification_time": verification_time,
        "keys": [
            {
                "key_id": key.key_id,
                "fingerprint": key.fingerprint,
                "status": key.status.value,
                "created_at": key.created_at,
                "expires_at": key.expires_at,
                "replaced_by": key.replaced_by,
                "reason": key.reason,
            }
            for key in store.keys
        ],
    }


def _artifact(execution_id: str, role: str, value: Any) -> dict[str, str]:
    digest = sha256_digest(value)
    return {
        "artifact_id": f"{execution_id}:{role}",
        "role": role,
        "sha256": digest,
        "media_type": "application/json",
        "locator": f"urn:sha256:{digest}",
    }


def build_b4_signed_provenance(
    *,
    evidence: B4ProvenanceEvidence,
    private_key_pem: bytes,
    public_key_pem: bytes,
    key_id: str,
    trust_store: TrustStore,
    verification_at: datetime,
    execution_id: str,
) -> B4SignedProvenanceEvidence:
    """Sign every synthetic chain record and verify each signature against active pins."""
    if not isinstance(evidence, B4ProvenanceEvidence):
        raise TypeError("evidence must be B4ProvenanceEvidence")
    if not isinstance(trust_store, TrustStore):
        raise TypeError("trust_store must be TrustStore")
    if not isinstance(private_key_pem, bytes) or not private_key_pem:
        raise B4SignedProvenanceError("private_key_pem must be non-empty PEM bytes")
    if not isinstance(public_key_pem, bytes) or not public_key_pem:
        raise B4SignedProvenanceError("public_key_pem must be non-empty PEM bytes")
    if not isinstance(key_id, str) or not key_id.strip():
        raise B4SignedProvenanceError("key_id must be non-empty")
    if not isinstance(execution_id, str) or not execution_id.strip():
        raise B4SignedProvenanceError("execution_id must be non-empty")
    verification_time = _require_aware(verification_at)
    chain_errors = verify_b4_synthetic_provenance(evidence)
    if chain_errors:
        raise B4SignedProvenanceError(
            f"provenance chain failed integrity verification: {list(chain_errors)}"
        )
    if not verify_trust_store(trust_store):
        raise B4SignedProvenanceError("trust-store digest verification failed")
    pinset = trust_store.pinset(at=verification_at)
    if key_id not in pinset:
        raise B4SignedProvenanceError(
            "signing key is not ACTIVE and non-expired at verification time"
        )

    signatures = tuple(
        sign_provenance_record(record, private_key_pem=private_key_pem, key_id=key_id)
        for record in evidence.records
    )
    verifications = tuple(
        verify_provenance_signature(
            record, signature, public_key_pem=public_key_pem, trusted_keys=pinset
        )
        for record, signature in zip(evidence.records, signatures, strict=True)
    )
    if not all(item.status is SignatureStatus.VALID_TRUSTED for item in verifications):
        raise B4SignedProvenanceError(
            "one or more record signatures are not cryptographically valid and trusted"
        )

    records_payload = [record.to_dict() for record in evidence.records]
    signatures_payload = [asdict(item) for item in signatures]
    lifecycle = _lifecycle_payload(trust_store, verification_time)
    chain_digest = sha256_digest(records_payload)
    lifecycle_digest = sha256_digest(lifecycle)
    artifacts = (
        _artifact(execution_id, "b4-provenance-chain", records_payload),
        _artifact(execution_id, "b4-provenance-signatures", signatures_payload),
        _artifact(execution_id, "b4-key-lifecycle", lifecycle),
    )
    provenance = {
        "chain_digest": chain_digest,
        "chain_record_count": len(evidence.records),
        "signature_status": "VERIFIED",
        "signer_identity_status": "UNAUTHENTICATED",
        "key_lifecycle_evidence_ref": f"urn:sha256:{lifecycle_digest}",
    }
    return B4SignedProvenanceEvidence(
        records=evidence.records,
        signatures=signatures,
        trust_store_digest=trust_store.store_digest,
        key_lifecycle_digest=lifecycle_digest,
        verification_time=verification_time,
        provenance=provenance,
        artifacts=artifacts,
    )


def verify_b4_signed_provenance(
    signed_evidence: B4SignedProvenanceEvidence,
    *,
    public_key_pem: bytes,
    trust_store: TrustStore,
    verification_at: datetime,
) -> tuple[str, ...]:
    """Re-check chain, signature coverage, trust lifecycle, and evidence digests."""
    if not isinstance(signed_evidence, B4SignedProvenanceEvidence):
        raise TypeError("signed_evidence must be B4SignedProvenanceEvidence")
    if not isinstance(trust_store, TrustStore):
        raise TypeError("trust_store must be TrustStore")
    errors: list[str] = []
    if signed_evidence.records:
        chain_evidence = B4ProvenanceEvidence(
            input_digest=signed_evidence.records[0].input_digest,
            output_digest=signed_evidence.records[-1].output_digest,
            records=signed_evidence.records,
            chain_errors=(),
        )
        errors.extend(verify_b4_synthetic_provenance(chain_evidence))
    else:
        errors.append("CHAIN_EMPTY")
    try:
        verification_time = _require_aware(verification_at)
    except (TypeError, B4SignedProvenanceError):
        return tuple(errors + ["VERIFICATION_TIME_INVALID"])
    if verification_time != signed_evidence.verification_time:
        errors.append("VERIFICATION_TIME_MISMATCH")
    if not verify_trust_store(trust_store):
        errors.append("TRUST_STORE_DIGEST_INVALID")
        pinset: dict[str, str] = {}
    else:
        pinset = trust_store.pinset(at=verification_at)
    if trust_store.store_digest != signed_evidence.trust_store_digest:
        errors.append("TRUST_STORE_BINDING_MISMATCH")
    if len(signed_evidence.records) != len(signed_evidence.signatures):
        errors.append("SIGNATURE_COVERAGE_MISMATCH")
    for index, (record, signature) in enumerate(
        zip(signed_evidence.records, signed_evidence.signatures, strict=False)
    ):
        result = verify_provenance_signature(
            record, signature, public_key_pem=public_key_pem, trusted_keys=pinset
        )
        if result.status is not SignatureStatus.VALID_TRUSTED:
            errors.append(f"SIGNATURE_NOT_TRUSTED:{index}:{result.status.value}")

    records_payload = [record.to_dict() for record in signed_evidence.records]
    signatures_payload = [asdict(item) for item in signed_evidence.signatures]
    lifecycle = _lifecycle_payload(trust_store, signed_evidence.verification_time)
    artifact_digests = {item["role"]: item["sha256"] for item in signed_evidence.artifacts}
    if sha256_digest(records_payload) != signed_evidence.provenance.get("chain_digest"):
        errors.append("CHAIN_DIGEST_MISMATCH")
    if sha256_digest(records_payload) != artifact_digests.get("b4-provenance-chain"):
        errors.append("CHAIN_ARTIFACT_DIGEST_MISMATCH")
    if sha256_digest(signatures_payload) != artifact_digests.get("b4-provenance-signatures"):
        errors.append("SIGNATURE_ARTIFACT_DIGEST_MISMATCH")
    lifecycle_digest = sha256_digest(lifecycle)
    if lifecycle_digest != signed_evidence.key_lifecycle_digest:
        errors.append("KEY_LIFECYCLE_DIGEST_MISMATCH")
    if lifecycle_digest != artifact_digests.get("b4-key-lifecycle"):
        errors.append("KEY_LIFECYCLE_ARTIFACT_DIGEST_MISMATCH")
    if lifecycle_digest != signed_evidence.provenance.get(
        "key_lifecycle_evidence_ref", ""
    ).removeprefix("urn:sha256:"):
        errors.append("KEY_LIFECYCLE_REFERENCE_MISMATCH")
    return tuple(dict.fromkeys(errors))


__all__ = [
    "B4SignedProvenanceError",
    "B4SignedProvenanceEvidence",
    "build_b4_signed_provenance",
    "verify_b4_signed_provenance",
]

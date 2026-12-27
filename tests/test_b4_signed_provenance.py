from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime

import pytest

from b4_signed_provenance import (
    B4SignedProvenanceError,
    build_b4_signed_provenance,
    verify_b4_signed_provenance,
)
from b4_synthetic_provenance import build_b4_synthetic_provenance
from semantic_provenance_crypto import generate_ed25519_keypair, sign_provenance_record
from trust_store import KeyLifecycleStatus, change_key_status, create_trust_store

VERIFICATION_AT = datetime(2026, 12, 28, 0, 0, tzinfo=UTC)


def make_inputs():
    evidence = build_b4_synthetic_provenance(
        case_id="SYN-B4-SIGNED-001",
        input_value={"source": "synthetic-alpha"},
        output_value={"target": "synthetic-alpha"},
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
    private_pem, public_pem = generate_ed25519_keypair()
    probe = sign_provenance_record(
        evidence.records[0], private_key_pem=private_pem, key_id="synthetic-key-01"
    )
    trust = create_trust_store(
        key_id="synthetic-key-01",
        fingerprint=probe.public_key_fingerprint,
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
        expires_at=datetime(2027, 12, 27, tzinfo=UTC),
    )
    return evidence, private_pem, public_pem, trust


def build(evidence, private_pem, public_pem, trust):
    return build_b4_signed_provenance(
        evidence=evidence,
        private_key_pem=private_pem,
        public_key_pem=public_pem,
        key_id="synthetic-key-01",
        trust_store=trust,
        verification_at=VERIFICATION_AT,
        execution_id="b4-synthetic-run-01",
    )


def test_b4_signs_each_record_and_binds_active_trust_lifecycle():
    evidence, private_pem, public_pem, trust = make_inputs()
    signed = build(evidence, private_pem, public_pem, trust)
    assert len(signed.signatures) == len(evidence.records)
    assert signed.provenance["signature_status"] == "VERIFIED"
    assert signed.provenance["signer_identity_status"] == "UNAUTHENTICATED"
    assert signed.provenance["chain_record_count"] == 2
    assert signed.provenance["key_lifecycle_evidence_ref"].startswith("urn:sha256:")
    assert {item["role"] for item in signed.artifacts} == {
        "b4-provenance-chain", "b4-provenance-signatures", "b4-key-lifecycle"
    }
    assert verify_b4_signed_provenance(
        signed, public_key_pem=public_pem, trust_store=trust, verification_at=VERIFICATION_AT
    ) == ()


def test_b4_rejects_private_key_that_does_not_match_trusted_public_key():
    evidence, _, public_pem, trust = make_inputs()
    wrong_private, _ = generate_ed25519_keypair()
    with pytest.raises(B4SignedProvenanceError, match="not cryptographically valid"):
        build(evidence, wrong_private, public_pem, trust)


def test_b4_rejects_revoked_and_expired_keys():
    evidence, private_pem, public_pem, trust = make_inputs()
    revoked = change_key_status(
        trust, key_id="synthetic-key-01", status=KeyLifecycleStatus.REVOKED,
        reason="synthetic lifecycle test",
    )
    with pytest.raises(B4SignedProvenanceError, match="not ACTIVE"):
        build_b4_signed_provenance(
            evidence=evidence, private_key_pem=private_pem, public_key_pem=public_pem,
            key_id="synthetic-key-01", trust_store=revoked,
            verification_at=VERIFICATION_AT, execution_id="b4-revoked",
        )
    expired = create_trust_store(
        key_id="synthetic-key-01",
        fingerprint=trust.keys[0].fingerprint,
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
        expires_at=datetime(2026, 12, 27, 12, tzinfo=UTC),
    )
    with pytest.raises(B4SignedProvenanceError, match="not ACTIVE"):
        build_b4_signed_provenance(
            evidence=evidence, private_key_pem=private_pem, public_key_pem=public_pem,
            key_id="synthetic-key-01", trust_store=expired,
            verification_at=VERIFICATION_AT, execution_id="b4-expired",
        )


def test_b4_detects_signature_tampering_and_artifact_mismatch():
    evidence, private_pem, public_pem, trust = make_inputs()
    signed = build(evidence, private_pem, public_pem, trust)
    altered_signature = replace(signed.signatures[0], signature="AAAA")
    altered = replace(signed, signatures=(altered_signature, *signed.signatures[1:]))
    errors = verify_b4_signed_provenance(
        altered, public_key_pem=public_pem, trust_store=trust, verification_at=VERIFICATION_AT
    )
    assert any(item.startswith("SIGNATURE_NOT_TRUSTED") for item in errors)
    assert "SIGNATURE_ARTIFACT_DIGEST_MISMATCH" in errors


def test_b4_verification_fails_when_key_is_revoked_after_signing():
    evidence, private_pem, public_pem, trust = make_inputs()
    signed = build(evidence, private_pem, public_pem, trust)
    revoked = change_key_status(
        trust, key_id="synthetic-key-01", status=KeyLifecycleStatus.REVOKED,
        reason="revoked after synthetic signing",
    )
    errors = verify_b4_signed_provenance(
        signed, public_key_pem=public_pem, trust_store=revoked, verification_at=VERIFICATION_AT
    )
    assert "TRUST_STORE_BINDING_MISMATCH" in errors
    assert any(item.startswith("SIGNATURE_NOT_TRUSTED") for item in errors)


def test_b4_requires_timezone_aware_verification_time():
    evidence, private_pem, public_pem, trust = make_inputs()
    with pytest.raises(B4SignedProvenanceError, match="timezone-aware"):
        build_b4_signed_provenance(
            evidence=evidence, private_key_pem=private_pem, public_key_pem=public_pem,
            key_id="synthetic-key-01", trust_store=trust,
            verification_at=datetime(2026, 12, 28), execution_id="b4-naive-time",
        )

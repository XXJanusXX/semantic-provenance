from __future__ import annotations

import json
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from semantic_provenance import build_provenance_record
from semantic_provenance_crypto import (
    SignatureEnvelope,
    SignatureStatus,
    generate_ed25519_keypair,
    sign_provenance_record,
    verify_provenance_signature,
)


def _record():
    return build_provenance_record(
        record_id="REC-SIGNED-001",
        activity="semantic-transform",
        input_value={"text": "source"},
        output_value={"text": "target"},
        agent="research-agent",
        created_at=datetime(2026, 1, 1, tzinfo=UTC),
    )


def test_ed25519_signature_verifies_against_trusted_key_pinset():
    private_pem, public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(
        record, private_key_pem=private_pem, key_id="research-key-01"
    )
    result = verify_provenance_signature(
        record,
        envelope,
        public_key_pem=public_pem,
        trusted_keys={"research-key-01": envelope.public_key_fingerprint},
    )
    assert result.status is SignatureStatus.VALID_TRUSTED
    assert result.valid
    assert result.trusted


def test_valid_signature_without_trust_pin_is_not_reported_as_trusted():
    private_pem, public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(record, private_key_pem=private_pem, key_id="unknown-key")
    result = verify_provenance_signature(record, envelope, public_key_pem=public_pem)
    assert result.status is SignatureStatus.VALID_UNTRUSTED
    assert result.valid
    assert not result.trusted


def test_signature_rejects_wrong_public_key():
    private_pem, _ = generate_ed25519_keypair()
    _, other_public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(record, private_key_pem=private_pem, key_id="key-1")
    result = verify_provenance_signature(
        record, envelope, public_key_pem=other_public_pem
    )
    assert result.status is SignatureStatus.INVALID


def test_signature_rejects_tampered_record():
    private_pem, public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(record, private_key_pem=private_pem, key_id="key-1")
    tampered = replace(record, activity="tampered")
    result = verify_provenance_signature(
        tampered, envelope, public_key_pem=public_pem
    )
    assert result.status is SignatureStatus.INVALID
    assert "digest" in result.reason.lower()


def test_trusted_key_id_cannot_be_rebound_to_another_fingerprint():
    private_pem, public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(record, private_key_pem=private_pem, key_id="key-1")
    result = verify_provenance_signature(
        record,
        envelope,
        public_key_pem=public_pem,
        trusted_keys={"key-1": "0" * 64},
    )
    assert result.status is SignatureStatus.INVALID


def test_signing_rejects_tampered_record_before_signing():
    private_pem, _ = generate_ed25519_keypair()
    tampered = replace(_record(), activity="tampered")
    with pytest.raises(ValueError, match="digest is invalid"):
        sign_provenance_record(tampered, private_key_pem=private_pem, key_id="key-1")


def test_signature_envelope_schema_is_valid_and_accepts_signed_record():
    schema_path = Path(__file__).resolve().parents[1] / "schemas/signature-envelope.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    private_pem, _ = generate_ed25519_keypair()
    envelope = sign_provenance_record(_record(), private_key_pem=private_pem, key_id="key-1")
    Draft202012Validator(schema).validate({
        "schema_version": envelope.schema_version,
        "record_id": envelope.record_id,
        "record_digest": envelope.record_digest,
        "algorithm": envelope.algorithm,
        "key_id": envelope.key_id,
        "public_key_fingerprint": envelope.public_key_fingerprint,
        "signature": envelope.signature,
    })

@pytest.mark.parametrize(
    ("field", "value", "reason"),
    [
        ("algorithm", "RSA", "Unsupported signature contract"),
        ("schema_version", "0.2.0", "Unsupported signature contract"),
        ("record_id", "REC-OTHER", "Record identifier mismatch"),
        ("record_digest", "0" * 64, "Record digest mismatch"),
        ("public_key_fingerprint", "0" * 64, "Public-key fingerprint"),
        ("signature", "%%%not-base64%%%", "Signature verification failed"),
    ],
)
def test_signature_rejects_malformed_or_substituted_envelope_fields(field, value, reason):
    private_pem, public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(
        record, private_key_pem=private_pem, key_id="adversarial-test-key"
    )
    malformed = replace(envelope, **{field: value})
    result = verify_provenance_signature(record, malformed, public_key_pem=public_pem)
    assert result.status is SignatureStatus.INVALID
    assert reason.lower() in result.reason.lower()


def test_signature_rejects_malformed_public_key_without_raising():
    private_pem, _ = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(
        record, private_key_pem=private_pem, key_id="adversarial-test-key"
    )
    result = verify_provenance_signature(
        record, envelope, public_key_pem=b"not-a-pem-public-key"
    )
    assert result.status is SignatureStatus.INVALID
    assert "signature verification failed" in result.reason.lower()


def test_signature_rejects_valid_base64_with_invalid_ed25519_signature():
    private_pem, public_pem = generate_ed25519_keypair()
    record = _record()
    envelope = sign_provenance_record(
        record, private_key_pem=private_pem, key_id="adversarial-test-key"
    )
    malformed = replace(envelope, signature="A" * 88)
    result = verify_provenance_signature(record, malformed, public_key_pem=public_pem)
    assert result.status is SignatureStatus.INVALID
    assert "signature verification failed" in result.reason.lower()

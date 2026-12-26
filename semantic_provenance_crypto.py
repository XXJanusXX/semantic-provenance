"""Ed25519 signatures for hash-linked semantic provenance records.

This module proves that a record digest was signed by the private key matching
the supplied public key. Trust in the key-to-agent identity mapping is external.
"""
from __future__ import annotations

import base64
import hashlib
from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

from semantic_provenance import ProvenanceRecord, sha256_digest


class SignatureStatus(StrEnum):
    VALID_TRUSTED = "VALID_TRUSTED"
    VALID_UNTRUSTED = "VALID_UNTRUSTED"
    INVALID = "INVALID"


@dataclass(frozen=True, slots=True)
class SignatureEnvelope:
    schema_version: str
    record_id: str
    record_digest: str
    algorithm: str
    key_id: str
    public_key_fingerprint: str
    signature: str


@dataclass(frozen=True, slots=True)
class SignatureVerification:
    status: SignatureStatus
    reason: str

    @property
    def valid(self) -> bool:
        return self.status in {
            SignatureStatus.VALID_TRUSTED,
            SignatureStatus.VALID_UNTRUSTED,
        }

    @property
    def trusted(self) -> bool:
        return self.status is SignatureStatus.VALID_TRUSTED


def generate_ed25519_keypair() -> tuple[bytes, bytes]:
    """Generate an Ed25519 keypair in PEM form; private-key storage is caller-owned."""
    private_key = Ed25519PrivateKey.generate()
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    public_pem = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return private_pem, public_pem


def _load_private_key(private_key_pem: bytes) -> Ed25519PrivateKey:
    key: Any = serialization.load_pem_private_key(private_key_pem, password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise TypeError("private key must be Ed25519")
    return key


def _load_public_key(public_key_pem: bytes) -> Ed25519PublicKey:
    key: Any = serialization.load_pem_public_key(public_key_pem)
    if not isinstance(key, Ed25519PublicKey):
        raise TypeError("public key must be Ed25519")
    return key


def _public_key_fingerprint(public_key: Ed25519PublicKey) -> str:
    raw = public_key.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    return hashlib.sha256(raw).hexdigest()


def sign_provenance_record(
    record: ProvenanceRecord,
    *,
    private_key_pem: bytes,
    key_id: str,
) -> SignatureEnvelope:
    """Sign a record digest; key_id is a caller-managed identity label."""
    if not isinstance(key_id, str) or not key_id.strip():
        raise ValueError("key_id must be a non-empty string")
    computed_digest = sha256_digest(record.payload())
    if computed_digest != record.record_digest:
        raise ValueError("provenance record digest is invalid; refusing to sign")
    private_key = _load_private_key(private_key_pem)
    public_key = private_key.public_key()
    signature = private_key.sign(record.record_digest.encode("ascii"))
    return SignatureEnvelope(
        schema_version="0.1.0",
        record_id=record.record_id,
        record_digest=record.record_digest,
        algorithm="Ed25519",
        key_id=key_id,
        public_key_fingerprint=_public_key_fingerprint(public_key),
        signature=base64.b64encode(signature).decode("ascii"),
    )


def verify_provenance_signature(
    record: ProvenanceRecord,
    envelope: SignatureEnvelope,
    *,
    public_key_pem: bytes,
    trusted_keys: Mapping[str, str] | None = None,
) -> SignatureVerification:
    """Verify digest integrity and signature; trust is checked against an optional pinset."""
    if envelope.algorithm != "Ed25519" or envelope.schema_version != "0.1.0":
        return SignatureVerification(SignatureStatus.INVALID, "Unsupported signature contract.")
    if envelope.record_id != record.record_id:
        return SignatureVerification(SignatureStatus.INVALID, "Record identifier mismatch.")
    computed_digest = sha256_digest(record.payload())
    if computed_digest != record.record_digest or envelope.record_digest != record.record_digest:
        return SignatureVerification(SignatureStatus.INVALID, "Record digest mismatch.")
    try:
        public_key = _load_public_key(public_key_pem)
        fingerprint = _public_key_fingerprint(public_key)
        if fingerprint != envelope.public_key_fingerprint:
            return SignatureVerification(
                SignatureStatus.INVALID, "Public-key fingerprint does not match envelope."
            )
        expected_fingerprint = trusted_keys.get(envelope.key_id) if trusted_keys is not None else None
        if expected_fingerprint is not None and expected_fingerprint != fingerprint:
            return SignatureVerification(
                SignatureStatus.INVALID, "Trusted key identity is bound to a different fingerprint."
            )
        signature = base64.b64decode(envelope.signature, validate=True)
        public_key.verify(signature, record.record_digest.encode("ascii"))
    except (TypeError, ValueError, InvalidSignature) as exc:
        return SignatureVerification(
            SignatureStatus.INVALID, f"Signature verification failed: {type(exc).__name__}."
        )
    if expected_fingerprint is None:
        return SignatureVerification(
            SignatureStatus.VALID_UNTRUSTED,
            "Signature is cryptographically valid, but key identity is not trusted by a pinset.",
        )
    return SignatureVerification(
        SignatureStatus.VALID_TRUSTED,
        "Signature is valid and the key fingerprint matches the trusted pinset.",
    )


__all__ = [
    "SignatureEnvelope",
    "SignatureStatus",
    "SignatureVerification",
    "generate_ed25519_keypair",
    "sign_provenance_record",
    "verify_provenance_signature",
]

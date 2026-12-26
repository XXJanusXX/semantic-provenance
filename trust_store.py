"""Caller-managed trust-store lifecycle primitives for Ed25519 public keys.

This is a deterministic policy/data layer, not a KMS, HSM, identity provider,
trusted timestamp authority or persistent database.
"""
from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from enum import StrEnum

from semantic_provenance import sha256_digest


class KeyLifecycleStatus(StrEnum):
    ACTIVE = "ACTIVE"
    RETIRED = "RETIRED"
    REVOKED = "REVOKED"
    COMPROMISED = "COMPROMISED"


@dataclass(frozen=True, slots=True)
class TrustedKey:
    key_id: str
    fingerprint: str
    status: KeyLifecycleStatus
    created_at: str
    expires_at: str | None = None
    replaced_by: str | None = None
    reason: str | None = None


@dataclass(frozen=True, slots=True)
class TrustStore:
    schema_version: str
    keys: tuple[TrustedKey, ...]
    store_digest: str

    def pinset(self, *, at: datetime | None = None) -> dict[str, str]:
        """Return active, non-expired pins; retired/revoked/compromised keys fail closed."""
        now = at or datetime.now(UTC)
        if now.tzinfo is None:
            raise ValueError("verification time must be timezone-aware")
        result: dict[str, str] = {}
        for key in self.keys:
            if key.status is not KeyLifecycleStatus.ACTIVE:
                continue
            if key.expires_at is not None and now >= _parse_time(key.expires_at):
                continue
            result[key.key_id] = key.fingerprint
        return result


def _parse_time(value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("timestamp must be ISO 8601") from exc
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    return parsed.astimezone(UTC)


def _timestamp(value: datetime | None) -> str:
    result = value or datetime.now(UTC)
    if result.tzinfo is None:
        raise ValueError("timestamp must be timezone-aware")
    return result.astimezone(UTC).isoformat().replace("+00:00", "Z")


def _build(keys: Iterable[TrustedKey]) -> TrustStore:
    ordered = tuple(sorted(keys, key=lambda item: item.key_id))
    ids = [item.key_id for item in ordered]
    if len(ids) != len(set(ids)):
        raise ValueError("trust-store key IDs must be unique")
    for key in ordered:
        if not isinstance(key.status, KeyLifecycleStatus):
            raise TypeError("key status must be a KeyLifecycleStatus")
        if not isinstance(key.key_id, str) or not key.key_id.strip():
            raise ValueError("key_id must be non-empty")
        if not re.fullmatch(r"[0-9a-f]{64}", key.fingerprint):
            raise ValueError("fingerprint must be a lowercase SHA-256 hex digest")
        _parse_time(key.created_at)
        if key.expires_at is not None:
            if _parse_time(key.expires_at) <= _parse_time(key.created_at):
                raise ValueError("expires_at must be later than created_at")
    payload = {
        "schema_version": "0.1.0",
        "keys": [asdict(item) | {"status": item.status.value} for item in ordered],
    }
    return TrustStore("0.1.0", ordered, sha256_digest(payload))


def create_trust_store(
    *,
    key_id: str,
    fingerprint: str,
    created_at: datetime | None = None,
    expires_at: datetime | None = None,
) -> TrustStore:
    key = TrustedKey(
        key_id=key_id,
        fingerprint=fingerprint,
        status=KeyLifecycleStatus.ACTIVE,
        created_at=_timestamp(created_at),
        expires_at=_timestamp(expires_at) if expires_at else None,
    )
    return _build((key,))


def rotate_trusted_key(
    store: TrustStore,
    *,
    old_key_id: str,
    new_key_id: str,
    new_fingerprint: str,
    at: datetime | None = None,
    expires_at: datetime | None = None,
) -> TrustStore:
    now = _timestamp(at)
    keys = list(store.keys)
    old = next((item for item in keys if item.key_id == old_key_id), None)
    if old is None or old.status is not KeyLifecycleStatus.ACTIVE:
        raise ValueError("old key must exist and be ACTIVE")
    if any(item.key_id == new_key_id for item in keys):
        raise ValueError("new key_id already exists")
    keys = [
        replace(item, status=KeyLifecycleStatus.RETIRED, replaced_by=new_key_id)
        if item.key_id == old_key_id else item
        for item in keys
    ]
    keys.append(
        TrustedKey(
            key_id=new_key_id,
            fingerprint=new_fingerprint,
            status=KeyLifecycleStatus.ACTIVE,
            created_at=now,
            expires_at=_timestamp(expires_at) if expires_at else None,
        )
    )
    return _build(keys)


def change_key_status(
    store: TrustStore,
    *,
    key_id: str,
    status: KeyLifecycleStatus,
    reason: str,
) -> TrustStore:
    if status not in {KeyLifecycleStatus.REVOKED, KeyLifecycleStatus.COMPROMISED}:
        raise ValueError("status change must be REVOKED or COMPROMISED")
    if not isinstance(status, KeyLifecycleStatus):
        raise TypeError("status must be a KeyLifecycleStatus")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("reason is required")
    existing = next((item for item in store.keys if item.key_id == key_id), None)
    if existing is None:
        raise ValueError("unknown key_id")
    if existing.status is not KeyLifecycleStatus.ACTIVE:
        raise ValueError("only an ACTIVE key can be revoked or marked compromised")
    return _build(
        replace(item, status=status, reason=reason) if item.key_id == key_id else item
        for item in store.keys
    )


def verify_trust_store(store: TrustStore) -> bool:
    rebuilt = _build(store.keys)
    return rebuilt.store_digest == store.store_digest and rebuilt.schema_version == store.schema_version


__all__ = [
    "KeyLifecycleStatus", "TrustStore", "TrustedKey", "change_key_status",
    "create_trust_store", "rotate_trusted_key", "verify_trust_store",
]

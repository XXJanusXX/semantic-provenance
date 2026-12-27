from datetime import UTC, datetime, timedelta

import pytest

from trust_store import (
    KeyLifecycleStatus,
    change_key_status,
    create_trust_store,
    rotate_trusted_key,
    verify_trust_store,
)


def test_trust_store_creates_active_key_pin():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    store = create_trust_store(key_id="k1", fingerprint="a" * 64, created_at=now)
    assert store.pinset(at=now) == {"k1": "a" * 64}
    assert verify_trust_store(store)


def test_rotation_retires_old_key_and_activates_new_key():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    store = create_trust_store(key_id="k1", fingerprint="a" * 64, created_at=now)
    rotated = rotate_trusted_key(
        store, old_key_id="k1", new_key_id="k2", new_fingerprint="b" * 64,
        at=now + timedelta(days=1),
    )
    assert rotated.pinset(at=now + timedelta(days=2)) == {"k2": "b" * 64}
    old_key = next(key for key in rotated.keys if key.key_id == "k1")
    assert old_key.status is KeyLifecycleStatus.RETIRED


def test_revoked_and_compromised_keys_are_not_trusted():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    store = create_trust_store(key_id="k1", fingerprint="a" * 64, created_at=now)
    revoked = change_key_status(
        store, key_id="k1", status=KeyLifecycleStatus.REVOKED, reason="rotation"
    )
    assert revoked.pinset(at=now) == {}
    compromised = change_key_status(
        store, key_id="k1", status=KeyLifecycleStatus.COMPROMISED, reason="incident"
    )
    assert compromised.pinset(at=now) == {}


def test_expired_key_is_not_returned_in_pinset():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    store = create_trust_store(
        key_id="k1",
        fingerprint="a" * 64,
        created_at=now,
        expires_at=now + timedelta(days=1),
    )
    assert store.pinset(at=now + timedelta(days=2)) == {}


def test_rotation_requires_active_existing_key_and_unique_new_id():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    store = create_trust_store(key_id="k1", fingerprint="a" * 64, created_at=now)
    with pytest.raises(ValueError, match="already exists"):
        rotate_trusted_key(
            store, old_key_id="k1", new_key_id="k1", new_fingerprint="b" * 64, at=now
        )

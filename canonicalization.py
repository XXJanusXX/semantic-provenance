"""RFC 8785 JSON Canonicalization Scheme helpers.

The legacy canonical_bytes profile remains unchanged for compatibility. New
interoperable evidence should opt into these JCS functions explicitly.
"""
from __future__ import annotations

import hashlib
from typing import Any

import rfc8785


def jcs_canonical_bytes(value: Any) -> bytes:
    """Return RFC 8785 canonical UTF-8 bytes using the audited rfc8785 package."""
    return rfc8785.dumps(value)


def jcs_sha256_digest(value: Any) -> str:
    """Return a SHA-256 hex digest over RFC 8785 canonical bytes."""
    return hashlib.sha256(jcs_canonical_bytes(value)).hexdigest()


__all__ = ["jcs_canonical_bytes", "jcs_sha256_digest"]

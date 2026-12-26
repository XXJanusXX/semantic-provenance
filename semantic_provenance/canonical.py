"""Deterministic JSON canonicalization and content digest helpers.

This module intentionally implements a constrained JSON profile rather than
claiming full RFC 8785/JCS compliance. Numbers must be finite; strings are
Unicode NFC-normalized; keys are sorted; compact UTF-8 JSON is emitted.
"""
from __future__ import annotations

import hashlib
import json
import math
import unicodedata
from typing import Any


class CanonicalizationError(ValueError):
    """Raised when a value cannot be represented in the supported JSON profile."""


def _normalise(value: Any, path: str = "$") -> Any:
    if value is None or isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise CanonicalizationError(f"non-finite number at {path}")
        return value
    if isinstance(value, str):
        return unicodedata.normalize("NFC", value)
    if isinstance(value, list):
        return [_normalise(item, f"{path}[{index}]") for index, item in enumerate(value)]
    if isinstance(value, dict):
        result: dict[str, Any] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise CanonicalizationError(f"non-string object key at {path}")
            normalized_key = unicodedata.normalize("NFC", key)
            if normalized_key in result:
                raise CanonicalizationError(
                    f"duplicate object key after Unicode normalization at {path}: {key!r}"
                )
            result[normalized_key] = _normalise(item, f"{path}.{normalized_key}")
        return result
    raise CanonicalizationError(f"unsupported value type at {path}: {type(value).__name__}")


def canonical_bytes(value: Any) -> bytes:
    """Serialize supported JSON data deterministically as UTF-8 bytes."""
    normalized = _normalise(value)
    try:
        text = json.dumps(
            normalized,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise CanonicalizationError(str(exc)) from exc
    return text.encode("utf-8")


def sha256_digest(value: Any) -> str:
    """Return the SHA-256 digest of the canonical representation."""
    return hashlib.sha256(canonical_bytes(value)).hexdigest()

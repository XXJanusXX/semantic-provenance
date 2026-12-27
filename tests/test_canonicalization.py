import json
from pathlib import Path

import pytest

from canonicalization import jcs_canonical_bytes, jcs_sha256_digest


def test_jcs_vectors_are_stable_and_cross_language_friendly():
    vectors_path = Path(__file__).parent / "vectors" / "jcs-vectors.json"
    vectors = json.loads(vectors_path.read_text(encoding="utf-8"))
    for vector in vectors:
        assert jcs_canonical_bytes(vector["input"]).decode("utf-8") == vector["canonical"]
        assert jcs_sha256_digest(vector["input"]) == vector["sha256"]


def test_jcs_sorts_object_keys_but_preserves_array_order():
    assert jcs_canonical_bytes({"b": 2, "a": [2, 1]}) == b'{"a":[2,1],"b":2}'


def test_jcs_rejects_integer_outside_ieee754_safe_range():
    with pytest.raises(ValueError):
        jcs_canonical_bytes({"unsafe": 9007199254740992})

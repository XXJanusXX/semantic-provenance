from __future__ import annotations

import pytest

from semantic_extraction import (
    SemanticField,
    ValueState,
    _path_segments,
    extract_semantic_fields,
    value_state,
)


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("$", ()),
        ("$.entity.label", ("entity", "label")),
        ("$.items[0].name", ("items", 0, "name")),
        ('$["key.with.dots"]', ("key.with.dots",)),
        ("$['escaped\\'key']", ("escaped'key",)),
    ],
)
def test_extraction_uses_canonical_typed_path_grammar(path, expected):
    assert _path_segments(path) == expected


@pytest.mark.parametrize("path", ["entity", "$.", "$.a..b", "$[", "$[*]", "$[1:3]"])
def test_extraction_rejects_malformed_or_unsupported_paths(path):
    with pytest.raises(ValueError):
        _path_segments(path)


def test_extraction_resolves_array_and_quoted_property_paths():
    fields = [
        SemanticField("ARRAY", "Array member", "$.items[0].name"),
        SemanticField("KEY", "Quoted key", '$["key.with.dots"]'),
    ]
    result = extract_semantic_fields(
        {"items": [{"name": "first"}], "key.with.dots": "value"},
        fields,
    )
    assert [item.value for item in result] == ["first", "value"]


def test_extraction_distinguishes_missing_explicit_null_and_present_values():
    fields = [
        SemanticField("NULL", "Explicit null", "$.items[0]"),
        SemanticField("MISSING", "Missing index", "$.items[1]"),
        SemanticField("PRESENT", "Concrete value", "$.items[2]"),
    ]
    result = extract_semantic_fields({"items": [None, "present"]}, fields)
    assert value_state(result[0]) is ValueState.NULL
    assert value_state(result[1]) is ValueState.MISSING
    assert value_state(result[2]) is ValueState.PRESENT

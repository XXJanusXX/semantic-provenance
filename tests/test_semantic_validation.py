from __future__ import annotations

import pytest

from semantic_extraction import (
    SemanticField,
    ValueState,
    _path_segments,
    extract_semantic_fields,
    value_state,
)
from semantic_validation import validate_semantic_record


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
def test_typed_semantic_path_parser(path, expected):
    assert _path_segments(path) == expected


@pytest.mark.parametrize("path", ["entity", "$.", "$.a..b", "$[", "$[*]", "$[1:3]"])
def test_unsupported_or_malformed_semantic_paths_are_rejected(path):
    with pytest.raises(ValueError):
        _path_segments(path)


def test_array_index_and_escaped_property_name_extraction():
    result = extract_semantic_fields(
        {"items": [{"name": "first"}], "key.with.dots": "value"},
        [
            SemanticField("ARRAY", "Array item", "$.items[0].name"),
            SemanticField("KEY", "Escaped key", '$["key.with.dots"]'),
        ],
    )
    assert [item.value for item in result] == ["first", "value"]


def test_array_out_of_range_is_missing_not_null():
    result = extract_semantic_fields(
        {"items": [None]},
        [
            SemanticField("NULL", "Explicit null", "$.items[0]"),
            SemanticField("MISSING", "Missing index", "$.items[1]"),
        ],
    )
    assert value_state(result[0]) is ValueState.NULL
    assert value_state(result[1]) is ValueState.MISSING


def test_semantic_record_validates_cross_collection_references():
    record = {
        "entities": [{"id": "E1", "type": "ACCOUNT", "label": "account"}],
        "relations": [{"id": "R1", "type": "OWNS", "subject_id": "E1", "object_id": "E2"}],
        "attributes": [{"id": "A1", "owner_id": "E1", "name": "status", "value": "active"}],
        "constraints": [{"id": "C1", "type": "POLICY", "subject_id": "E1"}],
        "events": [{
            "id": "EV1", "type": "UPDATE", "participant_ids": ["E1", "E9"],
            "time_ids": ["T1"], "polarity_id": "P9", "modality_id": "M1",
        }],
        "temporal": [{"id": "T1", "kind": "INSTANT", "value": "2026-01-01T00:00:00Z"}],
        "modality": [{"id": "M1", "kind": "ASSERTED"}],
        "polarity": [{"id": "P1", "value": "POSITIVE"}],
        "quantities": [],
    }
    report = validate_semantic_record(record)
    unresolved = [issue.location for issue in report.issues if issue.code == "REFERENCE_UNRESOLVED"]
    assert unresolved == [
        "relations[0].object_id",
        "events[0].participant_ids[1]",
        "events[0].polarity_id",
    ]


def test_semantic_record_rejects_duplicate_ids_across_collections():
    record = {
        "entities": [{"id": "SHARED", "type": "ACCOUNT", "label": "account"}],
        "relations": [{"id": "SHARED", "type": "OWNS", "subject_id": "SHARED", "object_id": "SHARED"}],
    }
    report = validate_semantic_record(record)
    assert [issue.code for issue in report.issues] == ["IDENTIFIER_DUPLICATE"]


def test_semantic_record_reports_malformed_collection_members():
    report = validate_semantic_record({"entities": [None]})
    assert report.valid is False
    assert report.issues[0].code == "MEMBER_TYPE_INVALID"

def test_semantic_record_preserves_original_indices_after_malformed_members():
    record = {
        "entities": [{"id": "E1"}],
        "relations": [
            None,
            {"id": "R1", "subject_id": "E1", "object_id": "MISSING"},
        ],
    }
    report = validate_semantic_record(record)
    unresolved = [
        issue.location for issue in report.issues if issue.code == "REFERENCE_UNRESOLVED"
    ]
    assert unresolved == ["relations[1].object_id"]

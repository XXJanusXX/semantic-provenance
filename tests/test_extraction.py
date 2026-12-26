from __future__ import annotations

import pytest

from semantic_extraction import (
    SemanticField,
    detect_semantic_changes,
    extract_semantic_fields,
)
from semantic_provenance import InvariantStatus

FIELDS = [
    SemanticField("ENTITY", "Entity identity preserved", "$.entity"),
    SemanticField("POLARITY", "Polarity preserved", "$.polarity"),
    SemanticField("QUANTITY", "Quantity preserved", "$.quantity.value"),
    SemanticField("TIME", "Temporal value preserved", "$.time"),
]


def test_extraction_preserves_explicit_null_and_distinguishes_missing():
    result = extract_semantic_fields(
        {"entity": None},
        [SemanticField("ENTITY", "Entity", "$.entity"),
         SemanticField("TIME", "Time", "$.time")],
    )
    assert result[0].present is True
    assert result[0].value is None
    assert result[1].present is False


def test_detector_passes_unchanged_fields_and_fails_changed_fields():
    report = detect_semantic_changes(
        {"entity": "account", "polarity": "positive", "quantity": {"value": 5}},
        {"entity": "account", "polarity": "negative", "quantity": {"value": 5}},
        FIELDS,
    )
    statuses = {item.invariant_id: item.status for item in report.observations}
    assert statuses == {
        "ENTITY": InvariantStatus.PASS,
        "POLARITY": InvariantStatus.FAIL,
        "QUANTITY": InvariantStatus.PASS,
        "TIME": InvariantStatus.NOT_APPLICABLE,
    }
    assert report.passed == 2
    assert report.failed == 1
    assert report.not_applicable == 1
    assert report.semantic_fidelity == pytest.approx(2 / 3)


def test_detector_fails_when_source_field_is_dropped():
    report = detect_semantic_changes(
        {"entity": "account"},
        {},
        [FIELDS[0]],
    )
    assert report.failed == 1
    assert report.observations[0].status is InvariantStatus.FAIL


def test_target_only_field_is_reported_as_introduced_not_not_applicable():
    report = detect_semantic_changes(
        {},
        {"entity": "account"},
        [FIELDS[0]],
    )
    assert report.introduced == 1
    assert report.not_applicable == 0
    assert report.has_introduced_information
    assert report.semantic_fidelity is None
    assert report.semantic_loss is None


def test_both_source_and_target_absent_is_not_applicable():
    report = detect_semantic_changes({}, {}, [FIELDS[0]])
    assert report.not_applicable == 1
    assert report.introduced == 0
    assert report.semantic_fidelity is None


def test_nested_path_and_explicit_null_are_compared_correctly():
    report = detect_semantic_changes(
        {"quantity": {"value": None}},
        {"quantity": {"value": None}},
        [FIELDS[2]],
    )
    assert report.passed == 1


@pytest.mark.parametrize("path", ["entity", "$.", "$.a..b"])
def test_invalid_semantic_paths_are_rejected(path):
    with pytest.raises(ValueError):
        SemanticField("BAD", "Invalid path", path)


def test_duplicate_field_ids_are_rejected():
    field = SemanticField("ENTITY", "Entity", "$.entity")
    with pytest.raises(ValueError, match="duplicate"):
        extract_semantic_fields({}, [field, field])


def test_non_mapping_payload_is_rejected():
    with pytest.raises(TypeError, match="mapping"):
        extract_semantic_fields("not-a-record", FIELDS)

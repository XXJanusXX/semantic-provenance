import pytest

from semantic_reconciliation import (
    SemanticChangeType,
    reconcile_semantic_records,
)


def test_reconciliation_detects_omission_and_introduction():
    report = reconcile_semantic_records(
        {"entities": [{"id": "e1", "label": "A"}]},
        {"entities": [{"id": "e2", "label": "B"}]},
    )
    assert [item.change_type for item in report.changes] == [
        SemanticChangeType.OMITTED,
        SemanticChangeType.INTRODUCED,
    ]


def test_reconciliation_detects_polarity_reversal():
    report = reconcile_semantic_records(
        {"polarity": [{"id": "p1", "value": "POSITIVE"}]},
        {"polarity": [{"id": "p1", "value": "NEGATIVE"}]},
    )
    assert report.changes[0].change_type is SemanticChangeType.POLARITY_REVERSAL


def test_reconciliation_detects_relation_change():
    report = reconcile_semantic_records(
        {
            "relations": [
                {"id": "r1", "type": "OWNS", "subject_id": "a", "object_id": "b"}
            ]
        },
        {
            "relations": [
                {"id": "r1", "type": "KNOWS", "subject_id": "a", "object_id": "b"}
            ]
        },
    )
    assert report.changes[0].change_type is SemanticChangeType.RELATION_CHANGED


def test_reconciliation_detects_temporal_and_modality_changes():
    report = reconcile_semantic_records(
        {
            "temporal": [{"id": "t1", "value": "Monday"}],
            "modality": [{"id": "m1", "kind": "POSSIBLE"}],
        },
        {
            "temporal": [{"id": "t1", "value": "Tuesday"}],
            "modality": [{"id": "m1", "kind": "ASSERTED"}],
        },
    )
    assert {item.change_type for item in report.changes} == {
        SemanticChangeType.TEMPORAL_SHIFT,
        SemanticChangeType.MODALITY_CHANGED,
    }


def test_reconciliation_distinguishes_verified_unit_conversion_from_error():
    source = {"quantities": [{"id": "q1", "value": 1000, "unit": "g", "dimension": "mass"}]}
    converted = {"quantities": [{"id": "q1", "value": 1, "unit": "kg", "dimension": "mass"}]}
    erroneous = {"quantities": [{"id": "q1", "value": 2, "unit": "kg", "dimension": "mass"}]}
    good = reconcile_semantic_records(source, converted)
    bad = reconcile_semantic_records(source, erroneous)
    assert good.changes[0].change_type is SemanticChangeType.UNIT_CONVERSION
    assert bad.changes[0].change_type is SemanticChangeType.UNIT_ERROR


def test_reconciliation_detects_constraint_contradiction():
    source = {
        "constraints": [
            {"id": "c1", "subject_id": "e1", "operator": "GTE", "value": 18}
        ]
    }
    target = {
        "constraints": [
            {"id": "c1", "subject_id": "e1", "operator": "LT", "value": 18}
        ]
    }
    report = reconcile_semantic_records(source, target)
    assert report.changes[0].change_type is SemanticChangeType.CONTRADICTION


def test_identical_records_are_preserved():
    record = {"entities": [{"id": "e1", "label": "A"}]}
    report = reconcile_semantic_records(record, record)
    assert report.changes[0].change_type is SemanticChangeType.PRESERVED


@pytest.mark.parametrize("duplicate_side", ["source", "target"])
def test_reconciliation_rejects_ids_reused_across_collections(duplicate_side):
    valid = {"entities": [{"id": "shared", "label": "A"}]}
    invalid = {
        "entities": [{"id": "shared", "label": "A"}],
        "relations": [{"id": "shared", "type": "OWNS"}],
    }
    source, target = (invalid, valid) if duplicate_side == "source" else (valid, invalid)
    with pytest.raises(ValueError, match="across collections"):
        reconcile_semantic_records(source, target)


def test_reconciliation_detects_membership_constraint_contradiction():
    source = {
        "constraints": [
            {"id": "c-membership", "subject_id": "e1", "operator": "IN", "value": ["A", "B"]}
        ]
    }
    target = {
        "constraints": [
            {"id": "c-membership", "subject_id": "e1", "operator": "NOT_IN", "value": ["A", "B"]}
        ]
    }
    report = reconcile_semantic_records(source, target)
    assert report.changes[0].change_type is SemanticChangeType.CONTRADICTION

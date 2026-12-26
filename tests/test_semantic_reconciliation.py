from semantic_reconciliation import SemanticChangeType, reconcile_semantic_records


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
        {"relations": [{"id": "r1", "type": "OWNS", "subject_id": "a", "object_id": "b"}]},
        {"relations": [{"id": "r1", "type": "KNOWS", "subject_id": "a", "object_id": "b"}]},
    )
    assert report.changes[0].change_type is SemanticChangeType.RELATION_CHANGED


def test_reconciliation_detects_temporal_and_modality_changes():
    report = reconcile_semantic_records(
        {"temporal": [{"id": "t1", "value": "Monday"}], "modality": [{"id": "m1", "kind": "POSSIBLE"}]},
        {"temporal": [{"id": "t1", "value": "Tuesday"}], "modality": [{"id": "m1", "kind": "ASSERTED"}]},
    )
    assert {item.change_type for item in report.changes} == {
        SemanticChangeType.TEMPORAL_SHIFT,
        SemanticChangeType.MODALITY_CHANGED,
    }


def test_reconciliation_distinguishes_verified_unit_conversion_from_error():
    good = reconcile_semantic_records(
        {"quantities": [{"id": "q1", "value": 1000, "unit": "g", "dimension": "mass"}]},
        {"quantities": [{"id": "q1", "value": 1, "unit": "kg", "dimension": "mass"}]},
    )
    bad = reconcile_semantic_records(
        {"quantities": [{"id": "q1", "value": 1000, "unit": "g", "dimension": "mass"}]},
        {"quantities": [{"id": "q1", "value": 2, "unit": "kg", "dimension": "mass"}]},
    )
    assert good.changes[0].change_type is SemanticChangeType.UNIT_CONVERSION
    assert bad.changes[0].change_type is SemanticChangeType.UNIT_ERROR


def test_reconciliation_detects_constraint_contradiction():
    report = reconcile_semantic_records(
        {"constraints": [{"id": "c1", "subject_id": "e1", "operator": "GTE", "value": 18}]},
        {"constraints": [{"id": "c1", "subject_id": "e1", "operator": "LT", "value": 18}]},
    )
    assert report.changes[0].change_type is SemanticChangeType.CONTRADICTION


def test_identical_records_are_preserved():
    record = {"entities": [{"id": "e1", "label": "A"}]}
    report = reconcile_semantic_records(record, record)
    assert report.changes[0].change_type is SemanticChangeType.PRESERVED

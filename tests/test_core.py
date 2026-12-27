from __future__ import annotations

import json
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, FormatChecker

from semantic_provenance import (
    InvariantDefinition,
    InvariantObservation,
    InvariantStatus,
    build_provenance_record,
    canonical_bytes,
    compare_invariant_values,
    evaluate_invariants,
    sha256_digest,
    verify_provenance_chain,
)


def test_canonicalization_is_order_independent_and_unicode_normalized():
    left = {"z": 1, "name": "cafe\u0301", "a": [True, None]}
    right = {"a": [True, None], "name": "café", "z": 1}
    assert canonical_bytes(left) == canonical_bytes(right)
    assert sha256_digest(left) == sha256_digest(right)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), object()])
def test_canonicalization_rejects_unsupported_or_non_finite_values(value):
    with pytest.raises(ValueError):
        canonical_bytes({"value": value})


def test_canonicalization_rejects_normalized_key_collision():
    with pytest.raises(ValueError, match="duplicate object key"):
        canonical_bytes({"é": 1, "e\u0301": 2})


def test_invariant_evaluation_accounts_for_unknown_and_not_applicable():
    definitions = [
        InvariantDefinition("INV-01", "Entity preserved", "$.entities"),
        InvariantDefinition("INV-02", "Negation preserved", "$.polarity"),
        InvariantDefinition("INV-03", "Time preserved", "$.time"),
        InvariantDefinition("INV-04", "Unit applies", "$.quantity.unit", "OPTIONAL"),
    ]
    observations = [
        InvariantObservation("INV-01", InvariantStatus.PASS),
        InvariantObservation("INV-02", InvariantStatus.FAIL, rationale="Negation omitted."),
        InvariantObservation("INV-04", InvariantStatus.NOT_APPLICABLE),
    ]
    report = evaluate_invariants(definitions, observations)
    assert (report.total, report.passed, report.failed) == (4, 1, 1)
    assert (report.unknown, report.not_applicable, report.metric_unknown) == (1, 1, 2)
    assert report.semantic_fidelity == 0.5
    assert report.semantic_loss == 0.5
    assert report.has_material_failure


def test_invariant_contracts_reject_invalid_types():
    with pytest.raises(ValueError, match="non-empty strings"):
        InvariantDefinition(None, "Description", "$.path")
    with pytest.raises(TypeError, match="InvariantStatus"):
        InvariantObservation("INV-01", "PASS")


def test_exact_comparator_uses_canonical_structured_values():
    definition = InvariantDefinition("INV-EXACT", "Entity", "$.entity")
    observation = compare_invariant_values(
        definition, {"name": "cafe\u0301", "id": 7}, {"id": 7, "name": "café"}
    )
    assert observation.status is InvariantStatus.PASS


def test_set_comparator_ignores_order_and_duplicate_members():
    definition = InvariantDefinition(
        "INV-SET", "Entity set", "$.entities", comparison="SET_EQUAL"
    )
    observation = compare_invariant_values(
        definition, ["A", "B", "A"], ["B", "A"]
    )
    assert observation.status is InvariantStatus.PASS


def test_numeric_tolerance_comparator_and_invalid_values():
    definition = InvariantDefinition(
        "INV-NUM", "Quantity", "$.quantity", comparison="NUMERIC_TOLERANCE",
        tolerance=0.01,
    )
    assert compare_invariant_values(definition, 10.0, 10.005).status is InvariantStatus.PASS
    assert compare_invariant_values(definition, 10.0, 10.1).status is InvariantStatus.FAIL
    assert compare_invariant_values(definition, True, 1).status is InvariantStatus.FAIL
    with pytest.raises(ValueError, match="requires a finite"):
        InvariantDefinition(
            "INV-BAD", "Bad tolerance", "$.quantity",
            comparison="NUMERIC_TOLERANCE", tolerance=-0.1,
        )


def test_comparator_returns_unknown_when_values_are_unavailable():
    definition = InvariantDefinition("INV-MISSING", "Entity", "$.entity")
    observation = compare_invariant_values(
        definition, None, {"id": 1}, source_present=False
    )
    assert observation.status is InvariantStatus.UNKNOWN


def test_missing_observations_produce_undefined_metrics_not_zero():
    report = evaluate_invariants(
        [InvariantDefinition("INV-01", "Entity preserved", "$.entity")], []
    )
    assert report.unknown == 1
    assert report.semantic_fidelity is None
    assert report.semantic_loss is None


def test_duplicate_and_undeclared_invariants_are_rejected():
    definition = InvariantDefinition("INV-01", "Entity preserved", "$.entity")
    with pytest.raises(ValueError, match="duplicate"):
        evaluate_invariants([definition, definition], [])
    with pytest.raises(ValueError, match="undeclared"):
        evaluate_invariants(
            [definition], [InvariantObservation("INV-99", InvariantStatus.PASS)]
        )


def test_provenance_chain_builds_and_verifies():
    timestamp = datetime(2026, 1, 1, tzinfo=UTC)
    first = build_provenance_record(
        record_id="REC-001", activity="normalise",
        input_value={"text": "hello"}, output_value={"text": "Hello"},
        agent="test-agent", created_at=timestamp,
    )
    second = build_provenance_record(
        record_id="REC-002", activity="translate",
        input_value={"text": "Hello"}, output_value={"text": "வணக்கம்"},
        agent="test-agent", previous_record=first, created_at=timestamp,
    )
    assert verify_provenance_chain([first, second]) == []


def test_provenance_chain_detects_tampering_and_reordering():
    timestamp = datetime(2026, 1, 1, tzinfo=UTC)
    first = build_provenance_record(
        record_id="REC-001", activity="normalise",
        input_value={"text": "hello"}, output_value={"text": "Hello"},
        agent="test-agent", created_at=timestamp,
    )
    second = build_provenance_record(
        record_id="REC-002", activity="translate",
        input_value={"text": "Hello"}, output_value={"text": "வணக்கம்"},
        agent="test-agent", previous_record=first, created_at=timestamp,
    )
    tampered = replace(second, activity="tampered")
    assert any(
        "RECORD_DIGEST_MISMATCH" in error
        for error in verify_provenance_chain([first, tampered])
    )
    assert any(
        "PREVIOUS_DIGEST_MISMATCH" in error
        for error in verify_provenance_chain([second, first])
    )


def test_empty_provenance_chain_fails_closed():
    assert verify_provenance_chain([]) == ["CHAIN_EMPTY"]


def test_provenance_record_serialization_matches_schema():
    record = build_provenance_record(
        record_id="REC-SCHEMA",
        activity="validate",
        input_value={"text": "source"},
        output_value={"text": "target"},
        agent="test-agent",
        created_at=datetime(2026, 1, 1, tzinfo=UTC),
    )
    schema_path = (
        Path(__file__).parents[1] / "schemas" / "semantic-provenance-record.schema.json"
    )
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    validator.validate(record.to_dict())


def test_provenance_chain_detects_broken_data_flow_continuity():
    timestamp = datetime(2026, 1, 1, tzinfo=UTC)
    first = build_provenance_record(
        record_id="REC-001", activity="normalise",
        input_value={"text": "hello"}, output_value={"text": "Hello"},
        agent="test-agent", created_at=timestamp,
    )
    second = build_provenance_record(
        record_id="REC-002", activity="translate",
        input_value={"text": "different input"}, output_value={"text": "வணக்கம்"},
        agent="test-agent", previous_record=first, created_at=timestamp,
    )
    errors = verify_provenance_chain([first, second])
    assert "DATA_FLOW_MISMATCH:REC-002" in errors

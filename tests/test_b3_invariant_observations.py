import json
from pathlib import Path

import pytest

from b3_invariant_observations import (
    B3InvariantObservationError,
    evaluate_b3_invariants,
)
from invariant_registry import validate_invariant_registry
from semantic_provenance import InvariantStatus

ROOT = Path(__file__).parents[1]
REGISTRY_SCHEMA = json.loads(
    (ROOT / "schemas" / "invariant-registry.schema.json").read_text(encoding="utf-8")
)


def _registry(*invariants):
    return {
        "registry_id": "TEST-ONLY-NOT-APPROVED",
        "registry_version": "0.0.1",
        "semantic_schema_version": "0.1.0",
        "invariants": list(invariants),
    }


def _invariant(identifier, path, comparator="EXACT", applicability="ALWAYS", **extra):
    return {
        "invariant_id": identifier,
        "description": "Test-only diagnostic invariant",
        "semantic_path": path,
        "category": "OTHER",
        "criticality": "REQUIRED",
        "comparator": comparator,
        "applicability": applicability,
        **extra,
    }


def _evaluate(source, target, registry, context=None):
    report = validate_invariant_registry(registry, REGISTRY_SCHEMA)
    return evaluate_b3_invariants(
        source, target, registry, report,
        contextual_applicability=context,
        evidence_prefix="test-fixture",
    )


def test_exact_comparison_and_traceability_digests():
    registry = _registry(_invariant("I1", "$.value"))
    result = _evaluate({"value": "same"}, {"value": "same"}, registry)
    observation = result.report.observations[0]
    assert observation.status is InvariantStatus.PASS
    assert observation.evidence_ref == "test-fixture:I1:$.value"
    evidence = result.to_evidence_dict()
    assert evidence["source_digest"] == result.source_digest
    assert evidence["registry"]["registry_digest"] == result.registry_digest
    assert evidence["confirmatory"] is False
    assert evidence["execution_authorized"] is False
    assert evidence["registry"]["approved"] is False


def test_source_only_is_omission_and_target_only_is_introduced():
    registry = _registry(
        _invariant("OMITTED", "$.source_value"),
        _invariant("INTRODUCED", "$.target_value"),
    )
    result = _evaluate(
        {"source_value": "retained"},
        {"target_value": "new"},
        registry,
    )
    assert [item.status for item in result.report.observations] == [
        InvariantStatus.FAIL, InvariantStatus.INTRODUCED
    ]
    assert result.report.critical_failed == 1
    assert result.report.introduced == 1


def test_absent_from_both_is_not_applicable():
    registry = _registry(_invariant("ABSENT", "$.missing"))
    result = _evaluate({}, {}, registry)
    assert result.report.observations[0].status is InvariantStatus.NOT_APPLICABLE


def test_set_equal_ignores_order():
    registry = _registry(_invariant("SET", "$.items", comparator="SET_EQUAL"))
    result = _evaluate({"items": ["a", "b"]}, {"items": ["b", "a"]}, registry)
    assert result.report.observations[0].status is InvariantStatus.PASS


@pytest.mark.parametrize(
    ("target", "expected"),
    [(10.5, InvariantStatus.PASS), (10.5001, InvariantStatus.FAIL)],
)
def test_numeric_tolerance_boundary(target, expected):
    registry = _registry(
        _invariant("NUM", "$.measurement", comparator="NUMERIC_TOLERANCE", tolerance=0.5)
    )
    result = _evaluate({"measurement": 10.0}, {"measurement": target}, registry)
    assert result.report.observations[0].status is expected


def test_numeric_comparison_rejects_boolean_values():
    registry = _registry(
        _invariant("NUM", "$.measurement", comparator="NUMERIC_TOLERANCE", tolerance=0.5)
    )
    result = _evaluate({"measurement": 10.0}, {"measurement": True}, registry)
    assert result.report.observations[0].status is InvariantStatus.FAIL


@pytest.mark.parametrize("value", [float("inf"), float("nan")])
def test_non_finite_records_fail_closed_before_digesting(value):
    registry = _registry(
        _invariant("NUM", "$.measurement", comparator="NUMERIC_TOLERANCE", tolerance=0.5)
    )
    with pytest.raises(B3InvariantObservationError, match="canonical finite JSON"):
        _evaluate({"measurement": 10.0}, {"measurement": value}, registry)


def test_contextual_without_decision_is_unknown_and_explicit_false_is_not_applicable():
    registry = _registry(_invariant("CTX", "$.value", applicability="CONTEXTUAL"))
    unknown = _evaluate({"value": 1}, {"value": 1}, registry)
    not_applicable = _evaluate({"value": 1}, {"value": 1}, registry, {"CTX": False})
    assert unknown.report.observations[0].status is InvariantStatus.UNKNOWN
    assert not_applicable.report.observations[0].status is InvariantStatus.NOT_APPLICABLE


def test_when_present_target_only_remains_introduced():
    registry = _registry(_invariant("FIELD", "$.value", applicability="WHEN_PRESENT"))
    result = _evaluate({}, {"value": 1}, registry)
    assert result.report.observations[0].status is InvariantStatus.INTRODUCED


def test_registry_digest_mismatch_fails_closed():
    registry = _registry(_invariant("I1", "$.value"))
    report = validate_invariant_registry(registry, REGISTRY_SCHEMA)
    changed = {**registry, "registry_version": "0.0.2"}
    with pytest.raises(B3InvariantObservationError, match="digest"):
        evaluate_b3_invariants({"value": 1}, {"value": 1}, changed, report)

from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from semantic_provenance import InvariantDefinition, InvariantObservation, InvariantStatus, evaluate_invariants
from semantic_measurement import build_case_measurement

ROOT = Path(__file__).resolve().parents[1]


def _report():
    definitions = [
        InvariantDefinition("P", "Preserved", "$.p"),
        InvariantDefinition("F", "Failed", "$.f"),
        InvariantDefinition("U", "Unknown", "$.u"),
        InvariantDefinition("N", "Not applicable", "$.n", "OPTIONAL"),
        InvariantDefinition("I", "Introduced", "$.i"),
    ]
    observations = [
        InvariantObservation("P", InvariantStatus.PASS),
        InvariantObservation("F", InvariantStatus.FAIL),
        InvariantObservation("N", InvariantStatus.NOT_APPLICABLE),
        InvariantObservation("I", InvariantStatus.INTRODUCED),
    ]
    return evaluate_invariants(definitions, observations)


def test_case_measurement_preserves_all_status_counts_and_denominator():
    result = build_case_measurement("CASE-1", "B3", _report())
    assert result.determinate_denominator == 2
    assert result.prototype_semantic_fidelity == 0.5
    assert result.prototype_semantic_loss == 0.5
    assert result.unknown == 1
    assert result.not_applicable == 1
    assert result.introduced == 1
    assert result.to_dict()["status_counts"]["UNKNOWN"] == 1


def test_zero_determinate_denominator_is_undefined_not_zero():
    from semantic_provenance import InvariantDefinition
    report = evaluate_invariants([InvariantDefinition("U", "Unknown", "$.u")], [])
    result = build_case_measurement("CASE-EMPTY", "B1", report)
    assert result.determinate_denominator == 0
    assert result.prototype_semantic_fidelity is None
    assert result.prototype_semantic_loss is None


def test_measurement_serialization_matches_schema():
    result = build_case_measurement("CASE-1", "B3", _report())
    schema = json.loads((ROOT / "schemas/case-measurement.schema.json").read_text())
    Draft202012Validator(schema).validate(result.to_dict())


def test_measurement_rejects_empty_case_or_condition():
    with pytest.raises(ValueError, match="case_id"):
        build_case_measurement(" ", "B3", _report())
    with pytest.raises(ValueError, match="condition_id"):
        build_case_measurement("CASE-1", " ", _report())


def test_measurement_rejects_inconsistent_metric_values():
    report = _report()
    from dataclasses import replace
    with pytest.raises(ValueError, match="semantic_fidelity"):
        build_case_measurement("CASE-1", "B3", replace(report, semantic_fidelity=0.99))


def test_measurement_rejects_count_inconsistency():
    from dataclasses import replace
    with pytest.raises(ValueError, match="status counts"):
        build_case_measurement("CASE-1", "B3", replace(_report(), total=99))

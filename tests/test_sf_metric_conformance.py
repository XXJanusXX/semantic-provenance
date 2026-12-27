from __future__ import annotations

import pytest

from semantic_provenance import (
    InvariantDefinition,
    InvariantObservation,
    InvariantStatus,
    evaluate_invariants,
)


def test_sf_matches_metric_spec_equal_weight_determinate_invariants():
    definitions = [
        InvariantDefinition("REQ-PASS", "Required pass", "$.entity", "REQUIRED"),
        InvariantDefinition("OPT-FAIL", "Optional fail", "$.attribute", "OPTIONAL"),
        InvariantDefinition("REQ-UNKNOWN", "Unknown", "$.relation", "REQUIRED"),
        InvariantDefinition("OPT-NA", "Not applicable", "$.quantity", "OPTIONAL"),
        InvariantDefinition("REQ-INTRO", "Introduced", "$.event", "REQUIRED"),
    ]
    observations = [
        InvariantObservation("REQ-PASS", InvariantStatus.PASS),
        InvariantObservation("OPT-FAIL", InvariantStatus.FAIL),
        InvariantObservation("REQ-UNKNOWN", InvariantStatus.UNKNOWN),
        InvariantObservation("OPT-NA", InvariantStatus.NOT_APPLICABLE),
        InvariantObservation("REQ-INTRO", InvariantStatus.INTRODUCED),
    ]

    report = evaluate_invariants(definitions, observations)

    # Metric Spec v0.2: equal weight over determinately evaluated PASS/FAIL
    # invariants; UNKNOWN, NOT_APPLICABLE and INTRODUCED do not enter this ratio.
    assert report.passed == 1
    assert report.failed == 1
    assert report.unknown == 1
    assert report.not_applicable == 1
    assert report.metric_unknown == 2
    assert report.introduced == 1
    assert report.semantic_fidelity == pytest.approx(0.5)
    assert report.semantic_loss == pytest.approx(0.5)
    assert report.semantic_fidelity + report.semantic_loss == pytest.approx(1.0)


@pytest.mark.parametrize(
    "status",
    [InvariantStatus.UNKNOWN, InvariantStatus.NOT_APPLICABLE, InvariantStatus.INTRODUCED],
)
def test_non_determinate_only_case_has_undefined_sf_and_sl(status):
    report = evaluate_invariants(
        [InvariantDefinition("INV-1", "Invariant", "$.entity")],
        [InvariantObservation("INV-1", status)],
    )

    assert report.semantic_fidelity is None
    assert report.semantic_loss is None
    assert report.metric_unknown == (0 if status is InvariantStatus.INTRODUCED else 1)


def test_criticality_does_not_change_primary_equal_weight_metric():
    definitions = [
        InvariantDefinition("CRITICAL", "Critical failure", "$.entity", "REQUIRED"),
        InvariantDefinition("OPTIONAL", "Optional pass", "$.attribute", "OPTIONAL"),
    ]
    observations = [
        InvariantObservation("CRITICAL", InvariantStatus.FAIL),
        InvariantObservation("OPTIONAL", InvariantStatus.PASS),
    ]

    report = evaluate_invariants(definitions, observations)

    assert report.semantic_fidelity == pytest.approx(0.5)
    assert report.semantic_loss == pytest.approx(0.5)
    assert report.critical_failed == 1

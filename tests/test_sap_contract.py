from dataclasses import replace

import pytest

from sap_contract import (
    EndpointSpec,
    EndpointStatistic,
    SAPStatus,
    adjust_p_values,
    create_sap_plan,
    freeze_sap_plan,
    run_sap_analysis,
    verify_frozen_sap_plan,
)


def _plan():
    return create_sap_plan(
        plan_id="sap-001",
        version="1.0.0",
        endpoints=[
            EndpointSpec(
                "H1", "H1", "PRIMARY", "paired semantic fidelity difference",
                "eligible benchmark cases", "paired-method-v1", "retain missing outcomes",
                "primary-family",
            ),
            EndpointSpec(
                "H2", "H2", "SECONDARY", "reconciliation failure rate difference",
                "eligible benchmark cases", "binary-method-v1", "retain missing outcomes",
                "secondary-family",
            ),
        ],
    )


def test_sap_requires_complete_primary_endpoint_and_freeze_approval():
    plan = _plan()
    assert plan.status is SAPStatus.DRAFT
    with pytest.raises(ValueError, match="approval_reference"):
        freeze_sap_plan(
            plan, approval_reference="", frozen_at="2026-01-01T00:00:00Z"
        )
    frozen = freeze_sap_plan(
        plan, approval_reference="approved-protocol-ref-001",
        frozen_at="2026-01-01T00:00:00Z",
    )
    assert verify_frozen_sap_plan(frozen)


def test_frozen_sap_digest_detects_endpoint_mutation():
    frozen = freeze_sap_plan(
        _plan(), approval_reference="approved-ref", frozen_at="2026-01-01T00:00:00Z"
    )
    mutated = replace(frozen, version="2.0.0")
    assert not verify_frozen_sap_plan(mutated)


def test_sap_runner_uses_only_registered_declared_methods():
    frozen = freeze_sap_plan(
        _plan(), approval_reference="approved-ref", frozen_at="2026-01-01T00:00:00Z"
    )

    def method(data, endpoint):
        return EndpointStatistic(
            endpoint.endpoint_id, len(data), 0.2, (0.1, 0.3), 0.01,
            endpoint.analysis_method, {"fixture": True},
        )

    report = run_sap_analysis(
        frozen,
        observations={"H1": [1, 2, 3], "H2": [0, 1]},
        methods={"paired-method-v1": method, "binary-method-v1": method},
    )
    assert report.plan_digest == frozen.plan_digest
    assert report.adjusted_p_values == {"H1": 0.01, "H2": 0.01}


def test_sap_runner_refuses_draft_or_unregistered_method():
    with pytest.raises(ValueError, match="frozen SAP"):
        run_sap_analysis(_plan(), observations={}, methods={})
    frozen = freeze_sap_plan(
        _plan(), approval_reference="approved-ref", frozen_at="2026-01-01T00:00:00Z"
    )
    with pytest.raises(ValueError, match="not registered"):
        run_sap_analysis(
            frozen, observations={"H1": [1], "H2": [1]}, methods={}
        )


def test_p_value_adjustments_are_monotonic_and_bounded():
    values = {"a": 0.01, "b": 0.04, "c": 0.03}
    assert adjust_p_values(values, method="BONFERRONI") == {
        "a": 0.03, "b": 0.12, "c": 0.09
    }
    assert adjust_p_values(values, method="HOLM") == {
        "a": 0.03, "c": 0.06, "b": 0.06
    }

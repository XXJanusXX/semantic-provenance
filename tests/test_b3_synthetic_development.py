from dataclasses import replace

import pytest

from b3_synthetic_development import B3DevelopmentError, B3SyntheticDevelopmentOrchestrator
from semantic_reconciliation import SemanticChangeType
from synthetic_cases import generate_synthetic_boundary_cases


def test_b3_synthetic_orchestrator_runs_all_registered_fixtures():
    runner = B3SyntheticDevelopmentOrchestrator()
    cases = generate_synthetic_boundary_cases()
    assert len(cases) == 11
    results = [runner.run_case(case) for case in cases]
    assert all(result.source_validation.valid for result in results)
    assert all(result.target_validation.valid for result in results)
    assert all(result.evidence_scope == "SYNTHETIC_DEVELOPMENT_ONLY" for result in results)
    assert all(result.confirmatory is False for result in results)
    observed = {
        result.case_id: {change.change_type for change in result.reconciliation.changes}
        for result in results
    }
    assert SemanticChangeType.PRESERVED in observed["SYN-PRESERVED-001"]
    assert SemanticChangeType.OMITTED in observed["SYN-OMITTED-001"]
    assert SemanticChangeType.POLARITY_REVERSAL in observed["SYN-POLARITY-001"]
    assert SemanticChangeType.UNIT_CONVERSION in observed["SYN-UNIT-CONVERSION-001"]
    assert SemanticChangeType.UNIT_ERROR in observed["SYN-UNIT-ERROR-001"]


def test_b3_rejects_modified_or_unregistered_fixture():
    runner = B3SyntheticDevelopmentOrchestrator()
    case = generate_synthetic_boundary_cases()[0]
    changed = replace(case, target_record={**case.target_record, "record_id": "forged"})
    with pytest.raises(B3DevelopmentError, match="unchanged registered"):
        runner.run_case(changed)


def test_b3_rejects_non_fixture_inputs():
    with pytest.raises(B3DevelopmentError, match="only SyntheticBoundaryCase"):
        B3SyntheticDevelopmentOrchestrator().run_case({"record_id": "real"})

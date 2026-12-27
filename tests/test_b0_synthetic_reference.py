from dataclasses import replace

import pytest

from b0_synthetic_reference import B0ReferenceError, B0SyntheticReferenceRunner
from semantic_reconciliation import SemanticChangeType
from synthetic_cases import generate_synthetic_boundary_cases


def test_b0_reference_runner_processes_all_registered_synthetic_pairs():
    runner = B0SyntheticReferenceRunner()
    cases = generate_synthetic_boundary_cases()
    results = [runner.run_case(case) for case in cases]

    assert len(results) == 11
    assert all(result.source_validation.valid for result in results)
    assert all(result.target_validation.valid for result in results)
    assert all(result.evidence_scope == "SYNTHETIC_B0_REFERENCE_ONLY" for result in results)
    assert all(result.confirmatory is False for result in results)
    assert all(result.execution_authorized is False for result in results)
    assert all(result.transformation_executed is False for result in results)


def test_b0_reference_runner_reports_expected_diagnostic_boundaries():
    runner = B0SyntheticReferenceRunner()
    cases = {case.case_id: case for case in generate_synthetic_boundary_cases()}
    results = {
        case_id: runner.run_case(case)
        for case_id, case in cases.items()
    }
    observed = {
        case_id: {change.change_type for change in result.reconciliation.changes}
        for case_id, result in results.items()
    }

    assert SemanticChangeType.PRESERVED in observed["SYN-PRESERVED-001"]
    assert SemanticChangeType.OMITTED in observed["SYN-OMITTED-001"]
    assert SemanticChangeType.POLARITY_REVERSAL in observed["SYN-POLARITY-001"]
    assert SemanticChangeType.UNIT_CONVERSION in observed["SYN-UNIT-CONVERSION-001"]
    assert SemanticChangeType.UNIT_ERROR in observed["SYN-UNIT-ERROR-001"]


def test_b0_reference_runner_rejects_modified_or_unregistered_fixtures():
    runner = B0SyntheticReferenceRunner()
    case = generate_synthetic_boundary_cases()[0]
    changed = replace(case, target_record={**case.target_record, "record_id": "forged"})

    with pytest.raises(B0ReferenceError, match="unchanged registered"):
        runner.run_case(changed)


def test_b0_reference_runner_rejects_non_fixture_inputs():
    with pytest.raises(B0ReferenceError, match="only SyntheticBoundaryCase"):
        B0SyntheticReferenceRunner().run_case({"record_id": "not-a-fixture"})


def test_b0_reference_runner_does_not_mutate_registered_fixture():
    runner = B0SyntheticReferenceRunner()
    case = generate_synthetic_boundary_cases()[0]
    original_source = {**case.source_record}
    original_target = {**case.target_record}

    runner.run_case(case)

    assert case.source_record == original_source
    assert case.target_record == original_target

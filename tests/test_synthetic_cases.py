from semantic_reconciliation import SemanticChangeType, reconcile_semantic_records
from synthetic_cases import generate_synthetic_boundary_cases


def test_synthetic_boundary_cases_match_declared_taxonomy():
    cases = generate_synthetic_boundary_cases()
    assert len({case.case_id for case in cases}) == len(cases)
    for case in cases:
        report = reconcile_semantic_records(case.source_record, case.target_record)
        if case.category is SemanticChangeType.PRESERVED:
            assert len(report.changes) == 1, case.case_id
            assert report.changes[0].change_type is case.category, case.case_id
        else:
            assert len(report.changed) == 1, case.case_id
            assert report.changed[0].change_type is case.category, case.case_id

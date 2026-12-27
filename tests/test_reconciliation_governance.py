from __future__ import annotations

import pytest

from reconciliation_governance import (
    ApplicabilityRule,
    ApplicabilityStatus,
    FindingCategory,
    ReconciliationFinding,
    decide_applicability,
    finding_category_for_change,
)


@pytest.mark.parametrize(
    ("rule", "source_present", "expected"),
    [
        (ApplicabilityRule.ALWAYS, False, ApplicabilityStatus.APPLICABLE),
        (ApplicabilityRule.WHEN_PRESENT, True, ApplicabilityStatus.APPLICABLE),
        (ApplicabilityRule.WHEN_PRESENT, False, ApplicabilityStatus.NOT_APPLICABLE),
    ],
)
def test_non_contextual_applicability_rules(rule, source_present, expected):
    assert decide_applicability(rule, source_present=source_present).status is expected


def test_unresolved_contextual_applicability_remains_unknown():
    decision = decide_applicability(
        ApplicabilityRule.CONTEXTUAL, source_present=True
    )
    assert decision.status is ApplicabilityStatus.UNKNOWN


@pytest.mark.parametrize(
    ("context_applicable", "expected"),
    [
        (True, ApplicabilityStatus.APPLICABLE),
        (False, ApplicabilityStatus.NOT_APPLICABLE),
    ],
)
def test_contextual_decision_requires_and_preserves_rationale(context_applicable, expected):
    decision = decide_applicability(
        ApplicabilityRule.CONTEXTUAL,
        source_present=True,
        context_applicable=context_applicable,
        rationale="Case context was reviewed against the declared rule.",
    )
    assert decision.status is expected
    assert decision.rationale.startswith("Case context")


def test_contextual_decision_without_rationale_is_rejected():
    with pytest.raises(ValueError, match="requires a rationale"):
        decide_applicability(
            ApplicabilityRule.CONTEXTUAL,
            source_present=True,
            context_applicable=True,
        )


def test_invalid_applicability_inputs_fail_closed():
    with pytest.raises(TypeError, match="source_present"):
        decide_applicability(ApplicabilityRule.ALWAYS, source_present=1)  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="rule"):
        decide_applicability("ALWAYS", source_present=True)  # type: ignore[arg-type]


@pytest.mark.parametrize("category", list(FindingCategory))
def test_finding_records_category_rationale_and_evidence(category):
    finding = ReconciliationFinding(
        "CASE-001",
        "INV-POLARITY",
        category,
        "Reviewed against the adjudicated source record.",
        ("evidence://case-001/source",),
    )
    assert finding.category is category
    assert finding.evidence_refs == ("evidence://case-001/source",)


def test_finding_requires_non_empty_evidence_and_rationale():
    with pytest.raises(ValueError, match="evidence_refs"):
        ReconciliationFinding(
            "CASE-001", "INV-POLARITY", FindingCategory.OMISSION, "Reviewed.", ()
        )
    with pytest.raises(ValueError, match="rationale"):
        ReconciliationFinding(
            "CASE-001",
            "INV-POLARITY",
            FindingCategory.OMISSION,
            " ",
            ("evidence://case-001/source",),
        )


def test_finding_rejects_untyped_category():
    with pytest.raises(TypeError, match="FindingCategory"):
        ReconciliationFinding(
            "CASE-001",
            "INV-POLARITY",
            "OMISSION",  # type: ignore[arg-type]
            "Reviewed.",
            ("evidence://case-001/source",),
        )


@pytest.mark.parametrize(
    ("change_type", "category"),
    [
        ("PRESERVED", FindingCategory.PRESERVED),
        ("OMITTED", FindingCategory.OMISSION),
        ("INTRODUCED", FindingCategory.INTRODUCED),
        ("SUBSTITUTED", FindingCategory.SUBSTITUTION),
        ("POLARITY_REVERSAL", FindingCategory.POLARITY_REVERSAL),
        ("RELATION_CHANGED", FindingCategory.RELATION_CHANGE),
        ("TEMPORAL_SHIFT", FindingCategory.TEMPORAL_SHIFT),
        ("UNIT_CONVERSION", FindingCategory.QUANTITY_UNIT_CONVERSION),
        ("UNIT_ERROR", FindingCategory.QUANTITY_UNIT_ERROR),
        ("MODALITY_CHANGED", FindingCategory.MODALITY_CHANGE),
        ("CONTRADICTION", FindingCategory.CONTRADICTION),
    ],
)
def test_reconciliation_change_types_map_to_governance_categories(change_type, category):
    assert finding_category_for_change(change_type) is category


def test_unknown_reconciliation_change_type_is_rejected():
    with pytest.raises(ValueError, match="unsupported semantic change type"):
        finding_category_for_change("UNRECOGNIZED")


def test_empty_reconciliation_change_type_is_rejected():
    with pytest.raises(TypeError, match="non-empty string"):
        finding_category_for_change(" ")

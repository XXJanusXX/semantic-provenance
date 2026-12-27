"""Explicit applicability and evidence-bearing reconciliation governance contracts.

These contracts record adjudicated decisions. They do not infer semantic labels,
change the frozen registry schema, or define empirical endpoint calculations.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class ApplicabilityRule(StrEnum):
    ALWAYS = "ALWAYS"
    WHEN_PRESENT = "WHEN_PRESENT"
    CONTEXTUAL = "CONTEXTUAL"


class ApplicabilityStatus(StrEnum):
    APPLICABLE = "APPLICABLE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    UNKNOWN = "UNKNOWN"


class FindingCategory(StrEnum):
    PRESERVED = "PRESERVED"
    OMISSION = "OMISSION"
    SUBSTITUTION = "SUBSTITUTION"
    POLARITY_REVERSAL = "POLARITY_REVERSAL"
    RELATION_CHANGE = "RELATION_CHANGE"
    TEMPORAL_SHIFT = "TEMPORAL_SHIFT"
    MODALITY_CHANGE = "MODALITY_CHANGE"
    QUANTITY_UNIT_ERROR = "QUANTITY_UNIT_ERROR"
    QUANTITY_UNIT_CONVERSION = "QUANTITY_UNIT_CONVERSION"
    CONTRADICTION = "CONTRADICTION"
    INTRODUCED = "INTRODUCED"
    INDETERMINATE = "INDETERMINATE"
    NOT_APPLICABLE = "NOT_APPLICABLE"


@dataclass(frozen=True, slots=True)
class ApplicabilityDecision:
    status: ApplicabilityStatus
    rationale: str

    def __post_init__(self) -> None:
        if not isinstance(self.status, ApplicabilityStatus):
            raise TypeError("status must be an ApplicabilityStatus")
        if not isinstance(self.rationale, str) or not self.rationale.strip():
            raise ValueError("rationale must be a non-empty string")


@dataclass(frozen=True, slots=True)
class ReconciliationFinding:
    case_id: str
    invariant_id: str
    category: FindingCategory
    rationale: str
    evidence_refs: tuple[str, ...]

    def __post_init__(self) -> None:
        for name, value in (
            ("case_id", self.case_id),
            ("invariant_id", self.invariant_id),
            ("rationale", self.rationale),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if not isinstance(self.category, FindingCategory):
            raise TypeError("category must be a FindingCategory")
        if (
            not isinstance(self.evidence_refs, tuple)
            or not self.evidence_refs
            or any(not isinstance(ref, str) or not ref.strip() for ref in self.evidence_refs)
        ):
            raise ValueError("evidence_refs must be a non-empty tuple of non-empty strings")


def decide_applicability(
    rule: ApplicabilityRule,
    *,
    source_present: bool,
    context_applicable: bool | None = None,
    rationale: str = "",
) -> ApplicabilityDecision:
    """Resolve applicability; unresolved contextual decisions remain UNKNOWN."""
    if not isinstance(rule, ApplicabilityRule):
        raise TypeError("rule must be an ApplicabilityRule")
    if not isinstance(source_present, bool):
        raise TypeError("source_present must be a bool")
    if context_applicable is not None and not isinstance(context_applicable, bool):
        raise TypeError("context_applicable must be bool or None")
    if not isinstance(rationale, str):
        raise TypeError("rationale must be a string")

    if rule is ApplicabilityRule.ALWAYS:
        return ApplicabilityDecision(
            ApplicabilityStatus.APPLICABLE, "Applicability rule is ALWAYS."
        )
    if rule is ApplicabilityRule.WHEN_PRESENT:
        status = (
            ApplicabilityStatus.APPLICABLE
            if source_present
            else ApplicabilityStatus.NOT_APPLICABLE
        )
        return ApplicabilityDecision(
            status, "Source presence determines WHEN_PRESENT applicability."
        )
    if context_applicable is None:
        return ApplicabilityDecision(
            ApplicabilityStatus.UNKNOWN,
            rationale.strip() or "Contextual applicability has not been adjudicated.",
        )
    if not rationale.strip():
        raise ValueError("an adjudicated contextual decision requires a rationale")
    status = (
        ApplicabilityStatus.APPLICABLE
        if context_applicable
        else ApplicabilityStatus.NOT_APPLICABLE
    )
    return ApplicabilityDecision(status, rationale.strip())


_CHANGE_TYPE_TO_FINDING_CATEGORY = {
    "PRESERVED": FindingCategory.PRESERVED,
    "OMITTED": FindingCategory.OMISSION,
    "INTRODUCED": FindingCategory.INTRODUCED,
    "SUBSTITUTED": FindingCategory.SUBSTITUTION,
    "POLARITY_REVERSAL": FindingCategory.POLARITY_REVERSAL,
    "RELATION_CHANGED": FindingCategory.RELATION_CHANGE,
    "TEMPORAL_SHIFT": FindingCategory.TEMPORAL_SHIFT,
    "UNIT_CONVERSION": FindingCategory.QUANTITY_UNIT_CONVERSION,
    "UNIT_ERROR": FindingCategory.QUANTITY_UNIT_ERROR,
    "MODALITY_CHANGED": FindingCategory.MODALITY_CHANGE,
    "CONTRADICTION": FindingCategory.CONTRADICTION,
}


def finding_category_for_change(change_type: str) -> FindingCategory:
    """Map the deterministic reconciliation taxonomy to the governance taxonomy.

    String input avoids a module dependency from governance back to the
    reconciliation engine while preserving an explicit, exhaustive boundary.
    """
    if not isinstance(change_type, str) or not change_type.strip():
        raise TypeError("change_type must be a non-empty string")
    try:
        return _CHANGE_TYPE_TO_FINDING_CATEGORY[change_type]
    except KeyError as exc:
        raise ValueError(f"unsupported semantic change type: {change_type}") from exc


__all__ = [
    "ApplicabilityDecision",
    "ApplicabilityRule",
    "ApplicabilityStatus",
    "FindingCategory",
    "ReconciliationFinding",
    "decide_applicability",
    "finding_category_for_change",
]

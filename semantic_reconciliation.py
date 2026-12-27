"""Governed invariant-registry and semantic-reconciliation contracts.

This module records explicit decisions; it does not infer semantic labels from text.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from math import isfinite
from typing import Any, Mapping


class ApplicabilityRule(StrEnum):
    ALWAYS = "ALWAYS"
    WHEN_PRESENT = "WHEN_PRESENT"
    CONTEXTUAL = "CONTEXTUAL"


class ApplicabilityStatus(StrEnum):
    APPLICABLE = "APPLICABLE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    UNKNOWN = "UNKNOWN"


class ReconciliationCategory(StrEnum):
    PRESERVED = "PRESERVED"
    OMISSION = "OMISSION"
    SUBSTITUTION = "SUBSTITUTION"
    POLARITY_REVERSAL = "POLARITY_REVERSAL"
    RELATION_CHANGE = "RELATION_CHANGE"
    TEMPORAL_SHIFT = "TEMPORAL_SHIFT"
    MODALITY_CHANGE = "MODALITY_CHANGE"
    QUANTITY_UNIT_ERROR = "QUANTITY_UNIT_ERROR"
    CONTRADICTION = "CONTRADICTION"
    INTRODUCED = "INTRODUCED"
    INDETERMINATE = "INDETERMINATE"
    NOT_APPLICABLE = "NOT_APPLICABLE"


@dataclass(frozen=True, slots=True)
class ApplicabilityDecision:
    status: ApplicabilityStatus
    rationale: str


@dataclass(frozen=True, slots=True)
class ReconciliationFinding:
    case_id: str
    invariant_id: str
    category: ReconciliationCategory
    rationale: str
    evidence_refs: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for name, value in (("case_id", self.case_id), ("invariant_id", self.invariant_id),
                            ("rationale", self.rationale)):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if not isinstance(self.category, ReconciliationCategory):
            raise TypeError("category must be a ReconciliationCategory")
        if not isinstance(self.evidence_refs, tuple) or any(
            not isinstance(ref, str) or not ref.strip() for ref in self.evidence_refs
        ):
            raise ValueError("evidence_refs must be a tuple of non-empty strings")


def decide_applicability(
    rule: ApplicabilityRule,
    *,
    source_present: bool,
    context_applicable: bool | None = None,
    rationale: str = "",
) -> ApplicabilityDecision:
    """Resolve declared applicability without treating missing evidence as absence."""
    if not isinstance(rule, ApplicabilityRule):
        raise TypeError("rule must be an ApplicabilityRule")
    if rule is ApplicabilityRule.ALWAYS:
        return ApplicabilityDecision(ApplicabilityStatus.APPLICABLE, "Rule is ALWAYS.")
    if rule is ApplicabilityRule.WHEN_PRESENT:
        status = ApplicabilityStatus.APPLICABLE if source_present else ApplicabilityStatus.NOT_APPLICABLE
        return ApplicabilityDecision(status, "Source presence determines WHEN_PRESENT applicability.")
    if context_applicable is None:
        return ApplicabilityDecision(
            ApplicabilityStatus.UNKNOWN,
            rationale.strip() or "Contextual applicability has not been adjudicated.",
        )
    if not rationale.strip():
        raise ValueError("contextual applicability decisions require a rationale")
    status = (
        ApplicabilityStatus.APPLICABLE
        if context_applicable
        else ApplicabilityStatus.NOT_APPLICABLE
    )
    return ApplicabilityDecision(status, rationale.strip())


def validate_registry_payload(registry: Mapping[str, Any]) -> tuple[str, ...]:
    """Return deterministic semantic registry errors beyond JSON Schema validation."""
    if not isinstance(registry, Mapping):
        raise TypeError("registry must be a mapping")
    errors: list[str] = []
    invariants = registry.get("invariants")
    if not isinstance(invariants, list):
        return ("invariants must be an array",)
    seen: set[str] = set()
    for index, item in enumerate(invariants):
        prefix = f"invariants[{index}]"
        if not isinstance(item, Mapping):
            errors.append(f"{prefix} must be an object")
            continue
        identifier = item.get("invariant_id")
        if isinstance(identifier, str):
            if identifier in seen:
                errors.append(f"{prefix}.invariant_id duplicates {identifier!r}")
            seen.add(identifier)
        comparator = item.get("comparator")
        tolerance = item.get("tolerance")
        if comparator == "NUMERIC_TOLERANCE":
            if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)):
                errors.append(f"{prefix}.tolerance must be numeric")
            elif not isfinite(tolerance) or tolerance < 0:
                errors.append(f"{prefix}.tolerance must be finite and non-negative")
        elif tolerance is not None:
            errors.append(f"{prefix}.tolerance is only valid for NUMERIC_TOLERANCE")
        if item.get("applicability") == "CONTEXTUAL" and not str(
            item.get("applicability_rationale", "")
        ).strip():
            errors.append(f"{prefix}.applicability_rationale is required for CONTEXTUAL")
        if not isinstance(item.get("failure_modes", []), list):
            errors.append(f"{prefix}.failure_modes must be an array")
    return tuple(errors)


__all__ = [
    "ApplicabilityDecision", "ApplicabilityRule", "ApplicabilityStatus",
    "ReconciliationCategory", "ReconciliationFinding", "decide_applicability",
    "validate_registry_payload",
]

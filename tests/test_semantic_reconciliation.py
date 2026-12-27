from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, ValidationError

from semantic_reconciliation import (
    ApplicabilityRule, ApplicabilityStatus, ReconciliationCategory,
    ReconciliationFinding, decide_applicability, validate_registry_payload,
)

ROOT = Path(__file__).resolve().parents[1]


def _registry():
    return {
        "registry_version": "0.2.0",
        "semantic_schema_version": "0.1.0",
        "registry_id": "LENS-RQ1-CORE",
        "invariants": [{
            "invariant_id": "POL-001",
            "description": "Preserve proposition polarity",
            "semantic_path": "$.polarity",
            "category": "POLARITY",
            "criticality": "REQUIRED",
            "comparator": "EXACT",
            "applicability": "ALWAYS",
            "failure_modes": ["OMISSION", "POLARITY_REVERSAL"],
            "rationale": "Polarity changes alter proposition truth conditions.",
            "version": "0.1.0",
        }],
    }


def test_registry_schema_accepts_versioned_invariant_and_failure_modes():
    schema = json.loads((ROOT / "schemas/invariant-registry.schema.json").read_text())
    Draft202012Validator(schema).validate(_registry())


def test_registry_rejects_duplicate_invariant_identifiers():
    registry = _registry()
    registry["invariants"].append(dict(registry["invariants"][0]))
    assert any("duplicates" in error for error in validate_registry_payload(registry))


def test_registry_requires_rationale_for_contextual_applicability():
    schema = json.loads((ROOT / "schemas/invariant-registry.schema.json").read_text())
    item = _registry()
    item["invariants"][0]["applicability"] = "CONTEXTUAL"
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(item)


def test_registry_rejects_tolerance_for_non_numeric_comparator():
    registry = _registry()
    registry["invariants"][0]["tolerance"] = 0.1
    assert any("only valid" in error for error in validate_registry_payload(registry))


def test_applicability_rules_preserve_unknown_context():
    unknown = decide_applicability(ApplicabilityRule.CONTEXTUAL, source_present=True)
    assert unknown.status is ApplicabilityStatus.UNKNOWN
    applicable = decide_applicability(
        ApplicabilityRule.CONTEXTUAL, source_present=True,
        context_applicable=True, rationale="The task requires this constraint.",
    )
    assert applicable.status is ApplicabilityStatus.APPLICABLE
    absent = decide_applicability(ApplicabilityRule.WHEN_PRESENT, source_present=False)
    assert absent.status is ApplicabilityStatus.NOT_APPLICABLE


@pytest.mark.parametrize("category", list(ReconciliationCategory))
def test_reconciliation_finding_requires_auditable_rationale(category):
    finding = ReconciliationFinding("CASE-1", "POL-001", category, "Reviewed against source.")
    assert finding.category is category


def test_reconciliation_finding_rejects_empty_rationale_and_untyped_category():
    with pytest.raises(ValueError, match="rationale"):
        ReconciliationFinding("CASE-1", "POL-001", ReconciliationCategory.OMISSION, " ")
    with pytest.raises(TypeError, match="ReconciliationCategory"):
        ReconciliationFinding("CASE-1", "POL-001", "OMISSION", "Evidence reviewed.")  # type: ignore[arg-type]

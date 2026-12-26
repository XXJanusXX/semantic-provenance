"""Synthetic matched-control checks for B1/B3 manifest contracts.

No model is invoked. These tests validate control parity, not semantic-fidelity
outcomes or hypothesis evidence.
"""
from copy import deepcopy

import pytest

from condition_contract import ConditionManifestError, validate_b1_b3_pair
from synthetic_cases import generate_synthetic_boundary_cases


def _manifest(condition: str, case_id: str, pair_id: str) -> dict:
    manifest = {
        "schema_version": "0.1.0",
        "condition_id": condition,
        "execution_id": f"{condition}-{case_id}",
        "case_id": case_id,
        "comparison_pair_id": pair_id,
        "source_revision": "a" * 40,
        "dataset_manifest_digest": "1" * 64,
        "environment_digest": "2" * 64,
        "configuration_digest": "3" * 64,
        "started_at": "2026-12-27T00:00:00Z",
        "status": "NOT_RUN",
        "confirmatory": False,
        "model_id": "fixture-model:1",
        "model_digest": "4" * 64,
        "task_instruction_digest": "5" * 64,
        "source_input_digest": "6" * 64,
        "seed": 17,
        "temperature": 0.0,
        "top_p": 1.0,
        "num_predict": 512,
    }
    if condition == "B3":
        manifest.update({
            "semantic_contract_digest": "7" * 64,
            "invariant_registry_digest": "8" * 64,
            "validator_version": "0.1.0",
            "reconciliation_version": "0.1.0",
        })
    return manifest


@pytest.mark.parametrize("case", generate_synthetic_boundary_cases(), ids=lambda case: case.case_id)
def test_b1_b3_fixture_pair_has_identical_source_task_model_and_generation_controls(case):
    b1 = _manifest("B1", case.case_id, f"PAIR-{case.case_id}")
    b3 = _manifest("B3", case.case_id, f"PAIR-{case.case_id}")
    validate_b1_b3_pair(b1, b3)


def test_b1_b3_pair_rejects_source_or_model_control_mismatch():
    b1 = _manifest("B1", "SYN-PRESERVED-001", "PAIR-1")
    b3 = _manifest("B3", "SYN-PRESERVED-001", "PAIR-1")
    b3["source_input_digest"] = "9" * 64
    with pytest.raises(ConditionManifestError, match="controlled fields"):
        validate_b1_b3_pair(b1, b3)


def test_b1_b3_pair_rejects_generation_control_mismatch():
    b1 = _manifest("B1", "SYN-PRESERVED-001", "PAIR-1")
    b3 = _manifest("B3", "SYN-PRESERVED-001", "PAIR-1")
    b3["seed"] = 18
    with pytest.raises(ConditionManifestError, match="controlled fields"):
        validate_b1_b3_pair(b1, b3)

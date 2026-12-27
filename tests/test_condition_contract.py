from __future__ import annotations

import copy

import pytest

from condition_contract import (
    CONDITION_DEFINITIONS,
    ConditionId,
    ConditionManifestError,
    validate_b1_b3_pair,
    validate_b3_b4_pair,
    validate_condition_manifest,
    validate_h3_evidence_manifest,
)

D = "a" * 64
COMMIT = "b" * 40


def base_manifest(condition_id, *, confirmatory=True):
    return {
        "schema_version": "0.1.0",
        "condition_id": condition_id,
        "execution_id": f"run-{condition_id}-001",
        "case_id": "case-001",
        "source_revision": COMMIT,
        "dataset_manifest_digest": D,
        "environment_digest": "c" * 64,
        "configuration_digest": "d" * 64,
        "started_at": "2026-12-27T02:00:00Z",
        "status": "COMPLETED",
        "confirmatory": confirmatory,
    }


def model_manifest(condition_id):
    manifest = base_manifest(condition_id)
    manifest.update(
        {
            "comparison_pair_id": "pair-001",
            "model_id": "qwen2.5:7b",
            "model_digest": "e" * 64,
            "task_instruction_digest": "f" * 64,
            "source_input_digest": "1" * 64,
            "seed": 17,
            "temperature": 0.0,
            "top_p": 0.9,
            "num_predict": 256,
        }
    )
    return manifest


def b3_manifest():
    manifest = model_manifest("B3")
    manifest.update(
        {
            "semantic_contract_digest": "2" * 64,
            "invariant_registry_digest": "3" * 64,
            "validator_version": "0.1.0",
            "reconciliation_version": "0.1.0",
        }
    )
    return manifest


def b4_manifest():
    manifest = b3_manifest()
    manifest["condition_id"] = "B4"
    manifest["execution_id"] = "run-B4-001"
    manifest.update(
        {
            "canonicalization_profile": "RFC8785",
            "digest_algorithm": "sha256",
            "provenance_schema_version": "0.1.0",
            "trust_store_digest": "4" * 64,
            "b3_invariant_evaluation_digest": "5" * 64,
            "b3_registry_digest": "3" * 64,
            "b3_source_digest": "6" * 64,
            "b3_target_digest": "7" * 64,
        }
    )
    return manifest


def test_condition_definitions_match_approved_six_condition_design():
    assert set(CONDITION_DEFINITIONS) == set(ConditionId)
    assert CONDITION_DEFINITIONS[ConditionId.B0].startswith("Direct transformation")


def test_b0_direct_reference_does_not_assume_deterministic_adapter():
    manifest = base_manifest("B0", confirmatory=False)
    assert validate_condition_manifest(manifest) is ConditionId.B0


def test_b1_b3_matched_pair_passes_with_same_source_and_model_controls():
    b1 = model_manifest("B1")
    b3 = b3_manifest()
    # B3 adds its LENS contract/system context; the base task and source remain matched.
    assert validate_condition_manifest(b1) is ConditionId.B1
    validate_b1_b3_pair(b1, b3)


def test_b1_b3_pair_rejects_model_or_source_mismatch():
    b1 = model_manifest("B1")
    b3 = b3_manifest()
    b3["model_digest"] = "9" * 64
    with pytest.raises(ConditionManifestError, match="controlled fields"):
        validate_b1_b3_pair(b1, b3)


def test_b3_b4_matched_pair_passes_and_requires_crypto_metadata():
    b3 = b3_manifest()
    b4 = b4_manifest()
    validate_b3_b4_pair(b3, b4)
    del b4["trust_store_digest"]
    with pytest.raises(ConditionManifestError, match="trust_store_digest"):
        validate_condition_manifest(b4)


def test_b3_b4_pair_rejects_provenance_registry_mismatch():
    b3 = b3_manifest()
    b4 = b4_manifest()
    b4["b3_registry_digest"] = "9" * 64
    with pytest.raises(ConditionManifestError, match="registry digest"):
        validate_b3_b4_pair(b3, b4)


def test_b5_is_never_confirmatory():
    manifest = base_manifest("B5", confirmatory=True)
    manifest.update(
        {
            "comparison_pair_id": "pair-001",
            "model_id": "qwen2.5:7b",
            "model_digest": "e" * 64,
            "task_instruction_digest": "f" * 64,
            "source_input_digest": "1" * 64,
            "seed": 1,
            "temperature": 0.0,
            "top_p": 1.0,
            "num_predict": 64,
            "semantic_contract_digest": "2" * 64,
            "invariant_registry_digest": "3" * 64,
            "validator_version": "0.1.0",
            "reconciliation_version": "0.1.0",
            "canonicalization_profile": "RFC8785",
            "digest_algorithm": "sha256",
            "provenance_schema_version": "0.1.0",
            "trust_store_digest": "4" * 64,
            "ledger_network": "testnet",
            "ledger_chain_id": "84532",
            "ledger_contract": "0x" + "1" * 40,
            "ledger_contract_version": "0.1.0",
        }
    )
    with pytest.raises(ConditionManifestError, match="deferred"):
        validate_condition_manifest(manifest)


def test_b2_requires_named_ontology_and_mapping_rules():
    manifest = base_manifest("B2", confirmatory=False)
    manifest.update(
        {
            "ontology_id": "example-ontology",
            "ontology_version": "1.0.0",
            "mapping_rules_digest": "5" * 64,
            "adapter_id": "ontology-adapter",
            "adapter_version": "0.1.0",
        }
    )
    assert validate_condition_manifest(manifest) is ConditionId.B2
    del manifest["ontology_version"]
    with pytest.raises(ConditionManifestError, match="ontology_version"):
        validate_condition_manifest(manifest)


def test_h3_requires_independent_ground_truth_and_adjudication():
    evidence = {
        "detector_version": "0.1.0",
        "positive_case_set_digest": "6" * 64,
        "ground_truth_digest": "7" * 64,
        "annotator_set_digest": "8" * 64,
        "adjudication_record_digest": "9" * 64,
        "ground_truth_independent_of_detector": True,
    }
    validate_h3_evidence_manifest(evidence)
    invalid = copy.deepcopy(evidence)
    invalid["ground_truth_independent_of_detector"] = False
    with pytest.raises(ConditionManifestError, match="independent"):
        validate_h3_evidence_manifest(invalid)


def test_manifest_rejects_naive_timestamp_and_bad_digest():
    manifest = base_manifest("B0", confirmatory=False)
    manifest["started_at"] = "2026-12-27T02:00:00"
    with pytest.raises(ConditionManifestError, match="timezone"):
        validate_condition_manifest(manifest)
    manifest["started_at"] = "2026-12-27T02:00:00Z"
    manifest["environment_digest"] = "not-a-digest"
    with pytest.raises(ConditionManifestError, match="SHA-256"):
        validate_condition_manifest(manifest)

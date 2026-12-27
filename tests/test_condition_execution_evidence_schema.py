from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest

SCHEMA = json.loads(
    (Path(__file__).parents[1] / "schemas" / "condition-execution-evidence-v0.2.schema.json").read_text()
)
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA)


def digest(char: str) -> str:
    return char * 64


def artifact(role: str, char: str) -> dict[str, str]:
    return {
        "artifact_id": f"artifact-{role}",
        "role": role,
        "sha256": digest(char),
        "media_type": "application/json",
        "locator": f"synthetic://{role}",
    }


def base(condition: str = "B0", status: str = "COMPLETED") -> dict:
    record = {
        "schema_version": "0.2.0",
        "execution_id": "synthetic-run-001",
        "condition_id": condition,
        "case_id": "synthetic-case-001",
        "source_revision": "a" * 40,
        "dataset_manifest_digest": digest("b"),
        "environment_digest": digest("c"),
        "configuration_digest": digest("d"),
        "runner": {
            "runner_id": "synthetic-runner",
            "runner_version": "0.0.test",
            "adapter_id": "synthetic-adapter",
            "adapter_version": "0.0.test",
        },
        "started_at": "2026-12-27T00:00:00Z",
        "status": status,
        "confirmatory": False,
        "attempt_number": 1,
        "artifacts": [artifact("output", "e")] if status == "COMPLETED" else [],
    }
    if status == "COMPLETED":
        record["completed_at"] = "2026-12-27T00:00:01Z"
    elif status == "FAILED":
        record["completed_at"] = "2026-12-27T00:00:01Z"
        record["error"] = {"code": "SYNTHETIC_FAILURE", "category": "RUNTIME", "message": "fixture"}
    else:
        record["not_run_reason"] = "Synthetic fixture intentionally not executed"
    if condition in {"B1", "B3", "B4", "B5"}:
        record["comparison_pair_id"] = "synthetic-pair-001"
        record["model"] = {
            "model_id": "synthetic-model",
            "model_digest": digest("f"),
            "instruction_digest": digest("1"),
            "task_instruction_digest": digest("9"),
            "system_instruction_digest": digest("8"),
            "source_input_digest": digest("7"),
            "request_digest": digest("2"),
            "response_digest": digest("3"),
            "output_digest": digest("4"),
            "generation": {"seed": 7, "temperature": 0.0, "top_p": 0.9, "num_predict": 32},
        }
        if status == "COMPLETED":
            record["artifacts"] = [artifact("request", "2"), artifact("response", "3"), artifact("output", "4")]
        elif status == "FAILED":
            record["artifacts"] = [artifact("request", "2")]
    if condition == "B2":
        record["ontology"] = {
            "ontology_id": "synthetic-ontology",
            "ontology_version": "0.0.test",
            "ontology_source_ref": "synthetic://ontology",
            "mapping_rules_digest": digest("5"),
        }
    if condition in {"B3", "B4", "B5"}:
        record["lens"] = {
            "semantic_contract_digest": digest("6"),
            "invariant_registry_digest": digest("7"),
            "validator_version": "0.0.test",
            "reconciliation_version": "0.0.test",
        }
    if condition in {"B4", "B5"}:
        record["provenance"] = {
            "chain_digest": digest("8"),
            "chain_record_count": 1,
            "signature_status": "NOT_CHECKED",
            "signer_identity_status": "UNVERIFIED",
        }
    if condition == "B5":
        record["ledger"] = {
            "network": "synthetic-network",
            "chain_id": "0",
            "contract": "synthetic-contract",
            "contract_version": "0.0.test",
        }
    return record


def assert_valid(record: dict) -> None:
    errors = list(VALIDATOR.iter_errors(record))
    assert not errors, [error.message for error in errors]


def assert_invalid(record: dict) -> None:
    assert list(VALIDATOR.iter_errors(record))


@pytest.mark.parametrize("condition", ["B0", "B1", "B2", "B3", "B4", "B5"])
def test_synthetic_completed_envelopes_validate_for_each_condition(condition: str) -> None:
    assert_valid(base(condition))


@pytest.mark.parametrize("status", ["FAILED", "NOT_RUN"])
def test_status_specific_failure_and_not_run_records_validate(status: str) -> None:
    assert_valid(base("B1", status))


def test_completed_model_record_requires_request_response_and_output_artifacts() -> None:
    record = base("B1")
    record["artifacts"] = [artifact("request", "2"), artifact("output", "4")]
    assert_invalid(record)


def test_failed_record_requires_structured_error_and_preserves_partial_artifacts() -> None:
    record = base("B0", "FAILED")
    record.pop("error")
    assert_invalid(record)
    record = base("B0", "FAILED")
    record["artifacts"] = [artifact("partial", "9")]
    assert_valid(record)


def test_not_run_record_cannot_claim_output_artifacts_or_completion() -> None:
    record = base("B0", "NOT_RUN")
    record["artifacts"] = [artifact("output", "e")]
    assert_invalid(record)
    record = base("B0", "NOT_RUN")
    record["completed_at"] = "2026-12-27T00:00:01Z"
    assert_invalid(record)


def test_retry_attempt_requires_parent_and_reason() -> None:
    record = base("B0")
    record["attempt_number"] = 2
    assert_invalid(record)
    record["retry_of_execution_id"] = "synthetic-run-000"
    record["retry_reason"] = "Synthetic retry fixture"
    assert_valid(record)


def test_first_attempt_cannot_claim_retry_parent() -> None:
    record = base("B0")
    record["retry_of_execution_id"] = "prior-run"
    record["retry_reason"] = "incorrect lineage"
    assert_invalid(record)


def test_b4_chain_integrity_is_not_equated_with_signer_authentication() -> None:
    record = base("B4")
    record["provenance"]["signature_status"] = "NOT_CHECKED"
    record["provenance"]["signer_identity_status"] = "UNVERIFIED"
    assert_valid(record)


def test_b5_cannot_be_confirmatory() -> None:
    record = base("B5")
    record["confirmatory"] = True
    assert_invalid(record)


def test_condition_specific_bindings_are_required() -> None:
    record = base("B2")
    record.pop("ontology")
    assert_invalid(record)
    record = base("B3")
    record.pop("lens")
    assert_invalid(record)
    record = base("B4")
    record.pop("provenance")
    assert_invalid(record)

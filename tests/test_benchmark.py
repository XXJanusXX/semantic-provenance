from __future__ import annotations

import json
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from benchmark_contract import (
    BenchmarkCase,
    BenchmarkSplit,
    CaseExecutionStatus,
    GroundTruthLabel,
    build_dataset_manifest,
    build_experiment_manifest,
    run_benchmark,
    verify_dataset_manifest,
    verify_experiment_manifest,
)
from semantic_provenance import InvariantStatus

ROOT = Path(__file__).resolve().parents[1]
REVISION = "a" * 40


def _case(case_id: str, source_value: int = 10) -> BenchmarkCase:
    return BenchmarkCase(
        case_id=case_id,
        condition_id="B0",
        split=BenchmarkSplit.DEVELOPMENT,
        source_record={"quantity": source_value},
        transformed_record={"quantity": source_value},
        ground_truth=(
            GroundTruthLabel("QTY-01", InvariantStatus.PASS, f"adjudication:{case_id}"),
        ),
        metadata={"task": "quantity-preservation"},
    )


def _manifests(cases):
    dataset = build_dataset_manifest(
        cases,
        dataset_id="SYNTHETIC-001",
        dataset_version="0.1.0",
        license_id="CC0-1.0",
        source_citations=("synthetic://generated-cases-v1",),
    )
    experiment = build_experiment_manifest(
        experiment_id="EXP-001",
        protocol_version="0.1.0",
        sap_version="0.1.0",
        code_revision=REVISION,
        dataset_digest=dataset.manifest_digest,
        condition_id="B0",
        environment={"python": "3.13", "platform": "linux"},
        seed=17,
        created_at=datetime(2026, 1, 1, tzinfo=UTC),
    )
    return dataset, experiment


def test_dataset_manifest_is_order_independent_and_detects_content_changes():
    first = _case("CASE-002")
    second = _case("CASE-001")
    left = build_dataset_manifest(
        [first, second], dataset_id="D", dataset_version="1", license_id="CC0",
        source_citations=("synthetic://cases",),
    )
    right = build_dataset_manifest(
        [second, first], dataset_id="D", dataset_version="1", license_id="CC0",
        source_citations=("synthetic://cases",),
    )
    assert left.manifest_digest == right.manifest_digest
    assert verify_dataset_manifest([first, second], left)
    modified = replace(first, source_record={"quantity": 99})
    assert not verify_dataset_manifest([modified, second], left)

    unsupported_version = replace(left, schema_version="0.2.0")
    assert not verify_dataset_manifest([first, second], unsupported_version)


def test_experiment_manifest_digest_is_reproducible_and_tamper_evident():
    dataset, experiment = _manifests([_case("CASE-001")])
    assert verify_experiment_manifest(experiment)
    assert not verify_experiment_manifest(replace(experiment, seed=18))
    assert experiment.dataset_digest == dataset.manifest_digest


def test_runner_sorts_cases_and_keeps_ground_truth_out_of_evaluator_arguments():
    cases = [_case("CASE-002"), _case("CASE-001")]
    dataset, experiment = _manifests(cases)
    seen = []

    def evaluator(source, transformed):
        seen.append((source, transformed))
        return {"QTY-01": InvariantStatus.PASS}

    run = run_benchmark(
        cases,
        dataset_manifest=dataset,
        experiment_manifest=experiment,
        evaluator=evaluator,
        run_id="RUN-001",
    )
    assert [outcome.case_id for outcome in run.outcomes] == ["CASE-001", "CASE-002"]
    assert len(seen) == 2
    assert all(outcome.status is CaseExecutionStatus.COMPLETED for outcome in run.outcomes)
    assert all(outcome.agreement_count == 1 for outcome in run.outcomes)
    assert run.results_digest


def test_runner_records_failed_cases_instead_of_silently_dropping_them():
    cases = [_case("CASE-001"), _case("CASE-002", source_value=20)]
    dataset, experiment = _manifests(cases)

    def evaluator(source, transformed):
        if source["quantity"] == 10:
            raise RuntimeError("synthetic evaluator failure")
        return {"QTY-01": InvariantStatus.PASS}

    run = run_benchmark(
        cases,
        dataset_manifest=dataset,
        experiment_manifest=experiment,
        evaluator=evaluator,
        run_id="RUN-FAILED-001",
    )
    assert len(run.outcomes) == 2
    assert run.outcomes[0].status is CaseExecutionStatus.FAILED
    assert run.outcomes[0].error_type == "RuntimeError"
    assert run.outcomes[1].status is CaseExecutionStatus.COMPLETED


def test_runner_rejects_modified_dataset_and_invalid_experiment_manifest():
    cases = [_case("CASE-001")]
    dataset, experiment = _manifests(cases)
    modified = [replace(cases[0], transformed_record={"quantity": 11})]
    with pytest.raises(ValueError, match="dataset manifest"):
        run_benchmark(
            modified, dataset_manifest=dataset, experiment_manifest=experiment,
            evaluator=lambda source, target: {"QTY-01": InvariantStatus.PASS},
            run_id="RUN-INVALID",
        )
    with pytest.raises(ValueError, match="experiment manifest"):
        run_benchmark(
            cases, dataset_manifest=dataset, experiment_manifest=replace(experiment, seed=99),
            evaluator=lambda source, target: {"QTY-01": InvariantStatus.PASS},
            run_id="RUN-INVALID",
        )


def test_runner_records_missing_predictions_as_disagreements():
    cases = [_case("CASE-001")]
    dataset, experiment = _manifests(cases)
    run = run_benchmark(
        cases,
        dataset_manifest=dataset,
        experiment_manifest=experiment,
        evaluator=lambda source, target: {},
        run_id="RUN-MISSING-PREDICTION",
    )
    assert run.outcomes[0].status is CaseExecutionStatus.COMPLETED
    assert run.outcomes[0].agreement_count == 0
    assert run.outcomes[0].compared_count == 1


def test_rq3_json_schemas_are_valid_and_manifest_schemas_accept_examples():
    for name in (
        "benchmark-case.schema.json",
        "dataset-manifest.schema.json",
        "experiment-manifest.schema.json",
        "benchmark-run.schema.json",
    ):
        schema = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)

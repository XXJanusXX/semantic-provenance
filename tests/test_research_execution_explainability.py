from datetime import UTC, datetime

import pytest

from research_execution_explainability import (
    ExecutionStatus,
    ExecutionStep,
    build_research_execution_trace,
    verify_research_execution_trace,
)
from semantic_provenance import sha256_digest


def step(step_id="validate"):
    return ExecutionStep(
        step_id=step_id,
        component="validator",
        component_version="1.2.0",
        contract_id="LENS-CONTRACT-01",
        contract_version="0.1",
        status=ExecutionStatus.PASSED,
        input_digest=sha256_digest({"input": 1}),
        output_digest=sha256_digest({"output": 1}),
    )


def trace():
    return build_research_execution_trace(
        execution_id="synthetic-run-01",
        runner_id="test-runner",
        runner_version="0.1.0",
        steps=[step()],
        input_manifest={"fixture": "synthetic"},
        output_manifest={"result": "pass"},
        agent="pytest",
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )


def test_trace_binds_to_existing_provenance_record():
    result = trace()
    assert verify_research_execution_trace(result).valid
    assert result.provenance_record.activity == "research_execution_trace"
    assert result.provenance_record.record_digest


def test_step_order_is_preserved():
    first, second = step("first"), step("second")
    result = build_research_execution_trace(
        execution_id="ordered-run",
        runner_id="runner",
        runner_version="1",
        steps=[first, second],
        input_manifest={},
        output_manifest={},
        agent="pytest",
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
    assert [item.step_id for item in result.steps] == ["first", "second"]
    assert verify_research_execution_trace(result).valid


def test_duplicate_step_ids_rejected():
    with pytest.raises(ValueError, match="unique"):
        build_research_execution_trace(
            execution_id="duplicate-run",
            runner_id="runner",
            runner_version="1",
            steps=[step(), step()],
            input_manifest={},
            output_manifest={},
            agent="pytest",
        )


def test_invalid_digest_rejected():
    with pytest.raises(ValueError, match="SHA-256"):
        ExecutionStep(
            "bad", "component", "1", "contract", "1",
            ExecutionStatus.PASSED, "bad", sha256_digest({}),
        )


def test_trace_tampering_detected():
    result = trace()
    altered = result.steps[0]
    object.__setattr__(altered, "status", ExecutionStatus.FAILED)
    report = verify_research_execution_trace(result)
    assert not report.valid
    assert "PROVENANCE_OUTPUT_DIGEST_MISMATCH" in report.errors


def test_status_does_not_claim_scientific_validity():
    result = trace()
    assert result.steps[0].status is ExecutionStatus.PASSED
    assert "not scientific validation" in result.provenance_record.metadata["limitations"]

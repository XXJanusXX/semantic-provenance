from __future__ import annotations

from dataclasses import replace

import pytest

from ollama_adapter import OllamaChatAdapter, OllamaTransformResult
from ollama_execution_evidence import (
    OllamaExecutionEvidenceError,
    build_b1_execution_evidence,
)
from ollama_model_identity import OllamaModelIdentity


class FakeTransport:
    def post_json(self, url, payload, timeout):
        return {
            "model": "qwen2.5:7b",
            "message": {"role": "assistant", "content": "translated"},
            "done": True,
            "done_reason": "stop",
        }


def setup_result():
    identity = OllamaModelIdentity(
        requested_model="qwen2.5:7b",
        resolved_model="qwen2.5:7b",
        model_digest="a" * 64,
        model_size_bytes=100,
        resolved_at="2026-12-27T00:00:00+00:00",
        endpoint="http://localhost:11434/api/tags",
    )
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=17,
        temperature=0.0,
        top_p=0.9,
        num_predict=128,
        model_identity=identity,
        transport=FakeTransport(),
    )
    return identity, adapter.transform("source text", task_instruction="translate")


def test_b1_evidence_binds_model_request_response_and_output_digests():
    identity, transform = setup_result()
    evidence = build_b1_execution_evidence(
        execution_id="b1-synthetic-run-001",
        identity=identity,
        transform=transform,
    )

    model = evidence["model"]
    artifacts = {item["role"]: item for item in evidence["artifacts"]}
    assert model["model_digest"] == identity.model_digest
    assert model["task_instruction_digest"] == transform.task_instruction_digest
    assert model["system_instruction_digest"] == transform.system_instruction_digest
    assert model["source_input_digest"] == transform.source_input_digest
    assert model["request_digest"] == artifacts["request"]["sha256"] == transform.request_digest
    assert model["response_digest"] == artifacts["response"]["sha256"] == transform.response_digest
    assert model["output_digest"] == artifacts["output"]["sha256"] == transform.output_digest
    assert model["generation"] == {
        "seed": 17,
        "temperature": 0.0,
        "top_p": 0.9,
        "num_predict": 128,
    }
    assert all(item["locator"] == f"urn:sha256:{item['sha256']}" for item in artifacts.values())


@pytest.mark.parametrize("execution_id", ["", " "])
def test_b1_evidence_rejects_empty_execution_id(execution_id):
    identity, transform = setup_result()
    with pytest.raises(OllamaExecutionEvidenceError, match="execution_id"):
        build_b1_execution_evidence(
            execution_id=execution_id,
            identity=identity,
            transform=transform,
        )


def test_b1_evidence_rejects_model_identity_mismatch():
    identity, transform = setup_result()
    other = OllamaModelIdentity(
        requested_model="qwen2.5:7b",
        resolved_model="qwen2.5:7b",
        model_digest="b" * 64,
        model_size_bytes=100,
        resolved_at="2026-12-27T00:00:00+00:00",
        endpoint="http://localhost:11434/api/tags",
    )
    with pytest.raises(OllamaExecutionEvidenceError, match="digest"):
        build_b1_execution_evidence(
            execution_id="b1-synthetic-run-002",
            identity=other,
            transform=transform,
        )


def test_b1_evidence_rejects_result_without_model_identity():
    identity, transform = setup_result()
    unbound = replace(transform, model_identity_evidence=None)
    with pytest.raises(OllamaExecutionEvidenceError, match="identity evidence"):
        build_b1_execution_evidence(
            execution_id="b1-synthetic-run-003",
            identity=identity,
            transform=unbound,
        )

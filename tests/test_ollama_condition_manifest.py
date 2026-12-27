from __future__ import annotations

import pytest

from ollama_adapter import OllamaChatAdapter
from ollama_condition_manifest import build_model_condition_fields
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
    result = adapter.transform("source text", task_instruction="translate")
    return identity, result


@pytest.mark.parametrize("condition_id", ["B1", "B3"])
def test_builds_model_fields_bound_to_exact_identity_and_transform(condition_id):
    identity, result = setup_result()
    fields = build_model_condition_fields(
        condition_id=condition_id,
        comparison_pair_id="pair-001",
        identity=identity,
        transform=result,
    )
    assert fields["model_id"] == "qwen2.5:7b"
    assert fields["model_digest"] == "a" * 64
    assert fields["task_instruction_digest"] == result.task_instruction_digest
    assert fields["source_input_digest"] == result.source_input_digest
    assert fields["comparison_pair_id"] == "pair-001"
    assert fields["seed"] == 17
    assert fields["model_identity_evidence"]["model_size_bytes"] == 100


def test_rejects_non_model_condition():
    identity, result = setup_result()
    with pytest.raises(ValueError, match="only for B1 and B3"):
        build_model_condition_fields(
            condition_id="B4",
            comparison_pair_id="pair-001",
            identity=identity,
            transform=result,
        )


def test_rejects_missing_comparison_pair():
    identity, result = setup_result()
    with pytest.raises(ValueError, match="comparison_pair_id"):
        build_model_condition_fields(
            condition_id="B1",
            comparison_pair_id=" ",
            identity=identity,
            transform=result,
        )


def test_rejects_identity_not_bound_to_transform():
    identity, result = setup_result()
    other = OllamaModelIdentity(
        requested_model="qwen2.5:7b",
        resolved_model="qwen2.5:7b",
        model_digest="b" * 64,
        model_size_bytes=100,
        resolved_at="2026-12-27T00:00:00+00:00",
        endpoint="http://localhost:11434/api/tags",
    )
    with pytest.raises(ValueError, match="does not match|digest mismatch|not bound"):
        build_model_condition_fields(
            condition_id="B1",
            comparison_pair_id="pair-001",
            identity=other,
            transform=result,
        )

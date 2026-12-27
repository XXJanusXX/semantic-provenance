from __future__ import annotations

import pytest

from ollama_adapter import OllamaAdapterError, OllamaChatAdapter
from ollama_model_identity import OllamaModelIdentity
from semantic_provenance import sha256_digest


class FakeTransport:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def post_json(self, url, payload, timeout):
        self.calls.append((url, payload, timeout))
        return self.response


def valid_response(content="transformed output"):
    return {
        "model": "qwen2.5:7b",
        "created_at": "2026-12-27T00:00:00Z",
        "message": {"role": "assistant", "content": content},
        "done": True,
        "done_reason": "stop",
        "total_duration": 100,
        "load_duration": 20,
        "prompt_eval_count": 10,
        "eval_count": 5,
    }


def test_ollama_adapter_records_model_options_and_digests():
    transport = FakeTransport(valid_response())
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        base_url="http://localhost:11434",
        seed=17,
        temperature=0,
        top_p=0.9,
        num_predict=128,
        transport=transport,
    )
    result = adapter.transform(
        "The meeting is on Friday.",
        task_instruction="Translate into Tamil without changing dates.",
        format="json",
    )
    url, payload, timeout = transport.calls[0]
    assert url == "http://localhost:11434/api/chat"
    assert payload["stream"] is False
    assert payload["options"] == {
        "seed": 17,
        "temperature": 0.0,
        "top_p": 0.9,
        "num_predict": 128,
    }
    assert payload["format"] == "json"
    assert timeout == 120.0
    assert result.model_requested == "qwen2.5:7b"
    assert result.model_returned == "qwen2.5:7b"
    assert result.model_digest is None
    assert result.seed == 17
    assert result.temperature == 0.0
    assert result.top_p == 0.9
    assert result.num_predict == 128
    assert result.content == "transformed output"
    assert result.done is True
    assert result.prompt_digest == sha256_digest({
        "system": "Transform the supplied information while following the task exactly.",
        "task": "Translate into Tamil without changing dates.",
        "source": "The meeting is on Friday.",
    })
    assert result.task_instruction_digest == sha256_digest({
        "task": "Translate into Tamil without changing dates."
    })
    assert result.source_input_digest == sha256_digest({"source": "The meeting is on Friday."})
    assert len(result.system_instruction_digest) == 64
    assert len(result.request_digest) == 64
    assert len(result.response_digest) == 64
    assert len(result.output_digest) == 64



def test_ollama_adapter_rejects_model_identifier_mismatch():
    response = valid_response()
    response["model"] = "different-model:latest"
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=1,
        transport=FakeTransport(response),
    )
    with pytest.raises(OllamaAdapterError, match="different model identifier"):
        adapter.transform("source", task_instruction="translate")


def test_ollama_adapter_rejects_incomplete_non_streaming_response():
    response = valid_response()
    response["done"] = False
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=1,
        transport=FakeTransport(response),
    )
    with pytest.raises(OllamaAdapterError, match="incomplete"):
        adapter.transform("source", task_instruction="translate")


def test_ollama_adapter_raises_on_server_error():
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=1,
        transport=FakeTransport({"error": "model not found"}),
    )
    with pytest.raises(OllamaAdapterError, match="model not found"):
        adapter.transform("source", task_instruction="translate")


def test_ollama_adapter_fails_closed_on_missing_content():
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=1,
        transport=FakeTransport({"model": "qwen2.5:7b", "done": True, "message": {}}),
    )
    with pytest.raises(OllamaAdapterError, match="message.content"):
        adapter.transform("source", task_instruction="translate")


def test_ollama_adapter_rejects_incomplete_response_metrics():
    response = valid_response()
    response["eval_count"] = -1
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=1,
        transport=FakeTransport(response),
    )
    with pytest.raises(OllamaAdapterError, match="eval_count"):
        adapter.transform("source", task_instruction="translate")


@pytest.mark.parametrize(
    "kwargs",
    [
        {"model": "", "seed": 1},
        {"model": "qwen2.5:7b", "seed": True},
        {"model": "qwen2.5:7b", "seed": 1, "temperature": float("nan")},
        {"model": "qwen2.5:7b", "seed": 1, "top_p": 0},
        {"model": "qwen2.5:7b", "seed": 1, "num_predict": 0},
        {"model": "qwen2.5:7b", "seed": 1, "timeout": 0},
    ],
)
def test_ollama_adapter_rejects_invalid_configuration(kwargs):
    with pytest.raises(ValueError):
        OllamaChatAdapter(**kwargs)


def test_ollama_adapter_requires_non_empty_task_and_source():
    adapter = OllamaChatAdapter(
        model="qwen2.5:7b",
        seed=1,
        transport=FakeTransport(valid_response()),
    )
    with pytest.raises(ValueError, match="source_text"):
        adapter.transform(" ", task_instruction="translate")
    with pytest.raises(ValueError, match="task_instruction"):
        adapter.transform("source", task_instruction=" ")


def test_ollama_adapter_binds_resolved_model_identity_into_transform_evidence():
    identity = OllamaModelIdentity(
        requested_model="qwen2.5:7b",
        resolved_model="qwen2.5:7b",
        model_digest="a" * 64,
        model_size_bytes=4_200_000_000,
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
        transport=FakeTransport(valid_response()),
    )
    result = adapter.transform("source", task_instruction="translate")
    evidence = result.to_evidence_dict()
    assert evidence["model_digest"] == "a" * 64
    assert evidence["model_identity_evidence"]["model_size_bytes"] == 4_200_000_000
    assert evidence["seed"] == 17


def test_ollama_adapter_rejects_identity_for_different_model():
    identity = OllamaModelIdentity(
        requested_model="other:latest",
        resolved_model="other:latest",
        model_digest="a" * 64,
        model_size_bytes=100,
        resolved_at="2026-12-27T00:00:00+00:00",
        endpoint="http://localhost:11434/api/tags",
    )
    with pytest.raises(ValueError, match="does not match"):
        OllamaChatAdapter(model="qwen2.5:7b", seed=1, model_identity=identity)

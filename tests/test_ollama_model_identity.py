from __future__ import annotations

import pytest

from ollama_model_identity import OllamaIdentityError, resolve_ollama_model_identity

DIGEST = "sha256:" + "a" * 64


class FakeTagsTransport:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def get_json(self, url, timeout):
        self.calls.append((url, timeout))
        return self.response


def test_resolves_exact_model_name_and_digest_without_mutation():
    transport = FakeTagsTransport({
        "models": [{"name": "qwen2.5:7b", "digest": DIGEST, "size": 4_200_000_000}]
    })
    result = resolve_ollama_model_identity(
        "qwen2.5:7b", transport=transport
    )
    assert result.requested_model == "qwen2.5:7b"
    assert result.resolved_model == "qwen2.5:7b"
    assert result.model_digest == "a" * 64
    assert result.model_size_bytes == 4_200_000_000
    assert result.evidence_scope == "ollama-local-tags-report-not-independent-attestation"
    assert transport.calls == [("http://localhost:11434/api/tags", 10.0)]


@pytest.mark.parametrize(
    "models",
    [
        [],
        [{"name": "qwen2.5:7b", "digest": DIGEST, "size": 10},
         {"name": "qwen2.5:7b", "digest": DIGEST, "size": 10}],
        [{"name": "qwen2.5:7b", "digest": "not-a-digest", "size": 10}],
        [{"name": "qwen2.5:7b", "digest": DIGEST, "size": 0}],
    ],
)
def test_fails_closed_for_missing_ambiguous_or_invalid_identity(models):
    with pytest.raises(OllamaIdentityError):
        resolve_ollama_model_identity(
            "qwen2.5:7b", transport=FakeTagsTransport({"models": models})
        )


def test_rejects_alias_or_non_exact_model_name():
    transport = FakeTagsTransport({
        "models": [{"name": "qwen2.5:7b-instruct", "digest": DIGEST, "size": 10}]
    })
    with pytest.raises(OllamaIdentityError, match="exactly one"):
        resolve_ollama_model_identity("qwen2.5:7b", transport=transport)


def test_rejects_malformed_tags_response():
    with pytest.raises(OllamaIdentityError, match="models list"):
        resolve_ollama_model_identity(
            "qwen2.5:7b", transport=FakeTagsTransport({"models": None})
        )

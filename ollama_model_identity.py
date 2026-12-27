"""Resolve an installed Ollama model to its locally reported immutable digest.

This is an engineering identity probe, not independent attestation of model
weights or runtime integrity. The caller must retain the returned evidence
alongside the execution manifest and independently preserve the Ollama runtime
and host/container identity.
"""
from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from typing import Any, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

_DIGEST = re.compile(r"^sha256:[0-9a-f]{64}$")


class OllamaIdentityError(RuntimeError):
    """Raised when the local Ollama model identity cannot be resolved safely."""


class TagsTransport(Protocol):
    def get_json(self, url: str, timeout: float) -> Mapping[str, Any]:
        """Return one decoded JSON object from an HTTP GET."""


class UrllibTagsTransport:
    """Standard-library GET transport with no retries or model mutation."""

    def get_json(self, url: str, timeout: float) -> Mapping[str, Any]:
        request = Request(url, headers={"Accept": "application/json"}, method="GET")
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise OllamaIdentityError(
                f"Ollama model identity request failed: {type(exc).__name__}"
            ) from exc
        if not isinstance(payload, Mapping):
            raise OllamaIdentityError("Ollama tags response must be a JSON object")
        return payload


@dataclass(frozen=True, slots=True)
class OllamaModelIdentity:
    requested_model: str
    resolved_model: str
    model_digest: str
    model_size_bytes: int
    resolved_at: str
    endpoint: str
    evidence_scope: str = "ollama-local-tags-report-not-independent-attestation"

    def to_evidence_dict(self) -> dict[str, Any]:
        return asdict(self)


def resolve_ollama_model_identity(
    model: str,
    *,
    base_url: str = "http://localhost:11434",
    timeout: float = 10.0,
    transport: TagsTransport | None = None,
) -> OllamaModelIdentity:
    """Resolve an exact installed model tag to its Ollama-reported SHA-256 digest.

    The requested tag must match exactly one /api/tags entry. No pull, fallback,
    alias resolution, or network retry is attempted.
    """
    if not isinstance(model, str) or not model.strip():
        raise ValueError("model must be a non-empty string")
    if not isinstance(base_url, str) or not base_url.startswith(("http://", "https://")):
        raise ValueError("base_url must be an absolute HTTP(S) URL")
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or timeout <= 0:
        raise ValueError("timeout must be positive")
    endpoint = urljoin(base_url.rstrip("/") + "/", "api/tags")
    response = (transport or UrllibTagsTransport()).get_json(endpoint, float(timeout))
    models = response.get("models")
    if not isinstance(models, list):
        raise OllamaIdentityError("Ollama tags response is missing a models list")
    matches = [
        item for item in models
        if isinstance(item, Mapping) and item.get("name") == model.strip()
    ]
    if len(matches) != 1:
        raise OllamaIdentityError(
            f"expected exactly one installed model named {model.strip()!r}; found {len(matches)}"
        )
    item = matches[0]
    digest = item.get("digest")
    if not isinstance(digest, str) or not _DIGEST.fullmatch(digest):
        raise OllamaIdentityError("installed model has no valid sha256 digest")
    size = item.get("size")
    if isinstance(size, bool) or not isinstance(size, int) or size <= 0:
        raise OllamaIdentityError("installed model has no valid positive size")
    return OllamaModelIdentity(
        requested_model=model.strip(),
        resolved_model=model.strip(),
        model_digest=digest.removeprefix("sha256:"),
        model_size_bytes=size,
        resolved_at=datetime.now(UTC).isoformat(),
        endpoint=endpoint,
    )


__all__ = [
    "OllamaIdentityError",
    "OllamaModelIdentity",
    "TagsTransport",
    "UrllibTagsTransport",
    "resolve_ollama_model_identity",
]

"""Non-streaming Ollama chat adapter for controlled B1/B3 transformations.

No network call occurs at import time. The caller must explicitly instantiate the
adapter and invoke transform(). Retries and model fallbacks are intentionally absent
so that execution failures remain visible in the experiment evidence.
"""
from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from ollama_model_identity import OllamaModelIdentity
from semantic_provenance import sha256_digest


class OllamaAdapterError(RuntimeError):
    """Raised when an Ollama request fails or returns an invalid response."""


class JSONTransport(Protocol):
    def post_json(self, url: str, payload: Mapping[str, Any], timeout: float) -> Mapping[str, Any]:
        """Send one JSON POST and return the decoded JSON object."""


class UrllibJSONTransport:
    """Small standard-library transport; no retries or streaming."""

    def post_json(self, url: str, payload: Mapping[str, Any], timeout: float) -> Mapping[str, Any]:
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        request = Request(
            url,
            data=body,
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=timeout) as response:
                decoded = json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise OllamaAdapterError(f"Ollama HTTP request failed: {type(exc).__name__}") from exc
        if not isinstance(decoded, Mapping):
            raise OllamaAdapterError("Ollama response must be a JSON object")
        return decoded


@dataclass(frozen=True, slots=True)
class OllamaTransformResult:
    model_requested: str
    model_returned: str
    model_digest: str | None
    model_identity_evidence: Mapping[str, Any] | None
    seed: int
    temperature: float
    top_p: float
    num_predict: int
    endpoint: str
    created_at: str | None
    content: str
    done: bool
    done_reason: str | None
    prompt_eval_count: int | None
    eval_count: int | None
    total_duration_ns: int | None
    load_duration_ns: int | None
    prompt_digest: str
    system_instruction_digest: str
    task_instruction_digest: str
    source_input_digest: str
    request_digest: str
    response_digest: str
    output_digest: str

    def to_evidence_dict(self) -> dict[str, Any]:
        return asdict(self)


class OllamaChatAdapter:
    """One controlled /api/chat call with explicit model and generation options."""

    def __init__(
        self,
        *,
        model: str,
        base_url: str = "http://localhost:11434",
        seed: int,
        temperature: float = 0.0,
        top_p: float = 1.0,
        num_predict: int = 512,
        timeout: float = 120.0,
        keep_alive: str | int = "5m",
        transport: JSONTransport | None = None,
        model_identity: OllamaModelIdentity | None = None,
    ) -> None:
        if not isinstance(model, str) or not model.strip():
            raise ValueError("model must be a non-empty string")
        if not isinstance(base_url, str) or not base_url.startswith(("http://", "https://")):
            raise ValueError("base_url must be an absolute HTTP(S) URL")
        if isinstance(seed, bool) or not isinstance(seed, int):
            raise ValueError("seed must be an integer")
        if isinstance(temperature, bool) or not isinstance(temperature, (int, float)) or not math.isfinite(temperature) or temperature < 0:
            raise ValueError("temperature must be finite and non-negative")
        if isinstance(top_p, bool) or not isinstance(top_p, (int, float)) or not math.isfinite(top_p) or not 0 < top_p <= 1:
            raise ValueError("top_p must be finite and in (0, 1]")
        if isinstance(num_predict, bool) or not isinstance(num_predict, int) or num_predict < 1:
            raise ValueError("num_predict must be a positive integer")
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("timeout must be finite and positive")
        if not isinstance(keep_alive, (str, int)) or isinstance(keep_alive, bool):
            raise ValueError("keep_alive must be a string or integer")

        self.model = model.strip()
        if model_identity is not None:
            if not isinstance(model_identity, OllamaModelIdentity):
                raise TypeError("model_identity must be an OllamaModelIdentity")
            if model_identity.resolved_model != self.model:
                raise ValueError("model identity does not match the requested model")
            if not re.fullmatch(r"[0-9a-f]{64}", model_identity.model_digest):
                raise ValueError("model identity must contain a lowercase SHA-256 digest")
        self.model_identity = model_identity
        self.base_url = base_url.rstrip("/") + "/"
        self.seed = seed
        self.temperature = float(temperature)
        self.top_p = float(top_p)
        self.num_predict = num_predict
        self.timeout = float(timeout)
        self.keep_alive = keep_alive
        self.transport = transport or UrllibJSONTransport()

    @property
    def endpoint(self) -> str:
        return urljoin(self.base_url, "api/chat")

    def transform(
        self,
        source_text: str,
        *,
        task_instruction: str,
        system_instruction: str = "Transform the supplied information while following the task exactly.",
        format: str | Mapping[str, Any] | None = None,
    ) -> OllamaTransformResult:
        if not isinstance(source_text, str) or not source_text.strip():
            raise ValueError("source_text must be a non-empty string")
        if not isinstance(task_instruction, str) or not task_instruction.strip():
            raise ValueError("task_instruction must be a non-empty string")
        if not isinstance(system_instruction, str) or not system_instruction.strip():
            raise ValueError("system_instruction must be a non-empty string")
        if format is not None and not (
            (isinstance(format, str) and format in {"json"})
            or isinstance(format, Mapping)
        ):
            raise ValueError("format must be null, 'json', or a JSON schema mapping")

        messages = [
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": f"{task_instruction.strip()}\n\nSOURCE:\n{source_text}"},
        ]
        options = {
            "seed": self.seed,
            "temperature": self.temperature,
            "top_p": self.top_p,
            "num_predict": self.num_predict,
        }
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": options,
            "keep_alive": self.keep_alive,
        }
        if format is not None:
            payload["format"] = dict(format) if isinstance(format, Mapping) else format

        response = self.transport.post_json(self.endpoint, payload, self.timeout)
        if not isinstance(response, Mapping):
            raise OllamaAdapterError("Ollama response must be a JSON object")
        if response.get("error"):
            raise OllamaAdapterError(f"Ollama returned an error: {response['error']}")
        message = response.get("message")
        if not isinstance(message, Mapping) or not isinstance(message.get("content"), str):
            raise OllamaAdapterError("Ollama response is missing message.content")
        model_returned = response.get("model")
        if not isinstance(model_returned, str) or not model_returned.strip():
            raise OllamaAdapterError("Ollama response is missing the returned model identifier")
        if model_returned != self.model:
            raise OllamaAdapterError(
                "Ollama returned a different model identifier than the requested model"
            )
        done = response.get("done")
        if not isinstance(done, bool):
            raise OllamaAdapterError("Ollama response is missing a boolean done field")
        if not done:
            raise OllamaAdapterError(
                "Ollama response is incomplete; non-streaming transformations require done=true"
            )

        def optional_nonnegative_int(field: str) -> int | None:
            value = response.get(field)
            if value is None:
                return None
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise OllamaAdapterError(f"Ollama response field {field} must be a non-negative integer")
            return value

        content = message["content"]
        return OllamaTransformResult(
            model_requested=self.model,
            model_returned=model_returned,
            model_digest=self.model_identity.model_digest if self.model_identity else None,
            model_identity_evidence=self.model_identity.to_evidence_dict() if self.model_identity else None,
            seed=self.seed,
            temperature=self.temperature,
            top_p=self.top_p,
            num_predict=self.num_predict,
            endpoint=self.endpoint,
            created_at=response.get("created_at") if isinstance(response.get("created_at"), str) else None,
            content=content,
            done=done,
            done_reason=response.get("done_reason") if isinstance(response.get("done_reason"), str) else None,
            prompt_eval_count=optional_nonnegative_int("prompt_eval_count"),
            eval_count=optional_nonnegative_int("eval_count"),
            total_duration_ns=optional_nonnegative_int("total_duration"),
            load_duration_ns=optional_nonnegative_int("load_duration"),
            prompt_digest=sha256_digest({"system": system_instruction, "task": task_instruction, "source": source_text}),
            system_instruction_digest=sha256_digest({"system": system_instruction}),
            task_instruction_digest=sha256_digest({"task": task_instruction.strip()}),
            source_input_digest=sha256_digest({"source": source_text}),
            request_digest=sha256_digest(payload),
            response_digest=sha256_digest(dict(response)),
            output_digest=sha256_digest({"content": content}),
        )


__all__ = ["JSONTransport", "OllamaAdapterError", "OllamaChatAdapter", "OllamaTransformResult", "UrllibJSONTransport"]

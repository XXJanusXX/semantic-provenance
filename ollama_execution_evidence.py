"""Bind one completed B1 Ollama call to v0.2 model and artifact evidence.

The content-addressed locators identify digests; they do not assert that artifact
bytes have been durably stored or independently inspected.
"""
from __future__ import annotations

from typing import Any

from ollama_adapter import OllamaTransformResult
from ollama_model_identity import OllamaModelIdentity


class OllamaExecutionEvidenceError(ValueError):
    """Raised when an Ollama result cannot form a complete B1 evidence binding."""


def build_b1_execution_evidence(
    *,
    execution_id: str,
    identity: OllamaModelIdentity,
    transform: OllamaTransformResult,
) -> dict[str, Any]:
    """Return the v0.2 B1 model object and matching request/response/output refs."""
    if not isinstance(execution_id, str) or not execution_id.strip():
        raise OllamaExecutionEvidenceError("execution_id must be a non-empty string")
    if not isinstance(identity, OllamaModelIdentity):
        raise TypeError("identity must be an OllamaModelIdentity")
    if not isinstance(transform, OllamaTransformResult):
        raise TypeError("transform must be an OllamaTransformResult")
    if not transform.done:
        raise OllamaExecutionEvidenceError("B1 completed evidence requires done=true")
    if transform.model_identity_evidence is None:
        raise OllamaExecutionEvidenceError("model identity evidence is missing")
    if transform.model_digest != identity.model_digest:
        raise OllamaExecutionEvidenceError("transform model digest does not match identity")
    if transform.model_requested != identity.resolved_model:
        raise OllamaExecutionEvidenceError("requested model does not match resolved identity")
    if transform.model_returned != identity.resolved_model:
        raise OllamaExecutionEvidenceError("returned model does not match resolved identity")
    if transform.model_identity_evidence.get("model_digest") != identity.model_digest:
        raise OllamaExecutionEvidenceError("embedded model identity digest mismatch")

    digest_fields = {
        "task_instruction_digest": transform.task_instruction_digest,
        "system_instruction_digest": transform.system_instruction_digest,
        "source_input_digest": transform.source_input_digest,
        "request_digest": transform.request_digest,
        "response_digest": transform.response_digest,
        "output_digest": transform.output_digest,
    }
    for field, digest in digest_fields.items():
        if (
            not isinstance(digest, str)
            or len(digest) != 64
            or any(char not in "0123456789abcdef" for char in digest)
        ):
            raise OllamaExecutionEvidenceError(f"{field} must be a lowercase SHA-256 digest")

    model = {
        "model_id": identity.resolved_model,
        "model_digest": identity.model_digest,
        "instruction_digest": transform.prompt_digest,
        "task_instruction_digest": transform.task_instruction_digest,
        "system_instruction_digest": transform.system_instruction_digest,
        "source_input_digest": transform.source_input_digest,
        "request_digest": transform.request_digest,
        "response_digest": transform.response_digest,
        "output_digest": transform.output_digest,
        "generation": {
            "seed": transform.seed,
            "temperature": transform.temperature,
            "top_p": transform.top_p,
            "num_predict": transform.num_predict,
        },
    }
    artifacts = [
        {
            "artifact_id": f"{execution_id.strip()}:ollama-{role}",
            "role": role,
            "sha256": digest,
            "media_type": media_type,
            "locator": f"urn:sha256:{digest}",
        }
        for role, digest, media_type in (
            ("request", transform.request_digest, "application/json"),
            ("response", transform.response_digest, "application/json"),
            ("output", transform.output_digest, "text/plain"),
        )
    ]
    return {"model": model, "artifacts": artifacts}


__all__ = ["OllamaExecutionEvidenceError", "build_b1_execution_evidence"]

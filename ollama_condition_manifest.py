"""Bind verified local Ollama model identity and call evidence to condition manifests.

This helper creates only the model-specific fields consumed by
condition_contract.validate_condition_manifest(). It does not create an
execution authorization, approve a protocol, or execute a benchmark.
"""
from __future__ import annotations

from typing import Any

from ollama_adapter import OllamaTransformResult
from ollama_model_identity import OllamaModelIdentity


def build_model_condition_fields(
    *,
    condition_id: str,
    comparison_pair_id: str,
    identity: OllamaModelIdentity,
    transform: OllamaTransformResult,
) -> dict[str, Any]:
    """Return B1/B3 manifest fields bound to the exact identity and call result.

    B1 and B3 must use the same base task instruction, source, model artifact
    and generation controls for a matched comparison. B3's LENS system
    intervention is recorded separately in its LENS contract fields.
    """
    if condition_id not in {"B1", "B3"}:
        raise ValueError("model condition fields are defined only for B1 and B3")
    if not isinstance(comparison_pair_id, str) or not comparison_pair_id.strip():
        raise ValueError("comparison_pair_id must be a non-empty string")
    if not isinstance(identity, OllamaModelIdentity):
        raise TypeError("identity must be an OllamaModelIdentity")
    if not isinstance(transform, OllamaTransformResult):
        raise TypeError("transform must be an OllamaTransformResult")
    if identity.resolved_model != transform.model_requested:
        raise ValueError("resolved model identity does not match transform request")
    if transform.model_returned != identity.resolved_model:
        raise ValueError("Ollama response model does not match resolved model identity")
    if transform.model_digest != identity.model_digest:
        raise ValueError("transform evidence is not bound to the supplied model identity")
    if not transform.model_identity_evidence:
        raise ValueError("transform evidence is missing model identity evidence")
    if transform.model_identity_evidence.get("model_digest") != identity.model_digest:
        raise ValueError("transform identity evidence digest mismatch")
    return {
        "comparison_pair_id": comparison_pair_id.strip(),
        "model_id": identity.resolved_model,
        "model_digest": identity.model_digest,
        "task_instruction_digest": transform.task_instruction_digest,
        "source_input_digest": transform.source_input_digest,
        "seed": transform.seed,
        "temperature": transform.temperature,
        "top_p": transform.top_p,
        "num_predict": transform.num_predict,
        "model_identity_evidence": identity.to_evidence_dict(),
        "ollama_request_digest": transform.request_digest,
        "ollama_response_digest": transform.response_digest,
        "ollama_output_digest": transform.output_digest,
    }


__all__ = ["build_model_condition_fields"]

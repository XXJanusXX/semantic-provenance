"""Approved LENS condition contracts and matched-comparison validation.

This module validates execution-manifest structure. It does not authorize a
pilot/confirmatory run, admit data, or establish that a hypothesis is supported.
"""
from __future__ import annotations

import math
import re
from collections.abc import Mapping
from datetime import datetime
from enum import StrEnum
from typing import Any

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_COMMIT = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")


class ConditionId(StrEnum):
    B0 = "B0"
    B1 = "B1"
    B2 = "B2"
    B3 = "B3"
    B4 = "B4"
    B5 = "B5"


CONDITION_DEFINITIONS: dict[ConditionId, str] = {
    ConditionId.B0: "Direct transformation reference/diagnostic condition",
    ConditionId.B1: "Ollama-mediated direct transformation baseline",
    ConditionId.B2: "Semantic/ontological mediation diagnostic/supporting condition",
    ConditionId.B3: "Ollama with LENS contract and semantic validation",
    ConditionId.B4: "B3 plus conventional integrity and provenance mechanisms",
    ConditionId.B5: "B4 plus distributed-ledger technology; optional and deferred",
}

HYPOTHESIS_COMPARISONS = {
    "H1": {"role": "PRIMARY", "left": "B3", "right": "B1", "endpoint": "SF"},
    "H2": {"role": "SECONDARY", "left": "B3", "right": "B1", "endpoint": "RFR"},
    "H3": {
        "role": "SECONDARY",
        "left": "DETECTOR",
        "right": "INDEPENDENT_GROUND_TRUTH",
        "endpoint": "POSITIVE_BOUNDARY_DETECTION",
    },
    "H4": {"role": "SECONDARY", "left": "B4", "right": "B3", "endpoint": "PC"},
}

_COMMON_FIELDS = (
    "execution_id",
    "case_id",
    "source_revision",
    "dataset_manifest_digest",
    "environment_digest",
    "configuration_digest",
    "started_at",
    "status",
)
_MODEL_FIELDS = (
    "model_id",
    "model_digest",
    "task_instruction_digest",
    "source_input_digest",
    "seed",
    "temperature",
    "top_p",
    "num_predict",
)
_MODEL_TEXT_FIELDS = (
    "model_id",
    "model_digest",
    "task_instruction_digest",
    "source_input_digest",
)
_LENS_FIELDS = (
    "semantic_contract_digest",
    "invariant_registry_digest",
    "validator_version",
    "reconciliation_version",
)
_CRYPTO_FIELDS = (
    "canonicalization_profile",
    "digest_algorithm",
    "provenance_schema_version",
    "trust_store_digest",
)
_B4_BINDING_FIELDS = (
    "b3_invariant_evaluation_digest",
    "b3_registry_digest",
    "b3_source_digest",
    "b3_target_digest",
)
_LEDGER_FIELDS = ("ledger_network", "ledger_chain_id", "ledger_contract", "ledger_contract_version")


class ConditionManifestError(ValueError):
    """Raised when a condition manifest violates the approved contract."""


def _text(manifest: Mapping[str, Any], key: str) -> str:
    value = manifest.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ConditionManifestError(f"{key} must be a non-empty string")
    return value.strip()


def _digest(manifest: Mapping[str, Any], key: str) -> str:
    value = _text(manifest, key)
    if not _SHA256.fullmatch(value):
        raise ConditionManifestError(f"{key} must be a lowercase SHA-256 hex digest")
    return value


def _required_fields(manifest: Mapping[str, Any], fields: tuple[str, ...]) -> None:
    for field in fields:
        _text(manifest, field)


def validate_condition_manifest(manifest: Mapping[str, Any]) -> ConditionId:
    """Validate a B0–B5 execution manifest against the approved proposal mapping."""
    if not isinstance(manifest, Mapping):
        raise TypeError("condition manifest must be a mapping")
    if manifest.get("schema_version") != "0.1.0":
        raise ConditionManifestError("schema_version must be 0.1.0")
    try:
        condition = ConditionId(_text(manifest, "condition_id"))
    except ValueError as exc:
        raise ConditionManifestError("condition_id must be B0, B1, B2, B3, B4 or B5") from exc

    _required_fields(manifest, _COMMON_FIELDS)
    if not _COMMIT.fullmatch(_text(manifest, "source_revision")):
        raise ConditionManifestError("source_revision must be an immutable Git commit SHA")
    for key in ("dataset_manifest_digest", "environment_digest", "configuration_digest"):
        _digest(manifest, key)

    if manifest["status"] not in {"COMPLETED", "FAILED", "NOT_RUN"}:
        raise ConditionManifestError("status must be COMPLETED, FAILED or NOT_RUN")
    if "confirmatory" not in manifest or not isinstance(manifest["confirmatory"], bool):
        raise ConditionManifestError("confirmatory must be a boolean")
    try:
        started_at = datetime.fromisoformat(_text(manifest, "started_at").replace("Z", "+00:00"))
    except ValueError as exc:
        raise ConditionManifestError("started_at must be an ISO-8601 timestamp") from exc
    if started_at.tzinfo is None:
        raise ConditionManifestError("started_at must include a timezone")

    if condition in {ConditionId.B1, ConditionId.B3, ConditionId.B4, ConditionId.B5}:
        _required_fields(manifest, ("comparison_pair_id", *_MODEL_TEXT_FIELDS))
        _digest(manifest, "model_digest")
        _digest(manifest, "task_instruction_digest")
        _digest(manifest, "source_input_digest")
        if isinstance(manifest["seed"], bool) or not isinstance(manifest["seed"], int):
            raise ConditionManifestError("seed must be an integer")
        temperature = manifest["temperature"]
        top_p = manifest["top_p"]
        if isinstance(temperature, bool) or not isinstance(temperature, (int, float)) or not math.isfinite(temperature) or temperature < 0:
            raise ConditionManifestError("temperature must be finite and non-negative")
        if isinstance(top_p, bool) or not isinstance(top_p, (int, float)) or not math.isfinite(top_p) or not 0 < top_p <= 1:
            raise ConditionManifestError("top_p must be finite and in (0, 1]")
        if isinstance(manifest["num_predict"], bool) or not isinstance(manifest["num_predict"], int) or manifest["num_predict"] < 1:
            raise ConditionManifestError("num_predict must be a positive integer")

    if condition is ConditionId.B2:
        _required_fields(manifest, ("ontology_id", "ontology_version", "mapping_rules_digest", "adapter_id", "adapter_version"))
        _digest(manifest, "mapping_rules_digest")

    if condition in {ConditionId.B3, ConditionId.B4, ConditionId.B5}:
        _required_fields(manifest, _LENS_FIELDS)
        _digest(manifest, "semantic_contract_digest")
        _digest(manifest, "invariant_registry_digest")

    if condition in {ConditionId.B4, ConditionId.B5}:
        _required_fields(manifest, _CRYPTO_FIELDS)
        _digest(manifest, "trust_store_digest")
        if condition is ConditionId.B4:
            _required_fields(manifest, _B4_BINDING_FIELDS)
            for key in _B4_BINDING_FIELDS:
                _digest(manifest, key)
        if manifest["digest_algorithm"].lower() != "sha256":
            raise ConditionManifestError("digest_algorithm must be sha256 for this contract")

    if condition is ConditionId.B5:
        _required_fields(manifest, _LEDGER_FIELDS)
        if manifest["confirmatory"]:
            raise ConditionManifestError("B5/DLT is deferred and cannot be marked confirmatory")

    return condition


def _same(left: Mapping[str, Any], right: Mapping[str, Any], fields: tuple[str, ...]) -> None:
    mismatches = [field for field in fields if left.get(field) != right.get(field)]
    if mismatches:
        raise ConditionManifestError(f"matched conditions differ on controlled fields: {mismatches}")


def validate_b1_b3_pair(b1: Mapping[str, Any], b3: Mapping[str, Any]) -> None:
    """Validate H1/H2 paired controls; B3 may add a LENS system instruction."""
    if validate_condition_manifest(b1) is not ConditionId.B1:
        raise ConditionManifestError("left manifest must be B1")
    if validate_condition_manifest(b3) is not ConditionId.B3:
        raise ConditionManifestError("right manifest must be B3")
    _same(
        b1,
        b3,
        (
            "case_id",
            "comparison_pair_id",
            "source_revision",
            "dataset_manifest_digest",
            "environment_digest",
            "model_id",
            "model_digest",
            "task_instruction_digest",
            "source_input_digest",
            "seed",
            "temperature",
            "top_p",
            "num_predict",
        ),
    )


def validate_b3_b4_pair(b3: Mapping[str, Any], b4: Mapping[str, Any]) -> None:
    """Validate H4 paired controls; B4 adds conventional crypto/provenance evidence."""
    if validate_condition_manifest(b3) is not ConditionId.B3:
        raise ConditionManifestError("left manifest must be B3")
    if validate_condition_manifest(b4) is not ConditionId.B4:
        raise ConditionManifestError("right manifest must be B4")
    _same(
        b3,
        b4,
        (
            "case_id",
            "comparison_pair_id",
            "source_revision",
            "dataset_manifest_digest",
            "environment_digest",
            "model_id",
            "model_digest",
            "task_instruction_digest",
            "source_input_digest",
            "seed",
            "temperature",
            "top_p",
            "num_predict",
            "semantic_contract_digest",
            "invariant_registry_digest",
            "validator_version",
            "reconciliation_version",
        ),
    )
    if b4.get("b3_registry_digest") != b3.get("invariant_registry_digest"):
        raise ConditionManifestError("B4 provenance registry digest does not match the matched B3 registry")


def validate_h3_evidence_manifest(manifest: Mapping[str, Any]) -> None:
    """Require ground-truth provenance independent of detector output for H3."""
    if not isinstance(manifest, Mapping):
        raise TypeError("H3 evidence manifest must be a mapping")
    _required_fields(
        manifest,
        (
            "detector_version",
            "positive_case_set_digest",
            "ground_truth_digest",
            "annotator_set_digest",
            "adjudication_record_digest",
        ),
    )
    for key in (
        "positive_case_set_digest",
        "ground_truth_digest",
        "annotator_set_digest",
        "adjudication_record_digest",
    ):
        _digest(manifest, key)
    if manifest.get("ground_truth_independent_of_detector") is not True:
        raise ConditionManifestError("H3 ground truth must be explicitly independent of detector output")


__all__ = [
    "CONDITION_DEFINITIONS",
    "HYPOTHESIS_COMPARISONS",
    "ConditionId",
    "ConditionManifestError",
    "validate_b1_b3_pair",
    "validate_b3_b4_pair",
    "validate_condition_manifest",
    "validate_h3_evidence_manifest",
]

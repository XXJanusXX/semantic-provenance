"""Deterministic extraction and comparison of declared semantic fields.

This module operates on structured JSON-like records. It does not infer meaning
from free text or perform model-based semantic parsing.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Protocol

from semantic_paths import SemanticPathError, parse_semantic_path, resolve_semantic_path
from semantic_provenance import (
    EvaluationReport,
    InvariantDefinition,
    InvariantObservation,
    InvariantStatus,
    canonical_bytes,
    evaluate_invariants,
)


@dataclass(frozen=True, slots=True)
class SemanticField:
    """A declared semantic field to preserve across a transformation."""

    field_id: str
    description: str
    semantic_path: str
    criticality: str = "REQUIRED"

    def __post_init__(self) -> None:
        if not all(
            isinstance(value, str) and value.strip()
            for value in (self.field_id, self.description, self.semantic_path)
        ):
            raise ValueError("field ID, description and semantic path must be non-empty strings")
        if self.criticality not in {"REQUIRED", "OPTIONAL"}:
            raise ValueError("criticality must be REQUIRED or OPTIONAL")
        _path_segments(self.semantic_path)


@dataclass(frozen=True, slots=True)
class ExtractedSemanticField:
    """The value found at a declared path, preserving absent vs explicit null."""

    field_id: str
    semantic_path: str
    present: bool
    value: Any = None


class ValueState(StrEnum):
    MISSING = "MISSING"
    NULL = "NULL"
    PRESENT = "PRESENT"


class ExtractionStatus(StrEnum):
    COMPLETE = "COMPLETE"
    PARTIAL = "PARTIAL"
    FAILED = "FAILED"


@dataclass(frozen=True, slots=True)
class ExtractionResult:
    """Adapter-neutral result; it does not imply independent ground truth."""

    adapter_id: str
    adapter_version: str
    status: ExtractionStatus
    fields: tuple[ExtractedSemanticField, ...]
    errors: tuple[str, ...] = ()


class SemanticExtractor(Protocol):
    """Contract for deterministic, ontology-backed or model-backed adapters."""

    adapter_id: str
    adapter_version: str

    def extract(
        self,
        payload: Mapping[str, Any],
        fields: Iterable[SemanticField],
    ) -> ExtractionResult: ...


class StructuredRecordExtractor:
    """Reference adapter for explicitly declared paths in structured records."""

    adapter_id = "structured-record-paths"
    adapter_version = "0.2.0"

    def extract(
        self,
        payload: Mapping[str, Any],
        fields: Iterable[SemanticField],
    ) -> ExtractionResult:
        try:
            extracted = extract_semantic_fields(payload, fields)
        except (TypeError, ValueError) as exc:
            return ExtractionResult(
                adapter_id=self.adapter_id,
                adapter_version=self.adapter_version,
                status=ExtractionStatus.FAILED,
                fields=(),
                errors=(f"{type(exc).__name__}: {exc}",),
            )
        status = (
            ExtractionStatus.COMPLETE
            if all(item.present for item in extracted)
            else ExtractionStatus.PARTIAL
        )
        return ExtractionResult(
            adapter_id=self.adapter_id,
            adapter_version=self.adapter_version,
            status=status,
            fields=extracted,
        )


def _path_segments(path: str) -> tuple[str | int, ...]:
    """Compatibility wrapper around the canonical semantic-path parser."""
    try:
        return parse_semantic_path(path)
    except SemanticPathError as exc:
        raise ValueError(str(exc)) from exc


def value_state(field: ExtractedSemanticField) -> ValueState:
    """Distinguish a missing path from explicit null and a concrete value."""
    if not field.present:
        return ValueState.MISSING
    if field.value is None:
        return ValueState.NULL
    return ValueState.PRESENT


def extract_semantic_fields(
    payload: Mapping[str, Any],
    fields: Iterable[SemanticField],
) -> tuple[ExtractedSemanticField, ...]:
    """Extract declared object fields without interpreting or normalising their meaning."""
    if not isinstance(payload, Mapping):
        raise TypeError("payload must be a mapping")
    declared = list(fields)
    ids = [field.field_id for field in declared]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate semantic field IDs")

    extracted: list[ExtractedSemanticField] = []
    for field in declared:
        try:
            resolution = resolve_semantic_path(payload, field.semantic_path)
        except SemanticPathError as exc:
            raise ValueError(str(exc)) from exc
        extracted.append(
            ExtractedSemanticField(
                field_id=field.field_id,
                semantic_path=field.semantic_path,
                present=resolution.present,
                value=resolution.value,
            )
        )
    return tuple(extracted)


def detect_semantic_changes(
    source: Mapping[str, Any],
    target: Mapping[str, Any],
    fields: Iterable[SemanticField],
) -> EvaluationReport:
    """Compare declared source fields with their transformed counterparts.

    Source-absent fields are NOT_APPLICABLE. A source-present field missing
    from the target or changed in value is FAIL. Exact structured equality is
    PASS. Unsupported values fail closed through canonical_bytes().
    """
    declared = list(fields)
    source_values = {
        item.field_id: item
        for item in extract_semantic_fields(source, declared)
    }
    target_values = {
        item.field_id: item
        for item in extract_semantic_fields(target, declared)
    }
    definitions = [
        InvariantDefinition(
            invariant_id=field.field_id,
            description=field.description,
            semantic_path=field.semantic_path,
            criticality=field.criticality,
        )
        for field in declared
    ]
    observations: list[InvariantObservation] = []
    for field in declared:
        original = source_values[field.field_id]
        transformed = target_values[field.field_id]
        if not original.present and transformed.present:
            status = InvariantStatus.INTRODUCED
            rationale = "Field is introduced in the transformed target but absent from the source."
        elif not original.present:
            status = InvariantStatus.NOT_APPLICABLE
            rationale = (
                "Field is absent from both source and target; no preservation claim is evaluated."
            )
        elif not transformed.present:
            status = InvariantStatus.FAIL
            rationale = "Source field is absent from the transformed target."
        elif canonical_bytes(original.value) == canonical_bytes(transformed.value):
            status = InvariantStatus.PASS
            rationale = "Structured field value is unchanged."
        else:
            status = InvariantStatus.FAIL
            rationale = "Structured field value differs between source and target."
        observations.append(
            InvariantObservation(
                invariant_id=field.field_id,
                status=status,
                source_value=original.value,
                target_value=transformed.value,
                rationale=rationale,
                evidence_ref=field.semantic_path,
            )
        )
    return evaluate_invariants(definitions, observations)


__all__ = [
    "ExtractionResult",
    "ExtractionStatus",
    "ExtractedSemanticField",
    "SemanticExtractor",
    "SemanticField",
    "StructuredRecordExtractor",
    "ValueState",
    "detect_semantic_changes",
    "extract_semantic_fields",
    "value_state",
]

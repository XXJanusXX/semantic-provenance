"""Pluggable ontology- and model-mediated extraction adapter contracts.

Adapters emit candidate extractions, never ground-truth labels. No network,
LLM provider or ontology service is invoked by this module; integrations are
injected by the caller and must be versioned externally.
"""
from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from math import isfinite
from typing import Any, Protocol

from semantic_extraction import (
    ExtractionStatus,
    ExtractedSemanticField,
    SemanticField,
)


class CandidateStatus(StrEnum):
    EXTRACTED = "EXTRACTED"
    NOT_FOUND = "NOT_FOUND"
    AMBIGUOUS = "AMBIGUOUS"
    FAILED = "FAILED"


@dataclass(frozen=True, slots=True)
class ExtractionCandidate:
    """Adapter-produced candidate, explicitly distinct from adjudicated truth."""

    field_id: str
    status: CandidateStatus
    value: Any = None
    confidence: float | None = None
    evidence_ref: str | None = None
    rationale: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.field_id, str) or not self.field_id.strip():
            raise ValueError("field_id must be a non-empty string")
        if not isinstance(self.status, CandidateStatus):
            raise TypeError("status must be a CandidateStatus")
        if self.confidence is not None:
            if isinstance(self.confidence, bool) or not isinstance(self.confidence, (int, float)):
                raise ValueError("confidence must be numeric or None")
            if not isfinite(self.confidence) or not 0 <= self.confidence <= 1:
                raise ValueError("confidence must be between 0 and 1")
        for name, value in (("evidence_ref", self.evidence_ref), ("rationale", self.rationale)):
            if value is not None and not isinstance(value, str):
                raise ValueError(f"{name} must be a string or None")


@dataclass(frozen=True, slots=True)
class CandidateExtractionResult:
    adapter_id: str
    adapter_version: str
    status: ExtractionStatus
    candidates: tuple[ExtractionCandidate, ...]
    errors: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.adapter_id.strip() or not self.adapter_version.strip():
            raise ValueError("adapter ID and version must be non-empty")
        ids = [candidate.field_id for candidate in self.candidates]
        if len(ids) != len(set(ids)):
            raise ValueError("candidate field IDs must be unique")


class CandidateAdapter(Protocol):
    adapter_id: str
    adapter_version: str

    def extract_candidates(
        self, text: str, fields: Sequence[SemanticField]
    ) -> CandidateExtractionResult: ...


class OntologyLookup(Protocol):
    def __call__(self, text: str, field: SemanticField) -> Sequence[Mapping[str, Any]]: ...


class OntologyCandidateAdapter:
    """Adapter around a caller-supplied ontology lookup implementation."""

    adapter_id = "ontology-mediated"
    adapter_version = "0.1.0"

    def __init__(self, lookup: OntologyLookup) -> None:
        if not callable(lookup):
            raise TypeError("lookup must be callable")
        self._lookup = lookup

    def extract_candidates(
        self, text: str, fields: Sequence[SemanticField]
    ) -> CandidateExtractionResult:
        if not isinstance(text, str):
            return CandidateExtractionResult(
                self.adapter_id, self.adapter_version, ExtractionStatus.FAILED, (),
                ("TypeError: text must be a string",),
            )
        candidates: list[ExtractionCandidate] = []
        errors: list[str] = []
        for field in fields:
            try:
                matches = list(self._lookup(text, field))
                if not matches:
                    candidates.append(ExtractionCandidate(
                        field.field_id, CandidateStatus.NOT_FOUND,
                        rationale="Ontology lookup returned no candidates.",
                    ))
                elif len(matches) > 1:
                    candidates.append(ExtractionCandidate(
                        field.field_id, CandidateStatus.AMBIGUOUS,
                        value=matches,
                        rationale="Ontology lookup returned multiple candidates; adjudication required.",
                    ))
                else:
                    match = matches[0]
                    if not isinstance(match, Mapping) or "value" not in match:
                        raise ValueError("ontology match must be an object containing value")
                    candidates.append(ExtractionCandidate(
                        field.field_id, CandidateStatus.EXTRACTED,
                        value=match["value"],
                        confidence=match.get("confidence"),
                        evidence_ref=match.get("evidence_ref"),
                        rationale=str(match.get("rationale", "Single ontology candidate returned.")),
                    ))
            except Exception as exc:  # adapter boundary converts integration errors to findings
                errors.append(f"{field.field_id}: {type(exc).__name__}: {exc}")
                candidates.append(ExtractionCandidate(
                    field.field_id, CandidateStatus.FAILED,
                    rationale="Ontology lookup failed; inspect adapter error.",
                ))
        status = (
            ExtractionStatus.FAILED if errors and not any(
                c.status is CandidateStatus.EXTRACTED for c in candidates
            ) else ExtractionStatus.PARTIAL if errors or any(
                c.status is not CandidateStatus.EXTRACTED for c in candidates
            ) else ExtractionStatus.COMPLETE
        )
        return CandidateExtractionResult(
            self.adapter_id, self.adapter_version, status, tuple(candidates), tuple(errors)
        )


class ModelInference(Protocol):
    def __call__(self, text: str, fields: Sequence[SemanticField]) -> Mapping[str, Any]: ...


class ModelCandidateAdapter:
    """Adapter around an injected model function; this module never calls a vendor API."""

    adapter_id = "model-mediated"

    def __init__(
        self,
        infer: ModelInference,
        *,
        model_id: str,
        adapter_version: str = "0.1.0",
    ) -> None:
        if not callable(infer):
            raise TypeError("infer must be callable")
        if not isinstance(model_id, str) or not model_id.strip():
            raise ValueError("model_id must be a non-empty string")
        if not isinstance(adapter_version, str) or not adapter_version.strip():
            raise ValueError("adapter_version must be a non-empty string")
        self._infer = infer
        self.adapter_id = f"model-mediated:{model_id}"
        self.adapter_version = adapter_version

    def extract_candidates(
        self, text: str, fields: Sequence[SemanticField]
    ) -> CandidateExtractionResult:
        if not isinstance(text, str):
            return CandidateExtractionResult(
                self.adapter_id, self.adapter_version, ExtractionStatus.FAILED, (),
                ("TypeError: text must be a string",),
            )
        try:
            output = self._infer(text, fields)
            if not isinstance(output, Mapping):
                raise TypeError("model adapter must return a mapping keyed by field ID")
            declared = {field.field_id for field in fields}
            unexpected = set(output) - declared
            if unexpected:
                raise ValueError(f"model returned undeclared field IDs: {sorted(unexpected)}")
            candidates: list[ExtractionCandidate] = []
            for field in fields:
                raw = output.get(field.field_id)
                if raw is None:
                    candidates.append(ExtractionCandidate(
                        field.field_id, CandidateStatus.NOT_FOUND,
                        rationale="Model returned no candidate for this field.",
                    ))
                elif not isinstance(raw, Mapping) or "value" not in raw:
                    raise ValueError(f"model output for {field.field_id} must contain value")
                else:
                    candidates.append(ExtractionCandidate(
                        field.field_id, CandidateStatus.EXTRACTED,
                        value=raw["value"],
                        confidence=raw.get("confidence"),
                        evidence_ref=raw.get("evidence_ref"),
                        rationale=str(raw.get("rationale", "Model candidate returned.")),
                    ))
            status = (
                ExtractionStatus.COMPLETE
                if all(c.status is CandidateStatus.EXTRACTED for c in candidates)
                else ExtractionStatus.PARTIAL
            )
            return CandidateExtractionResult(
                self.adapter_id, self.adapter_version, status, tuple(candidates)
            )
        except Exception as exc:
            return CandidateExtractionResult(
                self.adapter_id, self.adapter_version, ExtractionStatus.FAILED, (),
                (f"{type(exc).__name__}: {exc}",),
            )


def candidates_to_structured_fields(
    result: CandidateExtractionResult,
    fields: Sequence[SemanticField],
) -> tuple[ExtractedSemanticField, ...]:
    """Project extracted candidates to fields; non-extracted statuses remain absent.

    This conversion does not convert confidence into truth or adjudication.
    """
    by_id = {candidate.field_id: candidate for candidate in result.candidates}
    declared = {field.field_id for field in fields}
    if set(by_id) - declared:
        raise ValueError("candidate result contains undeclared field IDs")
    return tuple(
        ExtractedSemanticField(
            field_id=field.field_id,
            semantic_path=field.semantic_path,
            present=field.field_id in by_id
            and by_id[field.field_id].status is CandidateStatus.EXTRACTED,
            value=(
                by_id[field.field_id].value
                if field.field_id in by_id
                and by_id[field.field_id].status is CandidateStatus.EXTRACTED
                else None
            ),
        )
        for field in fields
    )


__all__ = [
    "CandidateAdapter", "CandidateExtractionResult", "CandidateStatus",
    "ExtractionCandidate", "ModelCandidateAdapter", "ModelInference",
    "OntologyCandidateAdapter", "OntologyLookup", "candidates_to_structured_fields",
]

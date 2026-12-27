from __future__ import annotations

import math

import pytest

from semantic_adapters import (
    CandidateStatus, ExtractionCandidate, ModelCandidateAdapter,
    OntologyCandidateAdapter, candidates_to_structured_fields,
)
from semantic_extraction import ExtractionStatus, SemanticField

FIELDS = [
    SemanticField("ENTITY", "Entity identity", "$.entities"),
    SemanticField("POLARITY", "Proposition polarity", "$.polarity"),
]


def test_ontology_adapter_returns_single_candidate_and_preserves_evidence():
    adapter = OntologyCandidateAdapter(
        lambda text, field: (
            [{"value": "ACCOUNT", "confidence": 0.8, "evidence_ref": "span:0-7"}]
            if field.field_id == "ENTITY" else []
        )
    )
    result = adapter.extract_candidates("account is active", FIELDS)
    assert result.status is ExtractionStatus.PARTIAL
    assert result.candidates[0].status is CandidateStatus.EXTRACTED
    assert result.candidates[0].evidence_ref == "span:0-7"
    assert result.candidates[1].status is CandidateStatus.NOT_FOUND


def test_ontology_adapter_does_not_resolve_ambiguous_matches():
    adapter = OntologyCandidateAdapter(
        lambda text, field: [{"value": "A"}, {"value": "B"}]
    )
    result = adapter.extract_candidates("ambiguous", [FIELDS[0]])
    assert result.candidates[0].status is CandidateStatus.AMBIGUOUS
    assert result.status is ExtractionStatus.PARTIAL


def test_ontology_adapter_captures_lookup_failure():
    def fail(text, field):
        raise RuntimeError("ontology unavailable")
    result = OntologyCandidateAdapter(fail).extract_candidates("x", [FIELDS[0]])
    assert result.status is ExtractionStatus.FAILED
    assert "ontology unavailable" in result.errors[0]


def test_model_adapter_records_candidate_but_does_not_claim_ground_truth():
    adapter = ModelCandidateAdapter(
        lambda text, fields: {
            "ENTITY": {"value": "ACCOUNT", "confidence": 0.91, "evidence_ref": "token:0"},
            "POLARITY": {"value": "NEGATIVE", "confidence": 0.73},
        },
        model_id="test-model-v1",
    )
    result = adapter.extract_candidates("account is not active", FIELDS)
    assert result.adapter_id == "model-mediated:test-model-v1"
    assert result.status is ExtractionStatus.COMPLETE
    assert result.candidates[0].confidence == 0.91


def test_model_adapter_rejects_undeclared_field_ids():
    adapter = ModelCandidateAdapter(
        lambda text, fields: {"UNKNOWN": {"value": "x"}},
        model_id="test-model",
    )
    result = adapter.extract_candidates("text", FIELDS)
    assert result.status is ExtractionStatus.FAILED
    assert "undeclared" in result.errors[0]


def test_model_adapter_failure_is_fail_closed():
    result = ModelCandidateAdapter(
        lambda text, fields: (_ for _ in ()).throw(RuntimeError("inference failed")),
        model_id="test-model",
    ).extract_candidates("text", FIELDS)
    assert result.status is ExtractionStatus.FAILED
    assert result.candidates == ()


def test_candidate_confidence_is_bounded_and_not_required():
    assert ExtractionCandidate("ENTITY", CandidateStatus.EXTRACTED, value="A").confidence is None
    with pytest.raises(ValueError, match="between 0 and 1"):
        ExtractionCandidate("ENTITY", CandidateStatus.EXTRACTED, value="A", confidence=1.1)
    with pytest.raises(ValueError, match="between 0 and 1"):
        ExtractionCandidate("ENTITY", CandidateStatus.EXTRACTED, value="A", confidence=math.nan)


def test_candidate_projection_does_not_promote_ambiguous_or_missing_to_truth():
    adapter = OntologyCandidateAdapter(lambda text, field: (
        [{"value": "A"}, {"value": "B"}] if field.field_id == "ENTITY" else []
    ))
    result = adapter.extract_candidates("text", FIELDS)
    projected = candidates_to_structured_fields(result, FIELDS)
    assert projected[0].present is False
    assert projected[1].present is False


def test_candidate_projection_only_exposes_single_extracted_candidate():
    adapter = OntologyCandidateAdapter(lambda text, field: (
        [{"value": "A"}] if field.field_id == "ENTITY" else []
    ))
    result = adapter.extract_candidates("text", FIELDS)
    projected = candidates_to_structured_fields(result, FIELDS)
    assert projected[0].present is True
    assert projected[0].value == "A"
    assert projected[1].present is False

from dataclasses import replace

import pytest

from knowledge_graph_assertions import (
    AdjudicationState,
    EvidenceLocator,
    ExtractionState,
    TemporalEventType,
    append_temporal_event,
    build_semantic_assertion,
    build_temporal_assertion_event,
    verify_semantic_assertion,
    verify_temporal_ledger,
)


def _locator(locator_id="loc-1"):
    return EvidenceLocator(
        locator_id=locator_id,
        source_id="SRC-001",
        locator_type="document-fragment",
        uri="https://example.org/source/1",
        fragment="section-2",
        content_digest="a" * 64,
    )


def _assertion(*, value="A", locator=None, adjudication=AdjudicationState.UNREVIEWED):
    return build_semantic_assertion(
        subject={"entity_id": "E-1"},
        predicate="has_label",
        object=value,
        evidence_locators=[locator or _locator()],
        extraction_state=ExtractionState.COMPLETE,
        adjudication_state=adjudication,
        extractor_id="structured-record-paths",
        extractor_version="0.1.0",
        created_at="2026-12-27T00:00:00Z",
    )


def _event(assertion, event_type=TemporalEventType.ASSERTED, **kwargs):
    return build_temporal_assertion_event(
        event_type=event_type,
        assertion=assertion,
        valid_time_start="2026-01-01T00:00:00Z",
        valid_time_end=None,
        recorded_at="2026-12-27T00:00:00Z",
        rationale="Recorded for graph traceability.",
        **kwargs,
    )


def test_assertion_requires_evidence_locator():
    with pytest.raises(ValueError, match="at least one evidence locator"):
        build_semantic_assertion(
            subject="s",
            predicate="p",
            object="o",
            evidence_locators=[],
            extraction_state=ExtractionState.COMPLETE,
            created_at="2026-12-27T00:00:00Z",
        )


def test_assertion_is_content_addressed_and_deterministic():
    first = _assertion()
    second = _assertion()
    assert first.assertion_id == first.assertion_digest
    assert first.assertion_digest == second.assertion_digest
    assert verify_semantic_assertion(first, [_locator()]) == ()


def test_assertion_distinguishes_extraction_and_adjudication_states():
    item = _assertion(adjudication=AdjudicationState.CONTESTED)
    assert item.extraction_state is ExtractionState.COMPLETE
    assert item.adjudication_state is AdjudicationState.CONTESTED


def test_assertion_rejects_duplicate_locator_ids():
    with pytest.raises(ValueError, match="must be unique"):
        build_semantic_assertion(
            subject="s",
            predicate="p",
            object="o",
            evidence_locators=[_locator(), _locator()],
            extraction_state=ExtractionState.COMPLETE,
            created_at="2026-12-27T00:00:00Z",
        )


def test_assertion_verification_requires_locator_closure():
    item = _assertion()
    assert "EVIDENCE_LOCATOR_NOT_RESOLVED" in verify_semantic_assertion(item, [])
    assert "ASSERTION_DIGEST_MISMATCH" in verify_semantic_assertion(
        replace(item, object="tampered"), [_locator()]
    )


def test_locator_rejects_malformed_content_digest():
    with pytest.raises(ValueError, match="lowercase SHA-256"):
        EvidenceLocator("loc", "src", "document", "https://example.org", content_digest="bad")


def test_temporal_event_separates_valid_and_recorded_time():
    event = _event(_assertion())
    assert event.valid_time_start == "2026-01-01T00:00:00Z"
    assert event.recorded_at == "2026-12-27T00:00:00Z"
    assert verify_temporal_ledger([event]).valid


def test_temporal_event_rejects_invalid_interval():
    with pytest.raises(ValueError, match="later than"):
        build_temporal_assertion_event(
            event_type=TemporalEventType.ASSERTED,
            assertion=_assertion(),
            valid_time_start="2026-02-01T00:00:00Z",
            valid_time_end="2026-01-01T00:00:00Z",
            recorded_at="2026-12-27T00:00:00Z",
            rationale="Invalid interval.",
        )


def test_correction_requires_prior_assertion_reference():
    with pytest.raises(ValueError, match="requires a prior assertion"):
        _event(_assertion(value="B"), TemporalEventType.CORRECTED)


def test_append_correction_preserves_prior_assertion():
    original = _assertion(value="A")
    first = _event(original)
    corrected = _assertion(value="B", locator=_locator("loc-2"))
    correction = _event(
        corrected,
        TemporalEventType.CORRECTED,
        supersedes_assertion_id=original.assertion_id,
    )
    ledger = append_temporal_event([first], correction)
    assert len(ledger) == 2
    assert ledger[0] == first
    assert ledger[0].assertion.object == "A"
    assert ledger[1].assertion.object == "B"
    assert verify_temporal_ledger(ledger).valid


def test_append_rejects_forward_or_unknown_supersession():
    correction = _event(
        _assertion(value="B", locator=_locator("loc-2")),
        TemporalEventType.CORRECTED,
        supersedes_assertion_id="f" * 64,
    )
    with pytest.raises(ValueError, match="must already exist"):
        append_temporal_event([], correction)


def test_append_rejects_duplicate_assertion_event():
    first = _event(_assertion())
    duplicate = _event(_assertion())
    with pytest.raises(ValueError, match="introduced only once"):
        append_temporal_event([first], duplicate)


def test_temporal_ledger_detects_event_tampering():
    event = _event(_assertion())
    tampered = replace(event, rationale="rewritten")
    report = verify_temporal_ledger([tampered])
    assert not report.valid
    assert any(error.startswith("EVENT_DIGEST_MISMATCH") for error in report.errors)


def test_adjudication_event_does_not_require_supersession():
    event = _event(
        _assertion(adjudication=AdjudicationState.ACCEPTED),
        TemporalEventType.ADJUDICATED,
    )
    assert verify_temporal_ledger([event]).valid

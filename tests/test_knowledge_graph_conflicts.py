from dataclasses import replace

import pytest

from knowledge_graph_conflicts import (
    AdjudicationDecision,
    ConflictClassification,
    append_adjudication_event,
    build_adjudication_event,
    build_conflict_set,
    verify_adjudication_ledger,
    verify_conflict_set,
)

ASSERTION_A = "a" * 64
ASSERTION_B = "b" * 64
KNOWN_ASSERTIONS = [ASSERTION_A, ASSERTION_B]
KNOWN_EVIDENCE = ["source:one", "source:two", "review:one"]


def _conflict():
    return build_conflict_set(
        assertion_ids=[ASSERTION_B, ASSERTION_A],
        classification=ConflictClassification.DIRECT_CONTRADICTION,
        rationale="Two source-backed assertions make incompatible claims.",
        evidence_locator_ids=["source:one", "source:two"],
        created_at="2026-12-27T02:00:00Z",
    )


def _event(conflict, decision=AdjudicationDecision.DEFER, prior=None, at="2026-12-27T03:00:00Z"):
    return build_adjudication_event(
        conflict_id=conflict.conflict_id,
        decision=decision,
        actor_id="reviewer-1",
        rationale="Recorded disposition for later review.",
        recorded_at=at,
        evidence_locator_ids=["review:one"],
        prior_event_id=prior,
    )


def test_conflict_set_is_deterministic_and_preserves_competing_assertions():
    first = _conflict()
    second = _conflict()
    assert first == second
    assert first.conflict_id == first.conflict_digest
    assert first.assertion_ids == (ASSERTION_A, ASSERTION_B)


def test_conflict_set_requires_two_distinct_assertions_and_evidence():
    with pytest.raises(ValueError, match="at least two"):
        build_conflict_set(
            assertion_ids=[ASSERTION_A],
            classification=ConflictClassification.OTHER,
            rationale="r",
            evidence_locator_ids=["source:one"],
            created_at="2026-12-27T02:00:00Z",
        )
    with pytest.raises(ValueError, match="unique"):
        build_conflict_set(
            assertion_ids=[ASSERTION_A, ASSERTION_A],
            classification=ConflictClassification.OTHER,
            rationale="r",
            evidence_locator_ids=["source:one"],
            created_at="2026-12-27T02:00:00Z",
        )
    with pytest.raises(ValueError, match="at least one"):
        build_conflict_set(
            assertion_ids=[ASSERTION_A, ASSERTION_B],
            classification=ConflictClassification.OTHER,
            rationale="r",
            evidence_locator_ids=[],
            created_at="2026-12-27T02:00:00Z",
        )


def test_conflict_verification_checks_assertion_and_evidence_closure():
    errors = verify_conflict_set(_conflict(), [ASSERTION_A], [])
    assert "ASSERTION_NOT_RESOLVED" in errors
    assert "EVIDENCE_LOCATOR_NOT_RESOLVED" in errors


def test_conflict_tampering_is_detected():
    conflict = replace(_conflict(), rationale="rewritten")
    assert "CONFLICT_DIGEST_MISMATCH" in verify_conflict_set(
        conflict, KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )


def test_first_disposition_and_append_only_reversal():
    conflict = _conflict()
    first = _event(conflict)
    withdrawal = _event(
        conflict,
        AdjudicationDecision.WITHDRAW_DECISION,
        prior=first.event_id,
        at="2026-12-27T04:00:00Z",
    )
    ledger = append_adjudication_event(
        [], first, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    ledger = append_adjudication_event(
        ledger, withdrawal, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    assert ledger == (first, withdrawal)
    assert ledger[0] == first
    assert verify_adjudication_ledger(
        ledger, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    ).valid


def test_competing_assertions_are_not_removed_by_decision():
    conflict = _conflict()
    event = _event(conflict, AdjudicationDecision.ACCEPT_ONE)
    ledger = append_adjudication_event(
        [], event, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    assert set(conflict.assertion_ids) == set(KNOWN_ASSERTIONS)
    assert len(ledger) == 1
    assert len(conflict.assertion_ids) == 2


def test_unknown_conflict_and_unresolved_evidence_are_rejected():
    conflict = _conflict()
    event = _event(conflict)
    with pytest.raises(ValueError, match="conflict set must exist"):
        append_adjudication_event(
            [], event, [], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
        )
    with pytest.raises(ValueError, match="invalid adjudication ledger"):
        append_adjudication_event(
            [], event, [conflict], KNOWN_ASSERTIONS, []
        )


def test_unknown_assertion_reference_invalidates_conflict_set():
    conflict = _conflict()
    report = verify_adjudication_ledger(
        [], [conflict], [ASSERTION_A], KNOWN_EVIDENCE
    )
    assert not report.valid
    assert any("ASSERTION_NOT_RESOLVED" in error for error in report.errors)


def test_event_tampering_and_duplicate_ids_are_detected():
    conflict = _conflict()
    event = _event(conflict)
    tampered = replace(event, rationale="tampered")
    report = verify_adjudication_ledger(
        [tampered], [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    assert not report.valid
    assert any("EVENT_DIGEST_MISMATCH" in error for error in report.errors)
    duplicate = verify_adjudication_ledger(
        [event, event], [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    assert any("DUPLICATE_EVENT_ID" in error for error in duplicate.errors)


def test_duplicate_conflict_ids_are_reported():
    conflict = _conflict()
    report = verify_adjudication_ledger(
        [], [conflict, conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    assert any("DUPLICATE_CONFLICT_ID" in error for error in report.errors)


def test_non_latest_prior_and_non_monotonic_chronology_are_rejected():
    conflict = _conflict()
    first = _event(conflict)
    second = _event(
        conflict, AdjudicationDecision.ESCALATE, prior=first.event_id,
        at="2026-12-27T04:00:00Z",
    )
    ledger = append_adjudication_event(
        [], first, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    ledger = append_adjudication_event(
        ledger, second, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
    )
    fork = _event(
        conflict, AdjudicationDecision.RETAIN_BOTH, prior=first.event_id,
        at="2026-12-27T05:00:00Z",
    )
    with pytest.raises(ValueError, match="latest event"):
        append_adjudication_event(
            ledger, fork, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
        )
    backdated = _event(
        conflict, AdjudicationDecision.REJECT_ONE, prior=second.event_id,
        at="2026-12-27T03:30:00Z",
    )
    with pytest.raises(ValueError, match="strictly increasing"):
        append_adjudication_event(
            ledger, backdated, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
        )



def test_append_rejects_tampered_event():
    conflict = _conflict()
    event = replace(_event(conflict), rationale="tampered")
    with pytest.raises(ValueError, match="integrity validation"):
        append_adjudication_event(
            [], event, [conflict], KNOWN_ASSERTIONS, KNOWN_EVIDENCE
        )

def test_decision_requires_explicit_evidence():
    with pytest.raises(ValueError, match="at least one"):
        build_adjudication_event(
            conflict_id=_conflict().conflict_id,
            decision=AdjudicationDecision.DEFER,
            actor_id="reviewer-1",
            rationale="r",
            recorded_at="2026-12-27T03:00:00Z",
            evidence_locator_ids=[],
        )

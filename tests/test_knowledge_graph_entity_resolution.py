from dataclasses import replace

import pytest

from knowledge_graph_entity_resolution import (
    MappingState,
    append_mapping_event,
    build_entity_mapping,
    build_mapping_decision_event,
    verify_entity_mapping,
    verify_mapping_ledger,
)


def _mapping():
    return build_entity_mapping(
        left_entity_id="entity-A", right_entity_id="entity-B",
        method="reviewed-reference-match", method_version="1.0",
        rationale="Candidate correspondence for review.",
        evidence_reference_ids=["source:1"], created_at="2026-12-27T00:00:00Z",
        confidence=0.8,
    )


def _event(mapping, state=MappingState.CANDIDATE, prior=None):
    return build_mapping_decision_event(
        mapping_id=mapping.mapping_id, state=state, decided_by="reviewer-1",
        rationale="Recorded as a review disposition.",
        recorded_at="2026-12-27T01:00:00Z",
        evidence_reference_ids=["review:1"], prior_event_id=prior,
    )


def test_mapping_is_deterministic_and_content_addressed():
    assert _mapping().mapping_id == _mapping().mapping_digest


def test_mapping_requires_distinct_endpoints_and_evidence():
    with pytest.raises(ValueError, match="distinct"):
        build_entity_mapping(
            left_entity_id="same", right_entity_id="same", method="m",
            method_version="1", rationale="r", evidence_reference_ids=["e"],
            created_at="2026-12-27T00:00:00Z",
        )
    with pytest.raises(ValueError, match="at least one"):
        build_entity_mapping(
            left_entity_id="a", right_entity_id="b", method="m",
            method_version="1", rationale="r", evidence_reference_ids=[],
            created_at="2026-12-27T00:00:00Z",
        )


def test_mapping_verification_checks_endpoints_and_evidence_closure():
    mapping = _mapping()
    errors = verify_entity_mapping(mapping, ["entity-A"], [])
    assert "RIGHT_ENTITY_NOT_RESOLVED" in errors
    assert "EVIDENCE_REFERENCE_NOT_RESOLVED" in errors


def test_mapping_verification_detects_tampering():
    mapping = replace(_mapping(), rationale="tampered")
    assert "MAPPING_DIGEST_MISMATCH" in verify_entity_mapping(
        mapping, ["entity-A", "entity-B"], ["source:1"]
    )


def test_candidate_then_acceptance_is_append_only_and_reversible():
    mapping = _mapping()
    candidate = _event(mapping)
    accepted = _event(mapping, MappingState.ACCEPTED, candidate.event_id)
    revoked = _event(mapping, MappingState.REVOKED, accepted.event_id)
    ledger = append_mapping_event([], candidate)
    ledger = append_mapping_event(ledger, accepted)
    ledger = append_mapping_event(ledger, revoked)
    assert ledger[0] == candidate
    assert [item.state for item in ledger] == [
        MappingState.CANDIDATE, MappingState.ACCEPTED, MappingState.REVOKED
    ]
    assert verify_mapping_ledger(ledger).valid


def test_rejected_mapping_is_not_identity_merge():
    mapping = _mapping()
    candidate = _event(mapping)
    rejected = _event(mapping, MappingState.REJECTED, candidate.event_id)
    ledger = append_mapping_event([candidate], rejected)
    assert mapping.left_entity_id == "entity-A"
    assert mapping.right_entity_id == "entity-B"
    assert verify_mapping_ledger(ledger).valid


def test_decision_requires_existing_prior_event_for_same_mapping():
    mapping = _mapping()
    event = _event(mapping, MappingState.ACCEPTED, "f" * 64)
    with pytest.raises(ValueError, match="must exist"):
        append_mapping_event([], event)


def test_duplicate_candidate_is_rejected():
    mapping = _mapping()
    candidate = _event(mapping)
    with pytest.raises(ValueError, match="introduced only once"):
        append_mapping_event([candidate], _event(mapping))


def test_ledger_detects_tampered_event():
    mapping = _mapping()
    candidate = _event(mapping)
    tampered = replace(candidate, rationale="rewritten")
    assert not verify_mapping_ledger([tampered]).valid


def test_confidence_bounds_are_enforced():
    with pytest.raises(ValueError, match="between 0 and 1"):
        build_entity_mapping(
            left_entity_id="a", right_entity_id="b", method="m",
            method_version="1", rationale="r", evidence_reference_ids=["e"],
            created_at="2026-12-27T00:00:00Z", confidence=1.5,
        )

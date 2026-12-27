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
)
from knowledge_graph_invariants import validate_graph_invariants
from knowledge_graph_revisions import build_graph_revision


def _revision(payload=None, parents=()):
    return build_graph_revision(
        graph_id="KG-KGE14",
        graph_schema_version="0.1.0",
        graph_payload=payload or {
            "nodes": [{"node_id": "a"}, {"node_id": "b"}],
            "edges": [{"edge_id": "e1", "source": "a", "target": "b", "relation": "links"}],
        },
        author="fixture",
        created_at="2026-12-27T00:00:00Z",
        parent_revision_ids=parents,
    )


def _event(event_type=TemporalEventType.ASSERTED, supersedes=None):
    locator = EvidenceLocator(
        locator_id="loc-1", source_id="source-1", locator_type="document",
        uri="urn:fixture:source-1"
    )
    assertion = build_semantic_assertion(
        subject="a", predicate="describes", object="b",
        evidence_locators=(locator,), extraction_state=ExtractionState.COMPLETE,
        adjudication_state=AdjudicationState.UNREVIEWED,
        created_at="2026-12-27T00:00:00Z",
    )
    event = build_temporal_assertion_event(
        event_type=event_type, assertion=assertion,
        valid_time_start="2026-12-01T00:00:00Z", valid_time_end=None,
        recorded_at="2026-12-27T00:00:00Z", rationale="synthetic fixture",
        supersedes_assertion_id=supersedes,
    )
    return event, locator


def test_valid_graph_and_temporal_ledger_pass():
    event, locator = _event()
    ledger = append_temporal_event((), event)
    report = validate_graph_invariants(
        _revision(), temporal_ledger=ledger,
        evidence_locators_by_assertion={event.assertion.assertion_id: (locator,)},
    )
    assert report.valid
    assert report.finding_count == 0


def test_duplicate_nodes_and_edges_and_unresolved_endpoints_reported():
    payload = {
        "nodes": [{"node_id": "a"}, {"node_id": "a"}],
        "edges": [
            {"edge_id": "same", "source": "a", "target": "missing", "relation": "r"},
            {"edge_id": "same", "source": "missing", "target": "a", "relation": "r"},
        ],
    }
    report = validate_graph_invariants(_revision(payload))
    codes = {item.code for item in report.findings}
    assert "DUPLICATE_NODE_ID" in codes
    assert "DUPLICATE_EDGE_ID" in codes
    assert "SOURCE_NODE_UNRESOLVED" in codes
    assert "TARGET_NODE_UNRESOLVED" in codes


def test_invalid_revision_digest_is_reported():
    revision = replace(_revision(), revision_digest="0" * 64, revision_id="0" * 64)
    report = validate_graph_invariants(revision)
    assert not report.valid
    assert "REVISION_DIGEST_MISMATCH" in {item.code for item in report.findings}


def test_parent_closure_is_checked_only_against_explicit_inventory():
    parent = _revision()
    child = _revision(parents=(parent.revision_id,))
    assert validate_graph_invariants(
        child, known_parent_revision_ids=(parent.revision_id,)
    ).valid
    report = validate_graph_invariants(child, known_parent_revision_ids=())
    assert "PARENT_REVISION_UNRESOLVED" in {item.code for item in report.findings}


def test_temporal_ledger_errors_are_surfaced_without_rewriting_events():
    event, _ = _event()
    altered = replace(event, event_digest="0" * 64, event_id="0" * 64)
    report = validate_graph_invariants(_revision(), temporal_ledger=(altered,))
    assert "EVENT_DIGEST_MISMATCH" in {item.code for item in report.findings}


def test_assertion_locator_closure_is_optional_and_explicit():
    event, locator = _event()
    ledger = append_temporal_event((), event)
    missing = validate_graph_invariants(
        _revision(), temporal_ledger=ledger, evidence_locators_by_assertion={}
    )
    assert "ASSERTION_LOCATORS_NOT_SUPPLIED" in {item.code for item in missing.findings}
    valid = validate_graph_invariants(
        _revision(), temporal_ledger=ledger,
        evidence_locators_by_assertion={event.assertion.assertion_id: (locator,)},
    )
    assert valid.valid


def test_findings_are_deterministically_ordered():
    payload = {
        "nodes": [{"node_id": "a"}, {"node_id": "a"}],
        "edges": [{"edge_id": "e", "source": "x", "target": "y", "relation": "r"}],
    }
    first = validate_graph_invariants(_revision(payload))
    second = validate_graph_invariants(_revision(payload))
    assert first.findings == second.findings


def test_rejects_non_revision_input():
    with pytest.raises(TypeError, match="GraphRevision"):
        validate_graph_invariants("not a revision")

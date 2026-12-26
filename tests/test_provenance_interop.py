import pytest

from knowledge_graph_assertions import (
    AdjudicationState,
    EvidenceLocator,
    ExtractionState,
    TemporalEventType,
    build_semantic_assertion,
    build_temporal_assertion_event,
)
from provenance_interop import (
    export_assertion_ledger_jsonld,
    export_provenance_jsonld,
    jsonld_digest,
)
from semantic_provenance import build_provenance_record


def _locator(locator_id="loc-1"):
    return EvidenceLocator(
        locator_id=locator_id,
        source_id="SRC-001",
        locator_type="document-fragment",
        uri="https://example.org/paper",
        fragment="section-2",
        content_digest="a" * 64,
    )


def _event(value="reported", locator=None, event_type=TemporalEventType.ASSERTED,
           supersedes=None):
    assertion = build_semantic_assertion(
        subject={"entity_id": "E-1"},
        predicate="has_status",
        object=value,
        evidence_locators=[locator or _locator()],
        extraction_state=ExtractionState.COMPLETE,
        adjudication_state=AdjudicationState.UNREVIEWED,
        created_at="2026-12-27T00:00:00Z",
    )
    event = build_temporal_assertion_event(
        event_type=event_type,
        assertion=assertion,
        valid_time_start="2026-01-01T00:00:00Z",
        valid_time_end=None,
        recorded_at="2026-12-27T00:00:00Z",
        rationale="Synthetic PROV-O interoperability fixture.",
        supersedes_assertion_id=supersedes,
    )
    return assertion, event


def test_provenance_records_export_to_prov_o_activity_and_entities():
    first = build_provenance_record(
        record_id="PR-1",
        activity="extract",
        input_value={"raw": 1},
        output_value={"normalized": 1},
        agent="extractor-v1",
    )
    second = build_provenance_record(
        record_id="PR-2",
        activity="validate",
        input_value={"normalized": 1},
        output_value={"valid": True},
        agent="validator-v1",
        previous_record=first,
    )
    document = export_provenance_jsonld([first, second])
    graph = {node["@id"]: node for node in document["@graph"]}
    activity = graph[f"urn:lens:activity:{second.record_digest}"]
    assert activity["@type"] == ["prov:Activity"]
    assert activity["wasInformedBy"] == [f"urn:lens:activity:{first.record_digest}"]
    assert activity["used"] == [f"urn:sha256:{second.input_digest}"]
    assert activity["generated"] == [f"urn:sha256:{second.output_digest}"]


def test_provenance_export_is_deterministic():
    record = build_provenance_record(
        record_id="PR-1",
        activity="extract",
        input_value={"raw": 1},
        output_value={"normalized": 1},
        agent="extractor-v1",
    )
    first = export_provenance_jsonld([record])
    second = export_provenance_jsonld([record])
    assert first == second
    assert jsonld_digest(first) == jsonld_digest(second)


def test_provenance_export_rejects_tampered_record():
    record = build_provenance_record(
        record_id="PR-1",
        activity="extract",
        input_value={"raw": 1},
        output_value={"normalized": 1},
        agent="extractor-v1",
    )
    from dataclasses import replace

    with pytest.raises(ValueError, match="invalid provenance record digest"):
        export_provenance_jsonld([replace(record, activity="tampered")])


def test_assertion_ledger_export_maps_sources_and_lifecycle_to_prov_o():
    assertion, event = _event()
    document = export_assertion_ledger_jsonld([event], [_locator()])
    graph = {node["@id"]: node for node in document["@graph"]}
    assertion_node = graph[f"urn:lens:assertion:{assertion.assertion_id}"]
    event_node = graph[f"urn:lens:assertion-event:{event.event_id}"]
    locator_node = graph["urn:lens:locator:loc-1"]
    assert assertion_node["@type"] == ["prov:Entity"]
    assert assertion_node["hadPrimarySource"] == ["urn:lens:locator:loc-1"]
    assert event_node["@type"] == ["prov:Activity"]
    assert event_node["generated"] == [f"urn:lens:assertion:{assertion.assertion_id}"]
    assert event_node["lens:validTimeStart"]["@value"] == "2026-01-01T00:00:00Z"
    assert locator_node["atLocation"] == ["https://example.org/paper"]
    assert locator_node["hadPrimarySource"] == ["urn:lens:source:SRC-001"]


def test_assertion_ledger_export_requires_resolved_evidence_locators():
    _, event = _event()
    with pytest.raises(ValueError, match="unresolved evidence locator IDs"):
        export_assertion_ledger_jsonld([event], [])


def test_assertion_ledger_export_merges_shared_source_entities():
    _, first = _event(locator=_locator("loc-1"))
    _, second = _event(
        value="confirmed",
        locator=_locator("loc-2"),
        event_type=TemporalEventType.ASSERTED,
    )
    document = export_assertion_ledger_jsonld([first, second], [_locator("loc-1"), _locator("loc-2")])
    source_nodes = [
        node for node in document["@graph"] if node["@id"] == "urn:lens:source:SRC-001"
    ]
    assert len(source_nodes) == 1


def test_assertion_ledger_export_rejects_duplicate_assertion_introduction():
    _, event = _event()
    with pytest.raises(ValueError, match="introduced once"):
        export_assertion_ledger_jsonld([event, event], [_locator()])


def test_assertion_ledger_export_rejects_tampered_event():
    from dataclasses import replace

    _, event = _event()
    tampered = replace(event, rationale="rewritten")
    with pytest.raises(ValueError, match="invalid temporal assertion ledger"):
        export_assertion_ledger_jsonld([tampered], [_locator()])


def test_assertion_ledger_export_rejects_tampered_assertion():
    from dataclasses import replace

    assertion, event = _event()
    tampered_assertion = replace(assertion, object="rewritten")
    tampered_event = replace(event, assertion=tampered_assertion)
    with pytest.raises(ValueError, match="invalid semantic assertion"):
        export_assertion_ledger_jsonld([tampered_event], [_locator()])

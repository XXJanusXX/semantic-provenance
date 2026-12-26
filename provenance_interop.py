"""Deterministic PROV-O / JSON-LD interoperability exports for LENS records.

The export is a representation adapter. It does not validate scientific claims,
evidence sufficiency, trust, authorization, or research evidence admission.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import Any
from urllib.parse import quote

from knowledge_graph_assertions import (
    EvidenceLocator,
    TemporalAssertionEvent,
    verify_semantic_assertion,
    verify_temporal_ledger,
)
from semantic_provenance import ProvenanceRecord, canonical_bytes, sha256_digest

PROV = "http://www.w3.org/ns/prov#"
LENS = "https://w3id.org/lens/vocab#"
XSD = "http://www.w3.org/2001/XMLSchema#"

JSONLD_CONTEXT: dict[str, Any] = {
    "prov": PROV,
    "lens": LENS,
    "xsd": XSD,
    "id": "@id",
    "type": "@type",
    "used": {"@id": "prov:used", "@type": "@id"},
    "wasGeneratedBy": {"@id": "prov:wasGeneratedBy", "@type": "@id"},
    "wasDerivedFrom": {"@id": "prov:wasDerivedFrom", "@type": "@id"},
    "wasAssociatedWith": {"@id": "prov:wasAssociatedWith", "@type": "@id"},
    "wasInformedBy": {"@id": "prov:wasInformedBy", "@type": "@id"},
    "hadPrimarySource": {"@id": "prov:hadPrimarySource", "@type": "@id"},
    "generated": {"@id": "prov:generated", "@type": "@id"},
    "atLocation": {"@id": "prov:atLocation", "@type": "@id"},
    "startedAtTime": {"@id": "prov:startedAtTime", "@type": "xsd:dateTime"},
    "endedAtTime": {"@id": "prov:endedAtTime", "@type": "xsd:dateTime"},
    "generatedAtTime": {"@id": "prov:generatedAtTime", "@type": "xsd:dateTime"},
}


def _resource(kind: str, identifier: str) -> str:
    return f"urn:lens:{kind}:{quote(identifier, safe='')}"


def _digest_resource(digest: str) -> str:
    return f"urn:sha256:{digest}"


def _literal(value: Any) -> dict[str, Any]:
    """Represent an arbitrary JSON value as a JSON-LD value object."""
    return {"@value": value}


def _sorted_unique(values: Iterable[str]) -> list[str]:
    return sorted(set(values))


def export_provenance_jsonld(
    records: Sequence[ProvenanceRecord],
) -> dict[str, Any]:
    """Export LENS provenance records as a deterministic PROV-O JSON-LD graph.

    A provenance record is represented as a prov:Activity; its input/output
    digests are represented as prov:Entity resources. The activity's agent and
    predecessor activity are represented using PROV-O relations.
    """
    nodes: list[dict[str, Any]] = []
    for record in records:
        if sha256_digest(record.payload()) != record.record_digest:
            raise ValueError(f"invalid provenance record digest: {record.record_id}")
        activity_id = _resource("activity", record.record_digest)
        input_id = _digest_resource(record.input_digest)
        output_id = _digest_resource(record.output_digest)
        agent_id = _resource("agent", record.agent)
        nodes.extend(
            [
                {
                    "@id": input_id,
                    "@type": ["prov:Entity"],
                    "prov:label": _literal("Content identified by SHA-256 digest"),
                },
                {
                    "@id": output_id,
                    "@type": ["prov:Entity"],
                    "prov:label": _literal("Content identified by SHA-256 digest"),
                    "wasGeneratedBy": [activity_id],
                },
                {
                    "@id": agent_id,
                    "@type": ["prov:Agent"],
                    "prov:label": _literal(record.agent),
                },
                {
                    "@id": activity_id,
                    "@type": ["prov:Activity"],
                    "prov:label": _literal(record.activity),
                    "prov:startedAtTime": {
                        "@value": record.created_at,
                        "@type": "xsd:dateTime",
                    },
                    "used": [input_id],
                    "generated": [output_id],
                    "wasAssociatedWith": [agent_id],
                    "lens:recordId": _literal(record.record_id),
                    "lens:recordDigest": _literal(record.record_digest),
                    "lens:metadata": _literal(record.metadata),
                },
            ]
        )
        if record.previous_record_digest:
            nodes[-1]["wasInformedBy"] = [
                _resource("activity", record.previous_record_digest)
            ]
    return _document(nodes)


def export_assertion_ledger_jsonld(
    events: Sequence[TemporalAssertionEvent],
    evidence_locators: Sequence[EvidenceLocator],
) -> dict[str, Any]:
    """Export assertion lifecycle and source locators using PROV-O plus LENS terms.

    Valid time and extraction/adjudication states are LENS domain properties;
    recorded time and derivation relations use PROV-O. Export does not infer
    which assertion is true, current, preferred, admissible, or authorized.
    """
    locator_by_id = {item.locator_id: item for item in evidence_locators}
    if len(locator_by_id) != len(evidence_locators):
        raise ValueError("evidence locator IDs must be unique")
    assertion_ids = [event.assertion.assertion_id for event in events]
    if len(assertion_ids) != len(set(assertion_ids)):
        raise ValueError("each assertion must be introduced once in an exported ledger")
    ledger_report = verify_temporal_ledger(events)
    if not ledger_report.valid:
        raise ValueError(f"invalid temporal assertion ledger: {ledger_report.errors}")
    nodes: list[dict[str, Any]] = []
    referenced = {
        locator_id
        for event in events
        for locator_id in event.assertion.evidence_locator_ids
    }
    missing = sorted(referenced - set(locator_by_id))
    if missing:
        raise ValueError(f"unresolved evidence locator IDs: {missing}")

    for locator_id in sorted(referenced):
        locator = locator_by_id[locator_id]
        locator_uri = _resource("locator", locator.locator_id)
        source_uri = _resource("source", locator.source_id)
        locator_node: dict[str, Any] = {
            "@id": locator_uri,
            "@type": ["prov:Entity"],
            "prov:label": _literal(locator.locator_type),
            "atLocation": [locator.uri],
            "lens:locatorId": _literal(locator.locator_id),
            "lens:sourceId": _literal(locator.source_id),
        }
        if locator.fragment is not None:
            locator_node["lens:fragment"] = _literal(locator.fragment)
        if locator.content_digest is not None:
            locator_node["lens:contentDigest"] = _literal(locator.content_digest)
        locator_node["hadPrimarySource"] = [source_uri]
        nodes.extend(
            [
                {
                    "@id": source_uri,
                    "@type": ["prov:Entity"],
                    "prov:label": _literal(locator.source_id),
                },
                locator_node,
            ]
        )

    assertion_ids: set[str] = set()
    for event in events:
        assertion = event.assertion
        assertion_locators = [
            locator_by_id[locator_id]
            for locator_id in assertion.evidence_locator_ids
            if locator_id in locator_by_id
        ]
        assertion_errors = verify_semantic_assertion(assertion, assertion_locators)
        if assertion_errors:
            raise ValueError(
                f"invalid semantic assertion {assertion.assertion_id}: {assertion_errors}"
            )
        assertion_uri = _resource("assertion", assertion.assertion_id)
        event_uri = _resource("assertion-event", event.event_id)
        if assertion.assertion_id in assertion_ids:
            raise ValueError("each assertion must be introduced once in an exported ledger")
        assertion_ids.add(assertion.assertion_id)
        source_refs = [
            _resource("locator", locator_id)
            for locator_id in assertion.evidence_locator_ids
        ]
        nodes.extend(
            [
                {
                    "@id": assertion_uri,
                    "@type": ["prov:Entity"],
                    "lens:assertionId": _literal(assertion.assertion_id),
                    "lens:subject": _literal(assertion.subject),
                    "lens:predicate": _literal(assertion.predicate),
                    "lens:object": _literal(assertion.object),
                    "lens:extractionState": _literal(assertion.extraction_state.value),
                    "lens:adjudicationState": _literal(assertion.adjudication_state.value),
                    "lens:qualifiers": _literal(dict(assertion.qualifiers)),
                    "wasDerivedFrom": _sorted_unique(source_refs),
                    "hadPrimarySource": _sorted_unique(source_refs),
                },
                {
                    "@id": event_uri,
                    "@type": ["prov:Activity"],
                    "prov:label": _literal(event.event_type.value),
                    "startedAtTime": {
                        "@value": event.recorded_at,
                        "@type": "xsd:dateTime",
                    },
                    "generated": [assertion_uri],
                    "lens:eventId": _literal(event.event_id),
                    "lens:eventType": _literal(event.event_type.value),
                    "lens:validTimeStart": {
                        "@value": event.valid_time_start,
                        "@type": "xsd:dateTime",
                    },
                    "lens:rationale": _literal(event.rationale),
                },
            ]
        )
        if event.valid_time_end is not None:
            nodes[-1]["lens:validTimeEnd"] = {
                "@value": event.valid_time_end,
                "@type": "xsd:dateTime",
            }
        if event.supersedes_assertion_id is not None:
            nodes[-1]["lens:supersedesAssertion"] = [
                _resource("assertion", event.supersedes_assertion_id)
            ]
    return _document(nodes)


def _document(nodes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Sort nodes by IRI and return a stable JSON-LD document."""
    ordered = sorted((dict(node) for node in nodes), key=lambda node: node["@id"])
    identifiers = [node["@id"] for node in ordered]
    if len(identifiers) != len(set(identifiers)):
        # Identical source resources may be referenced by several locators.
        merged: dict[str, dict[str, Any]] = {}
        for node in ordered:
            current = merged.setdefault(node["@id"], {})
            for key, value in node.items():
                if key == "@id":
                    current[key] = value
                elif key not in current:
                    current[key] = value
                elif current[key] != value:
                    raise ValueError(f"conflicting JSON-LD descriptions for {node['@id']} ({key})")
        ordered = [merged[key] for key in sorted(merged)]
    document = {"@context": JSONLD_CONTEXT, "@graph": ordered}
    # Ensure all exported values are in the repository's supported canonical JSON profile.
    canonical_bytes(document)
    return document


def jsonld_digest(document: Mapping[str, Any]) -> str:
    """Return a deterministic digest of the exported JSON-LD document."""
    return sha256_digest(document)


__all__ = [
    "JSONLD_CONTEXT",
    "export_assertion_ledger_jsonld",
    "export_provenance_jsonld",
    "jsonld_digest",
]

"""Engineering-only temporal and structural graph invariant checks (KGE-14).

This module composes existing LENS revision and temporal-ledger validators.
It does not define scientific invariants, infer truth, authorize experiments,
or determine evidence sufficiency/admission.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from knowledge_graph_assertions import (
    EvidenceLocator,
    TemporalAssertionEvent,
    verify_semantic_assertion,
    verify_temporal_ledger,
)
from knowledge_graph_revisions import GraphRevision, verify_graph_revision


@dataclass(frozen=True, slots=True)
class InvariantFinding:
    invariant_id: str
    code: str
    location: str
    message: str


@dataclass(frozen=True, slots=True)
class GraphInvariantReport:
    graph_id: str
    revision_id: str
    findings: tuple[InvariantFinding, ...]

    @property
    def valid(self) -> bool:
        return not self.findings

    @property
    def finding_count(self) -> int:
        return len(self.findings)


def _structural_findings(revision: GraphRevision) -> list[InvariantFinding]:
    findings: list[InvariantFinding] = []
    payload = revision.graph_payload
    raw_nodes, raw_edges = payload.get("nodes", []), payload.get("edges", [])
    if not isinstance(raw_nodes, list):
        return [InvariantFinding(
            "KGE14-GRAPH-NODES", "NODES_NOT_ARRAY", "nodes",
            "Graph nodes must be an array."
        )]
    if not isinstance(raw_edges, list):
        return [InvariantFinding(
            "KGE14-GRAPH-EDGES", "EDGES_NOT_ARRAY", "edges",
            "Graph edges must be an array."
        )]

    node_ids: set[str] = set()
    for index, node in enumerate(raw_nodes):
        if not isinstance(node, Mapping):
            findings.append(InvariantFinding(
                "KGE14-GRAPH-NODES", "NODE_NOT_OBJECT", f"nodes[{index}]",
                "Every graph node must be an object."
            ))
            continue
        identifier = node.get("node_id", node.get("id"))
        if not isinstance(identifier, str) or not identifier.strip():
            findings.append(InvariantFinding(
                "KGE14-GRAPH-NODES", "NODE_ID_REQUIRED", f"nodes[{index}]",
                "Every graph node requires a non-empty node_id or id."
            ))
            continue
        if identifier in node_ids:
            findings.append(InvariantFinding(
                "KGE14-GRAPH-NODES", "DUPLICATE_NODE_ID", f"nodes[{index}]",
                f"Duplicate node identifier: {identifier}."
            ))
        node_ids.add(identifier)

    edge_ids: set[str] = set()
    for index, edge in enumerate(raw_edges):
        location = f"edges[{index}]"
        if not isinstance(edge, Mapping):
            findings.append(InvariantFinding(
                "KGE14-GRAPH-EDGES", "EDGE_NOT_OBJECT", location,
                "Every graph edge must be an object."
            ))
            continue
        source, target, relation = edge.get("source"), edge.get("target"), edge.get("relation")
        if not all(isinstance(value, str) and value.strip() for value in (source, target, relation)):
            findings.append(InvariantFinding(
                "KGE14-GRAPH-EDGES", "EDGE_FIELDS_REQUIRED", location,
                "Every edge requires non-empty source, target and relation values."
            ))
        else:
            if source not in node_ids and not any(
                isinstance(item, Mapping)
                and item.get("node_id", item.get("id")) == source
                for item in raw_nodes
            ):
                findings.append(InvariantFinding(
                    "KGE14-GRAPH-EDGES", "SOURCE_NODE_UNRESOLVED", location,
                    f"Edge source node is not present: {source}."
                ))
            if target not in node_ids and not any(
                isinstance(item, Mapping)
                and item.get("node_id", item.get("id")) == target
                for item in raw_nodes
            ):
                findings.append(InvariantFinding(
                    "KGE14-GRAPH-EDGES", "TARGET_NODE_UNRESOLVED", location,
                    f"Edge target node is not present: {target}."
                ))
        identifier = edge.get("edge_id")
        if identifier is not None:
            if not isinstance(identifier, str) or not identifier.strip():
                findings.append(InvariantFinding(
                    "KGE14-GRAPH-EDGES", "EDGE_ID_INVALID", location,
                    "Explicit edge_id must be non-empty text."
                ))
            elif identifier in edge_ids:
                findings.append(InvariantFinding(
                    "KGE14-GRAPH-EDGES", "DUPLICATE_EDGE_ID", location,
                    f"Duplicate edge identifier: {identifier}."
                ))
            else:
                edge_ids.add(identifier)
    return findings


def validate_graph_invariants(
    revision: GraphRevision,
    *,
    temporal_ledger: Sequence[TemporalAssertionEvent] = (),
    evidence_locators_by_assertion: Mapping[str, Sequence[EvidenceLocator]] | None = None,
    known_parent_revision_ids: Iterable[str] | None = None,
) -> GraphInvariantReport:
    """Evaluate deterministic structural and temporal integrity checks.

    Optional parent closure checks only whether declared parent digests are in
    the caller-supplied inventory. Optional locator mapping enables assertion
    digest and locator-closure checks. Neither option assesses source quality,
    claim truth, evidence sufficiency, independent review, or authorization.
    """
    if not isinstance(revision, GraphRevision):
        raise TypeError("revision must be a GraphRevision")
    findings: list[InvariantFinding] = []
    revision_report = verify_graph_revision(revision)
    for error in revision_report.errors:
        findings.append(InvariantFinding(
            "KGE14-REVISION-INTEGRITY", error, "revision",
            "Graph revision failed its existing content-address verification."
        ))
    findings.extend(_structural_findings(revision))

    if known_parent_revision_ids is not None:
        known = set(known_parent_revision_ids)
        for parent in revision.parent_revision_ids:
            if parent not in known:
                findings.append(InvariantFinding(
                    "KGE14-REVISION-PARENT-CLOSURE", "PARENT_REVISION_UNRESOLVED",
                    "parent_revision_ids",
                    f"Declared parent revision is absent from supplied inventory: {parent}."
                ))

    temporal_report = verify_temporal_ledger(temporal_ledger)
    for error in temporal_report.errors:
        findings.append(InvariantFinding(
            "KGE14-TEMPORAL-LEDGER", error.split(":", 1)[0], "temporal_ledger",
            "Temporal assertion ledger failed its existing append-only integrity checks."
        ))

    if evidence_locators_by_assertion is not None:
        for index, event in enumerate(temporal_ledger):
            assertion = event.assertion
            locators = evidence_locators_by_assertion.get(assertion.assertion_id)
            if locators is None:
                findings.append(InvariantFinding(
                    "KGE14-ASSERTION-LOCATOR-CLOSURE", "ASSERTION_LOCATORS_NOT_SUPPLIED",
                    f"temporal_ledger[{index}]",
                    "No locator inventory was supplied for this assertion."
                ))
                continue
            for error in verify_semantic_assertion(assertion, locators):
                findings.append(InvariantFinding(
                    "KGE14-ASSERTION-LOCATOR-CLOSURE", error,
                    f"temporal_ledger[{index}]",
                    "Assertion digest or evidence-locator reference closure check failed."
                ))

    ordered = tuple(sorted(
        findings, key=lambda item: (item.invariant_id, item.location, item.code, item.message)
    ))
    return GraphInvariantReport(revision.graph_id, revision.revision_id, ordered)


__all__ = [
    "GraphInvariantReport",
    "InvariantFinding",
    "validate_graph_invariants",
]

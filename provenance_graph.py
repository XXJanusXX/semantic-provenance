"""Hash-addressed provenance DAGs and signed evidence bundles."""
from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import asdict, dataclass

from semantic_provenance import ProvenanceRecord, sha256_digest
from semantic_provenance_crypto import (
    SignatureEnvelope,
    SignatureVerification,
    verify_provenance_signature,
)


@dataclass(frozen=True, slots=True)
class ProvenanceGraphNode:
    record_id: str
    record_digest: str
    parent_digests: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class GraphValidationReport:
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


@dataclass(frozen=True, slots=True)
class EvidenceItem:
    record: ProvenanceRecord
    parent_digests: tuple[str, ...]
    envelope: SignatureEnvelope
    public_key_pem: bytes


@dataclass(frozen=True, slots=True)
class SignedEvidenceBundle:
    schema_version: str
    bundle_id: str
    nodes: tuple[ProvenanceGraphNode, ...]
    evidence: tuple[EvidenceItem, ...]
    bundle_digest: str


@dataclass(frozen=True, slots=True)
class EvidenceBundleVerification:
    valid: bool
    graph_report: GraphValidationReport
    signatures: tuple[SignatureVerification, ...]
    bundle_digest_valid: bool


def build_graph_node(
    record: ProvenanceRecord,
    *,
    parent_digests: Iterable[str] | None = None,
) -> ProvenanceGraphNode:
    """Build graph edges only from parent digests committed by the signed record."""
    if sha256_digest(record.payload()) != record.record_digest:
        raise ValueError("record digest is invalid")
    declared_parents: set[str] = set()
    if record.previous_record_digest:
        declared_parents.add(record.previous_record_digest)
    metadata_parents = record.metadata.get("parent_digests", [])
    if not isinstance(metadata_parents, list) or not all(
        isinstance(item, str) and re.fullmatch(r"[0-9a-f]{64}", item)
        for item in metadata_parents
    ):
        raise ValueError("metadata parent_digests must be SHA-256 digest strings")
    declared_parents.update(metadata_parents)
    parents = tuple(
        sorted(set(parent_digests) if parent_digests is not None else declared_parents)
    )
    if set(parents) != declared_parents:
        raise ValueError("graph parents must match the signed provenance payload")
    if record.record_digest in parents:
        raise ValueError("a provenance node cannot be its own parent")
    return ProvenanceGraphNode(record.record_id, record.record_digest, parents)


def validate_provenance_graph(
    nodes: Iterable[ProvenanceGraphNode],
) -> GraphValidationReport:
    """Validate unique nodes, complete parent references and acyclic topology."""
    ordered = tuple(nodes)
    errors: list[str] = []
    by_digest: dict[str, ProvenanceGraphNode] = {}
    record_ids: set[str] = set()
    for node in ordered:
        if not node.record_id.strip():
            errors.append("record ID must be non-empty")
        if not re.fullmatch(r"[0-9a-f]{64}", node.record_digest):
            errors.append(f"invalid record digest: {node.record_digest}")
        if node.record_digest in by_digest:
            errors.append(f"duplicate record digest: {node.record_digest}")
        by_digest[node.record_digest] = node
        if node.record_id in record_ids:
            errors.append(f"duplicate record ID: {node.record_id}")
        record_ids.add(node.record_id)
    for node in ordered:
        for parent in node.parent_digests:
            if not re.fullmatch(r"[0-9a-f]{64}", parent):
                errors.append(f"invalid parent digest: {parent}")
            if parent not in by_digest:
                errors.append(f"missing parent digest {parent} for {node.record_id}")
            if parent == node.record_digest:
                errors.append(f"self-cycle at {node.record_id}")

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(digest: str) -> None:
        if digest in visiting:
            errors.append(f"cycle detected at digest {digest}")
            return
        if digest in visited or digest not in by_digest:
            return
        visiting.add(digest)
        for parent in by_digest[digest].parent_digests:
            visit(parent)
        visiting.remove(digest)
        visited.add(digest)

    for digest in by_digest:
        visit(digest)
    return GraphValidationReport(tuple(dict.fromkeys(errors)))


def _bundle_payload(
    bundle_id: str,
    nodes: tuple[ProvenanceGraphNode, ...],
    evidence: tuple[EvidenceItem, ...],
) -> dict[str, object]:
    return {
        "schema_version": "0.1.0",
        "bundle_id": bundle_id,
        "nodes": [
            {
                "record_id": node.record_id,
                "record_digest": node.record_digest,
                "parent_digests": list(node.parent_digests),
            }
            for node in nodes
        ],
        "evidence": [
            {
                "record_id": item.record.record_id,
                "record_digest": item.record.record_digest,
                "parent_digests": list(item.parent_digests),
                "envelope": asdict(item.envelope),
                "public_key_sha256": sha256_digest(item.public_key_pem.hex()),
            }
            for item in evidence
        ],
    }


def build_signed_evidence_bundle(
    bundle_id: str,
    evidence: Iterable[EvidenceItem],
) -> SignedEvidenceBundle:
    if not isinstance(bundle_id, str) or not bundle_id.strip():
        raise ValueError("bundle_id must be non-empty")
    items = tuple(sorted(evidence, key=lambda item: item.record.record_digest))
    if not items:
        raise ValueError("evidence bundle must contain at least one item")
    nodes = tuple(
        sorted(
            (
                build_graph_node(item.record, parent_digests=item.parent_digests)
                for item in items
            ),
            key=lambda node: node.record_digest,
        )
    )
    graph_report = validate_provenance_graph(nodes)
    if not graph_report.valid:
        raise ValueError(f"invalid provenance graph: {graph_report.errors}")
    payload = _bundle_payload(bundle_id, nodes, items)
    return SignedEvidenceBundle(
        "0.1.0", bundle_id, nodes, items, sha256_digest(payload)
    )


def verify_signed_evidence_bundle(
    bundle: SignedEvidenceBundle,
    *,
    trusted_keys: dict[str, str] | None = None,
    require_trusted: bool = True,
) -> EvidenceBundleVerification:
    graph_report = validate_provenance_graph(bundle.nodes)
    payload = _bundle_payload(bundle.bundle_id, bundle.nodes, bundle.evidence)
    digest_valid = (
        bundle.schema_version == "0.1.0"
        and sha256_digest(payload) == bundle.bundle_digest
    )
    signatures = tuple(
        verify_provenance_signature(
            item.record,
            item.envelope,
            public_key_pem=item.public_key_pem,
            trusted_keys=trusted_keys,
        )
        for item in bundle.evidence
    )
    signature_valid = all(
        result.status.value == "VALID_TRUSTED" if require_trusted else result.valid
        for result in signatures
    )
    evidence_digests = {item.record.record_digest for item in bundle.evidence}
    graph_digests = {node.record_digest for node in bundle.nodes}
    evidence_ids = [item.record.record_id for item in bundle.evidence]
    graph_ids = [node.record_id for node in bundle.nodes]
    inventory_unique = (
        len(evidence_digests) == len(bundle.evidence)
        and len(graph_digests) == len(bundle.nodes)
        and len(evidence_ids) == len(set(evidence_ids))
        and len(graph_ids) == len(set(graph_ids))
    )
    try:
        expected_nodes = tuple(
            sorted(
                (
                    build_graph_node(item.record, parent_digests=item.parent_digests)
                    for item in bundle.evidence
                ),
                key=lambda node: node.record_digest,
            )
        )
    except ValueError:
        expected_nodes = ()
    inventory_matches = (
        bool(bundle.nodes)
        and bool(bundle.evidence)
        and inventory_unique
        and evidence_digests == graph_digests
        and expected_nodes == bundle.nodes
        and len(bundle.evidence) == len(bundle.nodes)
    )
    valid = graph_report.valid and digest_valid and signature_valid and inventory_matches
    return EvidenceBundleVerification(valid, graph_report, signatures, digest_valid)


__all__ = [
    "EvidenceBundleVerification",
    "EvidenceItem",
    "GraphValidationReport",
    "ProvenanceGraphNode",
    "SignedEvidenceBundle",
    "build_graph_node",
    "build_signed_evidence_bundle",
    "validate_provenance_graph",
    "verify_signed_evidence_bundle",
]

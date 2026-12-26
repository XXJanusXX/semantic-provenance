"""Content-addressed knowledge-graph revisions and semantic diffs.

Graph revisions use the explicit RFC 8785/JCS adapter. Optional signatures
reuse LENS ProvenanceRecord and Ed25519 contracts; this module creates no
independent cryptographic or trust-store implementation.
"""
from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from canonicalization import jcs_canonical_bytes, jcs_sha256_digest
from semantic_provenance import ProvenanceRecord, build_provenance_record, sha256_digest
from semantic_provenance_crypto import (
    SignatureEnvelope,
    SignatureVerification,
    sign_provenance_record,
    verify_provenance_signature,
)


@dataclass(frozen=True, slots=True)
class GraphRevision:
    """Immutable-by-contract snapshot envelope for one graph interpretation."""

    schema_version: str
    revision_id: str
    graph_id: str
    graph_schema_version: str
    parent_revision_ids: tuple[str, ...]
    created_at: str
    author: str
    graph_payload: dict[str, Any]
    graph_digest: str
    revision_digest: str

    def payload(self) -> dict[str, Any]:
        """Return the canonical revision payload, excluding derived identifiers."""
        return {
            "schema_version": self.schema_version,
            "graph_id": self.graph_id,
            "graph_schema_version": self.graph_schema_version,
            "parent_revision_ids": list(self.parent_revision_ids),
            "created_at": self.created_at,
            "author": self.author,
            "graph_digest": self.graph_digest,
        }

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-compatible envelope including both derived digests."""
        return {
            **self.payload(),
            "revision_id": self.revision_id,
            "graph_payload": self.graph_payload,
            "revision_digest": self.revision_digest,
        }


@dataclass(frozen=True, slots=True)
class GraphRevisionVerification:
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


@dataclass(frozen=True, slots=True)
class GraphRevisionDiff:
    graph_id: str
    base_revision_id: str
    target_revision_id: str
    added_node_ids: tuple[str, ...]
    removed_node_ids: tuple[str, ...]
    changed_node_ids: tuple[str, ...]
    added_edge_ids: tuple[str, ...]
    removed_edge_ids: tuple[str, ...]
    changed_edge_ids: tuple[str, ...]
    changed_graph_fields: tuple[str, ...]

    @property
    def is_empty(self) -> bool:
        return not any(
            (
                self.added_node_ids,
                self.removed_node_ids,
                self.changed_node_ids,
                self.added_edge_ids,
                self.removed_edge_ids,
                self.changed_edge_ids,
                self.changed_graph_fields,
            )
        )


@dataclass(frozen=True, slots=True)
class SignedGraphRevision:
    revision: GraphRevision
    provenance_record: ProvenanceRecord
    signature: SignatureEnvelope
    public_key_pem: bytes


@dataclass(frozen=True, slots=True)
class SignedGraphRevisionVerification:
    revision_verification: GraphRevisionVerification
    provenance_binding_valid: bool
    signature_verification: SignatureVerification
    trusted_required: bool

    @property
    def valid(self) -> bool:
        signature_ok = (
            self.signature_verification.trusted
            if self.trusted_required
            else self.signature_verification.valid
        )
        return (
            self.revision_verification.valid
            and self.provenance_binding_valid
            and signature_ok
        )


def _required_text(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value


def _utc_timestamp(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("created_at must be an ISO 8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("created_at must be an ISO 8601 timestamp") from exc
    if parsed.tzinfo is None:
        raise ValueError("created_at must include a timezone")
    return parsed.astimezone(UTC).isoformat().replace("+00:00", "Z")


def _canonical_graph_payload(value: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise TypeError("graph_payload must be a mapping")
    try:
        canonical = jcs_canonical_bytes(dict(value))
        decoded = json.loads(canonical)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"graph_payload is not valid JCS-compatible JSON: {exc}") from exc
    if not isinstance(decoded, dict):
        raise ValueError("graph_payload must canonicalize to a JSON object")
    return decoded


def build_graph_revision(
    *,
    graph_id: str,
    graph_schema_version: str,
    graph_payload: Mapping[str, Any],
    author: str,
    created_at: str,
    parent_revision_ids: tuple[str, ...] = (),
) -> GraphRevision:
    """Create a deterministic content-addressed graph revision.

    Parent identifiers are prior revision digests. Parent ordering is normalized
    because the parent set expresses DAG ancestry, not display order.
    """
    graph_id = _required_text(graph_id, "graph_id")
    graph_schema_version = _required_text(graph_schema_version, "graph_schema_version")
    author = _required_text(author, "author")
    timestamp = _utc_timestamp(created_at)
    if not isinstance(parent_revision_ids, tuple):
        raise TypeError("parent_revision_ids must be a tuple")
    parents = tuple(sorted(parent_revision_ids))
    if len(parents) != len(set(parents)):
        raise ValueError("parent_revision_ids must be unique")
    for parent in parents:
        if not isinstance(parent, str) or len(parent) != 64 or any(
            char not in "0123456789abcdef" for char in parent
        ):
            raise ValueError("parent revision IDs must be lowercase SHA-256 digests")

    payload = _canonical_graph_payload(graph_payload)
    graph_digest = jcs_sha256_digest(payload)
    revision_payload = {
        "schema_version": "0.1.0",
        "graph_id": graph_id,
        "graph_schema_version": graph_schema_version,
        "parent_revision_ids": list(parents),
        "created_at": timestamp,
        "author": author,
        "graph_digest": graph_digest,
    }
    revision_digest = jcs_sha256_digest(revision_payload)
    return GraphRevision(
        schema_version="0.1.0",
        revision_id=revision_digest,
        graph_id=graph_id,
        graph_schema_version=graph_schema_version,
        parent_revision_ids=parents,
        created_at=timestamp,
        author=author,
        graph_payload=payload,
        graph_digest=graph_digest,
        revision_digest=revision_digest,
    )


def verify_graph_revision(revision: GraphRevision) -> GraphRevisionVerification:
    """Recompute payload and revision digests; report all detectable mismatches."""
    errors: list[str] = []
    if revision.schema_version != "0.1.0":
        errors.append("UNSUPPORTED_REVISION_SCHEMA")
    try:
        if _utc_timestamp(revision.created_at) != revision.created_at:
            errors.append("NON_CANONICAL_TIMESTAMP")
        _required_text(revision.graph_id, "graph_id")
        _required_text(revision.graph_schema_version, "graph_schema_version")
        _required_text(revision.author, "author")
        if len(revision.parent_revision_ids) != len(set(revision.parent_revision_ids)):
            errors.append("DUPLICATE_PARENT_REVISION")
        for parent in revision.parent_revision_ids:
            if not isinstance(parent, str) or len(parent) != 64 or any(
                char not in "0123456789abcdef" for char in parent
            ):
                errors.append("INVALID_PARENT_REVISION_ID")
        canonical_payload = _canonical_graph_payload(revision.graph_payload)
        expected_graph_digest = jcs_sha256_digest(canonical_payload)
        if expected_graph_digest != revision.graph_digest:
            errors.append("GRAPH_DIGEST_MISMATCH")
        expected_revision_digest = jcs_sha256_digest(revision.payload())
        if expected_revision_digest != revision.revision_digest:
            errors.append("REVISION_DIGEST_MISMATCH")
        if revision.revision_id != revision.revision_digest:
            errors.append("REVISION_ID_MISMATCH")
        if canonical_payload != revision.graph_payload:
            errors.append("GRAPH_PAYLOAD_NOT_CANONICAL")
    except (TypeError, ValueError) as exc:
        errors.append(f"INVALID_GRAPH_PAYLOAD:{type(exc).__name__}")
    return GraphRevisionVerification(tuple(errors))


def _node_index(payload: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    raw_nodes = payload.get("nodes", [])
    if not isinstance(raw_nodes, list):
        raise ValueError("graph nodes must be a list")
    result: dict[str, dict[str, Any]] = {}
    for node in raw_nodes:
        if not isinstance(node, Mapping):
            raise ValueError("every graph node must be an object")
        node_id = node.get("node_id", node.get("id"))
        if not isinstance(node_id, str) or not node_id.strip():
            raise ValueError("every graph node requires node_id or id")
        if node_id in result:
            raise ValueError(f"duplicate graph node identifier: {node_id}")
        result[node_id] = dict(node)
    return result


def _edge_index(payload: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    raw_edges = payload.get("edges", [])
    if not isinstance(raw_edges, list):
        raise ValueError("graph edges must be a list")
    result: dict[str, dict[str, Any]] = {}
    for edge in raw_edges:
        if not isinstance(edge, Mapping):
            raise ValueError("every graph edge must be an object")
        edge_id = edge.get("edge_id")
        if edge_id is None:
            source, target, relation = (
                edge.get("source"),
                edge.get("target"),
                edge.get("relation"),
            )
            if not all(isinstance(item, str) and item.strip() for item in
                       (source, target, relation)):
                raise ValueError("edges without edge_id require source, target and relation")
            edge_id = "triple:" + jcs_sha256_digest([source, target, relation])
        if not isinstance(edge_id, str) or not edge_id.strip():
            raise ValueError("edge_id must be non-empty text")
        if edge_id in result:
            raise ValueError(f"duplicate graph edge identifier: {edge_id}")
        result[edge_id] = dict(edge)
    return result


def diff_graph_revisions(
    base: GraphRevision,
    target: GraphRevision,
) -> GraphRevisionDiff:
    """Return a deterministic node/edge-aware semantic diff between revisions."""
    for revision in (base, target):
        verification = verify_graph_revision(revision)
        if not verification.valid:
            raise ValueError(f"cannot diff an invalid graph revision: {verification.errors}")
    if base.graph_id != target.graph_id:
        raise ValueError("graph revisions must have the same graph_id")

    base_nodes = _node_index(base.graph_payload)
    target_nodes = _node_index(target.graph_payload)
    base_edges = _edge_index(base.graph_payload)
    target_edges = _edge_index(target.graph_payload)

    def added(left: dict[str, Any], right: dict[str, Any]) -> tuple[str, ...]:
        return tuple(sorted(set(right) - set(left)))

    def removed(left: dict[str, Any], right: dict[str, Any]) -> tuple[str, ...]:
        return tuple(sorted(set(left) - set(right)))

    def changed(left: dict[str, Any], right: dict[str, Any]) -> tuple[str, ...]:
        return tuple(sorted(
            key for key in set(left) & set(right)
            if jcs_canonical_bytes(left[key]) != jcs_canonical_bytes(right[key])
        ))

    ignored = {"nodes", "edges"}
    base_fields = {key: value for key, value in base.graph_payload.items() if key not in ignored}
    target_fields = {key: value for key, value in target.graph_payload.items() if key not in ignored}
    changed_field_names = {
        key for key in set(base_fields) | set(target_fields)
        if key not in base_fields
        or key not in target_fields
        or jcs_canonical_bytes(base_fields[key]) != jcs_canonical_bytes(target_fields[key])
    }
    if base.graph_schema_version != target.graph_schema_version:
        changed_field_names.add("@graph_schema_version")
    changed_fields = tuple(sorted(changed_field_names))
    return GraphRevisionDiff(
        graph_id=base.graph_id,
        base_revision_id=base.revision_id,
        target_revision_id=target.revision_id,
        added_node_ids=added(base_nodes, target_nodes),
        removed_node_ids=removed(base_nodes, target_nodes),
        changed_node_ids=changed(base_nodes, target_nodes),
        added_edge_ids=added(base_edges, target_edges),
        removed_edge_ids=removed(base_edges, target_edges),
        changed_edge_ids=changed(base_edges, target_edges),
        changed_graph_fields=changed_fields,
    )


def sign_graph_revision(
    revision: GraphRevision,
    *,
    private_key_pem: bytes,
    public_key_pem: bytes,
    key_id: str,
) -> SignedGraphRevision:
    """Sign a graph revision through the existing LENS provenance signature API."""
    verification = verify_graph_revision(revision)
    if not verification.valid:
        raise ValueError(f"refusing to sign invalid graph revision: {verification.errors}")
    record = build_provenance_record(
        record_id=f"graph-revision:{revision.revision_id}",
        activity="knowledge_graph_revision",
        input_value={"parent_revision_ids": list(revision.parent_revision_ids)},
        output_value=revision.to_dict(),
        agent=revision.author,
        metadata={
            "graph_id": revision.graph_id,
            "graph_revision_digest": revision.revision_digest,
            "graph_schema_version": revision.graph_schema_version,
            "revision_schema_version": revision.schema_version,
        },
        created_at=datetime.fromisoformat(revision.created_at.replace("Z", "+00:00")),
    )
    signature = sign_provenance_record(
        record, private_key_pem=private_key_pem, key_id=key_id
    )
    return SignedGraphRevision(revision, record, signature, public_key_pem)


def verify_signed_graph_revision(
    signed: SignedGraphRevision,
    *,
    trusted_keys: Mapping[str, str] | None = None,
    require_trusted: bool = True,
) -> SignedGraphRevisionVerification:
    """Verify graph digests, provenance binding and the existing Ed25519 signature."""
    revision = signed.revision
    revision_verification = verify_graph_revision(revision)
    record = signed.provenance_record
    expected_record_id = f"graph-revision:{revision.revision_id}"
    binding_valid = (
        record.record_id == expected_record_id
        and record.activity == "knowledge_graph_revision"
        and record.input_digest == sha256_digest(
            {"parent_revision_ids": list(revision.parent_revision_ids)}
        )
        and record.output_digest == sha256_digest(revision.to_dict())
        and record.created_at == revision.created_at
        and record.metadata.get("graph_id") == revision.graph_id
        and record.metadata.get("graph_revision_digest") == revision.revision_digest
        and record.metadata.get("graph_schema_version") == revision.graph_schema_version
        and record.metadata.get("revision_schema_version") == revision.schema_version
        and record.agent == revision.author
    )
    signature_verification = verify_provenance_signature(
        record,
        signed.signature,
        public_key_pem=signed.public_key_pem,
        trusted_keys=trusted_keys,
    )
    return SignedGraphRevisionVerification(
        revision_verification,
        binding_valid,
        signature_verification,
        require_trusted,
    )


__all__ = [
    "GraphRevision",
    "GraphRevisionDiff",
    "GraphRevisionVerification",
    "SignedGraphRevision",
    "SignedGraphRevisionVerification",
    "build_graph_revision",
    "diff_graph_revisions",
    "sign_graph_revision",
    "verify_graph_revision",
    "verify_signed_graph_revision",
]

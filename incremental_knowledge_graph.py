"""Deterministic incremental graph projection builder (KGE-12).

Changes are explicit caller-supplied graph-view operations. Removed identifiers
are removed only from the derived graph projection; source evidence, provenance
records, assertions, and prior revisions are never changed or deleted.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from copy import deepcopy
from dataclasses import dataclass
from typing import Any

from knowledge_graph_revisions import (
    GraphRevision,
    build_graph_revision,
    verify_graph_revision,
)


@dataclass(frozen=True, slots=True)
class IncrementalGraphChange:
    """Explicit delta for one graph snapshot; no inference is performed."""

    add_nodes: tuple[Mapping[str, Any], ...] = ()
    update_nodes: tuple[Mapping[str, Any], ...] = ()
    remove_node_ids: tuple[str, ...] = ()
    add_edges: tuple[Mapping[str, Any], ...] = ()
    update_edges: tuple[Mapping[str, Any], ...] = ()
    remove_edge_ids: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class IncrementalGraphBuildReport:
    """Structural result of applying a declared delta to a prior revision."""

    revision: GraphRevision
    parent_revision_id: str
    added_node_ids: tuple[str, ...]
    updated_node_ids: tuple[str, ...]
    removed_node_ids: tuple[str, ...]
    added_edge_ids: tuple[str, ...]
    updated_edge_ids: tuple[str, ...]
    removed_edge_ids: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return (
            verify_graph_revision(self.revision).valid
            and self.revision.parent_revision_ids == (self.parent_revision_id,)
        )


def _identifier(item: Mapping[str, Any], kind: str) -> str:
    key = "node_id" if kind == "node" else "edge_id"
    value = item.get(key, item.get("id") if kind == "node" else None)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"every {kind} requires a non-empty {key}")
    return value


def _records(value: Sequence[Mapping[str, Any]], kind: str) -> dict[str, dict[str, Any]]:
    if isinstance(value, (str, bytes)) or not isinstance(value, Sequence):
        raise TypeError(f"graph {kind}s must be a sequence")
    result: dict[str, dict[str, Any]] = {}
    for item in value:
        if not isinstance(item, Mapping):
            raise ValueError(f"every graph {kind} must be a mapping")
        identifier = _identifier(item, kind)
        if identifier in result:
            raise ValueError(f"duplicate graph {kind} identifier: {identifier}")
        result[identifier] = deepcopy(dict(item))
    return result


def _delta_records(value: tuple[Mapping[str, Any], ...], kind: str) -> dict[str, dict[str, Any]]:
    if not isinstance(value, tuple):
        raise TypeError(f"{kind} delta records must be tuples")
    return _records(value, kind)


def _remove_ids(value: tuple[str, ...], kind: str) -> tuple[str, ...]:
    if not isinstance(value, tuple) or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        raise ValueError(f"removed {kind} identifiers must be a tuple of non-empty strings")
    if len(value) != len(set(value)):
        raise ValueError(f"removed {kind} identifiers must be unique")
    return tuple(sorted(value))


def _apply_delta(
    existing: dict[str, dict[str, Any]],
    additions: dict[str, dict[str, Any]],
    updates: dict[str, dict[str, Any]],
    removals: tuple[str, ...],
    kind: str,
) -> tuple[dict[str, dict[str, Any]], tuple[str, ...], tuple[str, ...], tuple[str, ...]]:
    add_ids, update_ids, remove_ids = set(additions), set(updates), set(removals)
    if add_ids & (set(existing) | update_ids | remove_ids):
        raise ValueError(f"added {kind} identifiers must be new and disjoint")
    if not update_ids <= set(existing):
        raise ValueError(f"updated {kind} identifiers must already exist")
    if not set(removals) <= set(existing):
        raise ValueError(f"removed {kind} identifiers must already exist")
    if update_ids & remove_ids:
        raise ValueError(f"updated and removed {kind} identifiers must be disjoint")
    result = deepcopy(existing)
    for identifier in removals:
        del result[identifier]
    result.update(deepcopy(updates))
    result.update(deepcopy(additions))
    return (
        result,
        tuple(sorted(add_ids)),
        tuple(sorted(update_ids)),
        tuple(sorted(remove_ids)),
    )


def build_incremental_graph_revision(
    base_revision: GraphRevision,
    change: IncrementalGraphChange,
    *,
    author: str,
    created_at: str,
) -> IncrementalGraphBuildReport:
    """Apply an explicit delta and emit a child content-addressed graph revision.

    This operation is deterministic for identical inputs. It validates the
    parent revision, preserves unrelated graph-level fields, and never mutates
    the supplied base revision or any source evidence.
    """
    if not isinstance(base_revision, GraphRevision):
        raise TypeError("base_revision must be a GraphRevision")
    if not verify_graph_revision(base_revision).valid:
        raise ValueError("base graph revision is invalid")
    if not isinstance(change, IncrementalGraphChange):
        raise TypeError("change must be an IncrementalGraphChange")
    payload = deepcopy(base_revision.graph_payload)
    raw_nodes = payload.get("nodes", [])
    raw_edges = payload.get("edges", [])
    if not isinstance(raw_nodes, list) or not isinstance(raw_edges, list):
        raise ValueError("base graph nodes and edges must be arrays")

    nodes = _records(raw_nodes, "node")
    edges = _records(raw_edges, "edge")
    node_additions = _delta_records(change.add_nodes, "node")
    node_updates = _delta_records(change.update_nodes, "node")
    node_removals = _remove_ids(change.remove_node_ids, "node")
    edge_additions = _delta_records(change.add_edges, "edge")
    edge_updates = _delta_records(change.update_edges, "edge")
    edge_removals = _remove_ids(change.remove_edge_ids, "edge")

    nodes, added_nodes, updated_nodes, removed_nodes = _apply_delta(
        nodes, node_additions, node_updates, node_removals, "node"
    )
    edges, added_edges, updated_edges, removed_edges = _apply_delta(
        edges, edge_additions, edge_updates, edge_removals, "edge"
    )
    payload["nodes"] = [nodes[key] for key in sorted(nodes)]
    payload["edges"] = [edges[key] for key in sorted(edges)]

    revision = build_graph_revision(
        graph_id=base_revision.graph_id,
        graph_schema_version=base_revision.graph_schema_version,
        graph_payload=payload,
        author=author,
        created_at=created_at,
        parent_revision_ids=(base_revision.revision_id,),
    )
    return IncrementalGraphBuildReport(
        revision=revision,
        parent_revision_id=base_revision.revision_id,
        added_node_ids=added_nodes,
        updated_node_ids=updated_nodes,
        removed_node_ids=removed_nodes,
        added_edge_ids=added_edges,
        updated_edge_ids=updated_edges,
        removed_edge_ids=removed_edges,
    )


__all__ = [
    "IncrementalGraphBuildReport",
    "IncrementalGraphChange",
    "build_incremental_graph_revision",
]

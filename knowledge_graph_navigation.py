"""Deterministic graph navigation and visualization projection (KGE-13).

This module derives a bounded, read-only node-link view from an existing graph
revision. Traversal and coordinates are presentation/navigation conveniences,
not semantic inference or evidence adjudication.
"""
from __future__ import annotations

import math
from collections import deque
from collections.abc import Mapping
from copy import deepcopy
from dataclasses import dataclass
from typing import Any, Literal

from knowledge_graph_revisions import GraphRevision, verify_graph_revision

Direction = Literal["out", "in", "both"]


@dataclass(frozen=True, slots=True)
class GraphViewNode:
    node_id: str
    attributes: Mapping[str, Any]
    x: float
    y: float


@dataclass(frozen=True, slots=True)
class GraphViewEdge:
    edge_id: str
    source: str
    target: str
    relation: str
    attributes: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class GraphNavigationView:
    graph_id: str
    revision_id: str
    center_node_id: str | None
    direction: str
    max_depth: int | None
    nodes: tuple[GraphViewNode, ...]
    edges: tuple[GraphViewEdge, ...]
    total_node_count: int
    total_edge_count: int
    truncated: bool


def _node_id(node: Mapping[str, Any]) -> str:
    value = node.get("node_id", node.get("id"))
    if not isinstance(value, str) or not value.strip():
        raise ValueError("every graph node requires a non-empty node_id or id")
    return value


def _graph_inventory(revision: GraphRevision) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    if not isinstance(revision, GraphRevision) or not verify_graph_revision(revision).valid:
        raise ValueError("graph revision is invalid")
    raw_nodes = revision.graph_payload.get("nodes", [])
    raw_edges = revision.graph_payload.get("edges", [])
    if not isinstance(raw_nodes, list) or not isinstance(raw_edges, list):
        raise ValueError("graph nodes and edges must be arrays")
    nodes: dict[str, dict[str, Any]] = {}
    for item in raw_nodes:
        if not isinstance(item, Mapping):
            raise ValueError("every graph node must be an object")
        identifier = _node_id(item)
        if identifier in nodes:
            raise ValueError(f"duplicate graph node identifier: {identifier}")
        nodes[identifier] = deepcopy(dict(item))
    edges: dict[str, dict[str, Any]] = {}
    for item in raw_edges:
        if not isinstance(item, Mapping):
            raise ValueError("every graph edge must be an object")
        source, target, relation = item.get("source"), item.get("target"), item.get("relation")
        if not all(isinstance(value, str) and value.strip() for value in (source, target, relation)):
            raise ValueError("every navigable graph edge requires source, target and relation")
        if source not in nodes or target not in nodes:
            raise ValueError(f"edge endpoint is not present in graph nodes: {source} -> {target}")
        identifier = item.get("edge_id")
        if identifier is None:
            identifier = f"edge:{source}|{relation}|{target}"
        if not isinstance(identifier, str) or not identifier.strip():
            raise ValueError("edge identifier must be non-empty text")
        if identifier in edges:
            raise ValueError(f"duplicate graph edge identifier: {identifier}")
        edges[identifier] = deepcopy(dict(item))
    return nodes, edges


def build_graph_navigation_view(
    revision: GraphRevision,
    *,
    center_node_id: str | None = None,
    direction: Direction = "both",
    max_depth: int | None = 1,
    limit: int = 250,
    width: int = 1000,
    height: int = 700,
) -> GraphNavigationView:
    """Build a stable node-link view, optionally bounded to a center neighborhood.

    Nodes are arranged on a deterministic circle in sorted identifier order.
    The layout is purely presentational and carries no semantic weighting.
    """
    if direction not in ("out", "in", "both"):
        raise ValueError("direction must be 'out', 'in', or 'both'")
    if max_depth is not None and (
        isinstance(max_depth, bool) or not isinstance(max_depth, int) or max_depth < 0
    ):
        raise ValueError("max_depth must be a non-negative integer or None")
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if isinstance(width, bool) or not isinstance(width, int) or width < 1:
        raise ValueError("width must be a positive integer")
    if isinstance(height, bool) or not isinstance(height, int) or height < 1:
        raise ValueError("height must be a positive integer")

    nodes, edges = _graph_inventory(revision)
    if center_node_id is not None and center_node_id not in nodes:
        raise ValueError(f"unknown center node: {center_node_id}")

    selected = set(nodes)
    if center_node_id is not None:
        selected = {center_node_id}
        frontier = deque([(center_node_id, 0)])
        adjacency: dict[str, set[str]] = {identifier: set() for identifier in nodes}
        for edge in edges.values():
            source, target = edge["source"], edge["target"]
            if direction in ("out", "both"):
                adjacency[source].add(target)
            if direction in ("in", "both"):
                adjacency[target].add(source)
        while frontier:
            current, depth = frontier.popleft()
            if max_depth is not None and depth >= max_depth:
                continue
            for neighbor in sorted(adjacency[current]):
                if neighbor not in selected:
                    selected.add(neighbor)
                    frontier.append((neighbor, depth + 1))

    ordered_ids = sorted(selected)
    truncated = len(ordered_ids) > limit
    ordered_ids = ordered_ids[:limit]
    visible = set(ordered_ids)
    selected_edges = [
        (identifier, edge) for identifier, edge in edges.items()
        if edge["source"] in visible and edge["target"] in visible
    ]
    selected_edges.sort(key=lambda pair: pair[0])
    if len(ordered_ids) > 1:
        radius = max(1.0, min(width, height) * 0.38)
        center_x, center_y = width / 2.0, height / 2.0
        coordinates = {
            identifier: (
                round(center_x + radius * math.cos(2.0 * math.pi * index / len(ordered_ids)), 3),
                round(center_y + radius * math.sin(2.0 * math.pi * index / len(ordered_ids)), 3),
            )
            for index, identifier in enumerate(ordered_ids)
        }
    elif ordered_ids:
        coordinates = {ordered_ids[0]: (width / 2.0, height / 2.0)}
    else:
        coordinates = {}
    view_nodes = tuple(
        GraphViewNode(identifier, nodes[identifier], *coordinates[identifier])
        for identifier in ordered_ids
    )
    view_edges = tuple(
        GraphViewEdge(
            identifier,
            edge["source"],
            edge["target"],
            edge["relation"],
            {key: value for key, value in edge.items() if key not in {"edge_id", "source", "target", "relation"}},
        )
        for identifier, edge in selected_edges
    )
    return GraphNavigationView(
        graph_id=revision.graph_id,
        revision_id=revision.revision_id,
        center_node_id=center_node_id,
        direction=direction,
        max_depth=max_depth,
        nodes=view_nodes,
        edges=view_edges,
        total_node_count=len(nodes),
        total_edge_count=len(edges),
        truncated=truncated,
    )


def find_graph_path(
    revision: GraphRevision,
    *,
    source_node_id: str,
    target_node_id: str,
    direction: Direction = "out",
) -> tuple[str, ...] | None:
    """Return a deterministic shortest node path, or None when no path exists."""
    if direction not in ("out", "in", "both"):
        raise ValueError("direction must be 'out', 'in', or 'both'")
    nodes, edges = _graph_inventory(revision)
    if source_node_id not in nodes or target_node_id not in nodes:
        raise ValueError("source and target nodes must exist in the graph")
    adjacency: dict[str, set[str]] = {identifier: set() for identifier in nodes}
    for edge in edges.values():
        source, target = edge["source"], edge["target"]
        if direction in ("out", "both"):
            adjacency[source].add(target)
        if direction in ("in", "both"):
            adjacency[target].add(source)
    queue = deque([source_node_id])
    parent: dict[str, str | None] = {source_node_id: None}
    while queue:
        current = queue.popleft()
        if current == target_node_id:
            path: list[str] = []
            cursor: str | None = current
            while cursor is not None:
                path.append(cursor)
                cursor = parent[cursor]
            return tuple(reversed(path))
        for neighbor in sorted(adjacency[current]):
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)
    return None


__all__ = [
    "GraphNavigationView",
    "GraphViewEdge",
    "GraphViewNode",
    "build_graph_navigation_view",
    "find_graph_path",
]

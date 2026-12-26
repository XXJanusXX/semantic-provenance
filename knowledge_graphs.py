"""Deterministic knowledge-graph extraction and SVG rendering.

The module builds visual graph projections from existing repository contracts.
It does not add ontology inference or make claims about semantic correctness.
"""
from __future__ import annotations

import html
import json
from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class GraphNode:
    node_id: str
    node_type: str
    label: str
    attributes: dict[str, Any]


@dataclass(frozen=True, slots=True)
class GraphEdge:
    source: str
    target: str
    relation: str
    attributes: dict[str, Any]


@dataclass(frozen=True, slots=True)
class KnowledgeGraph:
    graph_id: str
    title: str
    nodes: tuple[GraphNode, ...]
    edges: tuple[GraphEdge, ...]

    def validate(self) -> None:
        ids = [node.node_id for node in self.nodes]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate graph node identifiers")
        known = set(ids)
        for edge in self.edges:
            if edge.source not in known or edge.target not in known:
                raise ValueError(
                    f"edge {edge.relation!r} references an unknown node"
                )

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        return {
            "graph_id": self.graph_id,
            "title": self.title,
            "nodes": [asdict(node) for node in self.nodes],
            "edges": [asdict(edge) for edge in self.edges],
        }


def _add_node(
    nodes: dict[str, GraphNode],
    node_id: str,
    node_type: str,
    label: str,
    **attributes: Any,
) -> None:
    candidate = GraphNode(node_id, node_type, label, attributes)
    existing = nodes.get(node_id)
    if existing is not None:
        if existing != candidate:
            raise ValueError(f"conflicting graph node definition: {node_id}")
        return
    nodes[node_id] = candidate


def _validated_semantic_items(
    record: Mapping[str, Any], collection: str
) -> tuple[Mapping[str, Any], ...]:
    items = record.get(collection, [])
    if not isinstance(items, list):
        raise TypeError(f"{collection} must be a list")
    indexed: list[Mapping[str, Any]] = []
    identifiers: set[str] = set()
    for item in items:
        if not isinstance(item, Mapping):
            raise TypeError(f"every {collection} item must be an object")
        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id.strip():
            raise ValueError(f"every {collection} item requires a non-empty string id")
        if item_id in identifiers:
            raise ValueError(f"duplicate {collection} item identifier: {item_id}")
        identifiers.add(item_id)
        indexed.append(item)
    return tuple(indexed)


def build_semantic_graph(record: dict[str, Any]) -> KnowledgeGraph:
    """Build KG01 from a semantic-representation record (schema v0.1.0)."""
    if not isinstance(record, Mapping):
        raise TypeError("semantic record must be an object")
    record_id = record.get("record_id")
    if not isinstance(record_id, str) or not record_id.strip():
        raise ValueError("semantic record requires a non-empty record_id")
    singular = {
        "entities": "entity",
        "relations": "relation",
        "attributes": "attribute",
        "constraints": "constraint",
        "events": "event",
        "temporal": "temporal",
        "modality": "modality",
        "polarity": "polarity",
        "quantities": "quantity",
    }
    collections = {
        name: _validated_semantic_items(record, name) for name in singular
    }
    nodes: dict[str, GraphNode] = {}
    edges: list[GraphEdge] = []
    root = f"semantic-record:{record_id}"
    _add_node(nodes, root, "semantic_record", record_id,
              schema_version=record.get("schema_version"))
    for collection, node_type in singular.items():
        for item in collections[collection]:
            item_id = str(item["id"])
            node_id = f"{node_type}:{item_id}"
            label = str(item.get("label") or item.get("type") or item.get("name")
                        or item.get("kind") or item_id)
            _add_node(nodes, node_id, node_type, label,
                      source_id=item_id, **{
                          key: value for key, value in item.items()
                          if key not in {"id", "label"}
                      })
            edges.append(GraphEdge(root, node_id, f"contains_{node_type}", {}))
    id_to_node = {
        (node.node_type, str(node.attributes["source_id"])): node.node_id
        for node in nodes.values()
        if node.attributes.get("source_id") is not None
    }
    entity_ids = {str(item["id"]) for item in collections["entities"]}
    for relation in collections["relations"]:
        relation_node = id_to_node[("relation", str(relation["id"]))]
        for role in ("subject_id", "object_id"):
            reference = relation.get(role)
            if reference is None:
                continue
            if not isinstance(reference, str) or reference not in entity_ids:
                raise ValueError(
                    f"relation {relation['id']} has unresolved {role}: {reference!r}"
                )
            endpoint = id_to_node[("entity", reference)]
            edges.append(
                GraphEdge(relation_node, endpoint, role.removesuffix("_id"), {})
            )
    for attribute in collections["attributes"]:
        owner_id = attribute.get("owner_id")
        attr_node = id_to_node[("attribute", str(attribute["id"]))]
        if owner_id is None:
            continue
        if not isinstance(owner_id, str) or owner_id not in entity_ids:
            raise ValueError(
                f"attribute {attribute['id']} has unresolved owner_id: {owner_id!r}"
            )
        owner = id_to_node[("entity", owner_id)]
        edges.append(GraphEdge(owner, attr_node, "has_attribute", {}))
    graph = KnowledgeGraph("KG01", "Semantic representation knowledge graph",
                           tuple(nodes.values()), tuple(edges))
    graph.validate()
    return graph


def build_provenance_graph(records: Iterable[dict[str, Any]]) -> KnowledgeGraph:
    """Build KG03 from hash-linked provenance record dictionaries."""
    materialized = tuple(records)
    record_ids: set[str] = set()
    record_digests: set[str] = set()
    for record in materialized:
        if not isinstance(record, Mapping):
            raise TypeError("every provenance record must be an object")
        record_id = record.get("record_id")
        if not isinstance(record_id, str) or not record_id.strip():
            raise ValueError("every provenance record requires a non-empty record_id")
        if record_id in record_ids:
            raise ValueError(f"duplicate provenance record identifier: {record_id}")
        record_ids.add(record_id)
        digest = record.get("record_digest")
        if digest is not None:
            if not isinstance(digest, str) or not digest.strip():
                raise ValueError("record_digest must be non-empty text or null")
            if digest in record_digests:
                raise ValueError(f"duplicate provenance record digest: {digest}")
            record_digests.add(digest)

    nodes: dict[str, GraphNode] = {}
    edges: list[GraphEdge] = []
    # Index every record digest before resolving predecessor links. Input order
    # must not determine whether a valid lineage edge appears in the projection.
    node_by_digest: dict[str, str] = {}
    for record in materialized:
        digest = record.get("record_digest")
        if digest:
            node_by_digest[str(digest)] = f"provenance:{record['record_id']}"

    for record in materialized:
        record_id = str(record["record_id"])
        record_node = f"provenance:{record_id}"
        _add_node(nodes, record_node, "provenance_record", record_id,
                  activity=record.get("activity"),
                  agent=record.get("agent"),
                  record_digest=record.get("record_digest"))
        for role in ("input_digest", "output_digest"):
            digest = record.get(role)
            if digest:
                digest_node = f"content:{digest}"
                _add_node(nodes, digest_node, "content_digest", str(digest))
                edges.append(GraphEdge(
                    record_node, digest_node, role.removesuffix("_digest"), {}
                ))
        previous = record.get("previous_record_digest")
        if previous and previous in node_by_digest:
            edges.append(GraphEdge(
                node_by_digest[previous], record_node, "precedes", {}
            ))
    graph = KnowledgeGraph("KG03", "Transformation provenance knowledge graph",
                           tuple(nodes.values()), tuple(edges))
    graph.validate()
    return graph


def build_evidence_graph(
    evidence_records: Iterable[dict[str, Any]],
) -> KnowledgeGraph:
    """Build KG04 from explicit, supplied research/evaluation evidence records.

    Each record may contain record_id, research_question, hypothesis, metric,
    benchmark_case, execution_id and evidence_ref. Missing fields are omitted.
    This function does not infer relationships or create evidence.
    """
    materialized = tuple(evidence_records)
    record_ids: set[str] = set()
    for record in materialized:
        if not isinstance(record, Mapping):
            raise TypeError("every evidence record must be an object")
        record_id = record.get("record_id")
        if not isinstance(record_id, str) or not record_id.strip():
            raise ValueError("every evidence record requires a non-empty record_id")
        if record_id in record_ids:
            raise ValueError(f"duplicate evidence record identifier: {record_id}")
        record_ids.add(record_id)

    nodes: dict[str, GraphNode] = {}
    edges: list[GraphEdge] = []
    fields = (
        ("research_question", "research_question", "addresses"),
        ("hypothesis", "hypothesis", "evaluates"),
        ("metric", "metric", "measures"),
        ("benchmark_case", "benchmark_case", "uses_case"),
        ("execution_id", "execution", "produced_by"),
        ("evidence_ref", "evidence", "supported_by"),
    )
    for record in materialized:
        record_id = str(record["record_id"])
        evidence_node = f"evidence_record:{record_id}"
        _add_node(nodes, evidence_node, "evidence_record", record_id,
                  status=record.get("status"))
        for field, node_type, relation in fields:
            value = record.get(field)
            if value is None:
                continue
            value_id = f"{node_type}:{value}"
            _add_node(nodes, value_id, node_type, str(value))
            edges.append(GraphEdge(evidence_node, value_id, relation, {}))
    graph = KnowledgeGraph("KG04", "Research evidence traceability graph",
                           tuple(nodes.values()), tuple(edges))
    graph.validate()
    return graph


def render_svg(graph: KnowledgeGraph, output_path: str | Path) -> Path:
    """Render a dependency-free, deterministic SVG graph for review/publication."""
    graph.validate()
    nodes = list(graph.nodes)
    width = 1200
    node_width, node_height = 220, 74
    columns = 3
    gap_x, gap_y = 70, 90
    positions: dict[str, tuple[float, float]] = {}
    for index, node in enumerate(nodes):
        row, col = divmod(index, columns)
        positions[node.node_id] = (40 + col * (node_width + gap_x),
                                   100 + row * (node_height + gap_y))
    rows = max(1, (len(nodes) + columns - 1) // columns)
    height = max(260, 150 + rows * (node_height + gap_y))
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="40" y="42" font-family="Arial" font-size="23" '
        f'font-weight="bold" fill="#172b4d">{html.escape(graph.title)}</text>',
        '<defs><marker id="arrow" markerWidth="8" markerHeight="8" '
        'refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" '
        'fill="#64748b"/></marker></defs>',
    ]
    for edge in graph.edges:
        sx, sy = positions[edge.source]
        tx, ty = positions[edge.target]
        x1, y1 = sx + node_width / 2, sy + node_height / 2
        x2, y2 = tx + node_width / 2, ty + node_height / 2
        parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            'stroke="#64748b" stroke-width="1.5" marker-end="url(#arrow)"/>'
        )
        parts.append(
            f'<text x="{(x1+x2)/2:.1f}" y="{(y1+y2)/2-5:.1f}" '
            f'font-family="Arial" font-size="10" fill="#475569">'
            f'{html.escape(edge.relation)}</text>'
        )
    for node in nodes:
        x, y = positions[node.node_id]
        parts.extend([
            f'<rect x="{x}" y="{y}" width="{node_width}" height="{node_height}" '
            'rx="9" fill="#eef4fb" stroke="#3973ac" stroke-width="1.4"/>',
            f'<text x="{x+12}" y="{y+24}" font-family="Arial" font-size="10" '
            f'fill="#526579">{html.escape(node.node_type)}</text>',
            f'<text x="{x+12}" y="{y+49}" font-family="Arial" font-size="14" '
            f'font-weight="bold" fill="#172b4d">'
            f'{html.escape(node.label[:24])}</text>',
        ])
    parts.append("</svg>")
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return path


def export_graph(graph: KnowledgeGraph, output_dir: str | Path) -> tuple[Path, Path]:
    """Write machine-readable JSON and an SVG rendering."""
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    json_path = directory / f"{graph.graph_id.lower()}.json"
    json_path.write_text(
        json.dumps(graph.to_dict(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    svg_path = render_svg(graph, directory / f"{graph.graph_id.lower()}.svg")
    return json_path, svg_path

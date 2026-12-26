from pathlib import Path

import pytest

from knowledge_graphs import (
    build_evidence_graph,
    build_provenance_graph,
    build_semantic_graph,
    export_graph,
)


def test_semantic_graph_maps_entities_relations_and_attributes():
    record = {
        "schema_version": "0.1.0",
        "record_id": "case-1",
        "entities": [
            {"id": "E1", "type": "PERSON", "label": "Customer"},
            {"id": "E2", "type": "ACCOUNT", "label": "Account"},
        ],
        "relations": [
            {"id": "R1", "type": "OWNS", "subject_id": "E1", "object_id": "E2"}
        ],
        "attributes": [
            {"id": "A1", "owner_id": "E2", "name": "status", "value": "active"}
        ],
    }
    graph = build_semantic_graph(record)
    assert graph.graph_id == "KG01"
    assert {node.node_type for node in graph.nodes} >= {
        "semantic_record", "entity", "relation", "attribute"
    }
    assert any(edge.relation == "subject" for edge in graph.edges)
    assert any(edge.relation == "object" for edge in graph.edges)
    assert any(edge.relation == "has_attribute" for edge in graph.edges)


def test_provenance_graph_links_consecutive_records():
    records = [
        {"record_id": "p1", "activity": "extract", "input_digest": "d0",
         "output_digest": "d1", "record_digest": "r1",
         "previous_record_digest": None},
        {"record_id": "p2", "activity": "transform", "input_digest": "d1",
         "output_digest": "d2", "record_digest": "r2",
         "previous_record_digest": "r1"},
    ]
    graph = build_provenance_graph(records)
    assert any(edge.relation == "precedes" for edge in graph.edges)
    assert any(edge.relation == "input" for edge in graph.edges)
    assert any(edge.relation == "output" for edge in graph.edges)


def test_evidence_graph_only_uses_supplied_links():
    graph = build_evidence_graph([{
        "record_id": "ev-1",
        "research_question": "RQ1",
        "hypothesis": "H1",
        "metric": "semantic_fidelity",
        "benchmark_case": "case-01",
        "execution_id": "run-01",
        "evidence_ref": "artifact://result-01",
    }])
    assert graph.graph_id == "KG04"
    assert {node.node_type for node in graph.nodes} >= {
        "evidence_record", "research_question", "hypothesis", "metric",
        "benchmark_case", "execution", "evidence",
    }
    assert len(graph.edges) == 6


def test_graph_rejects_edges_to_unknown_nodes():
    from knowledge_graphs import GraphEdge, GraphNode, KnowledgeGraph

    graph = KnowledgeGraph(
        "BAD", "bad graph",
        (GraphNode("a", "entity", "A", {}),),
        (GraphEdge("a", "missing", "related_to", {}),),
    )
    with pytest.raises(ValueError, match="unknown node"):
        graph.validate()


def test_export_writes_json_and_svg(tmp_path: Path):
    graph = build_evidence_graph([{"record_id": "ev-1", "metric": "SF"}])
    json_path, svg_path = export_graph(graph, tmp_path)
    assert json_path.exists()
    assert svg_path.exists()
    assert "<svg" in svg_path.read_text(encoding="utf-8")


def test_semantic_graph_rejects_duplicate_item_ids():
    record = {
        "record_id": "case-duplicate",
        "entities": [
            {"id": "E1", "type": "PERSON", "label": "Customer"},
            {"id": "E1", "type": "PERSON", "label": "Different customer"},
        ],
    }
    with pytest.raises(ValueError, match="duplicate entities item identifier"):
        build_semantic_graph(record)


def test_semantic_graph_rejects_unresolved_relation_endpoints():
    record = {
        "record_id": "case-unresolved",
        "entities": [{"id": "E1", "type": "PERSON", "label": "Customer"}],
        "relations": [
            {"id": "R1", "type": "OWNS", "subject_id": "E1", "object_id": "MISSING"}
        ],
    }
    with pytest.raises(ValueError, match="unresolved object_id"):
        build_semantic_graph(record)


def test_provenance_graph_rejects_duplicate_record_ids():
    records = [
        {"record_id": "p1", "record_digest": "r1"},
        {"record_id": "p1", "record_digest": "r2"},
    ]
    with pytest.raises(ValueError, match="duplicate provenance record identifier"):
        build_provenance_graph(records)


def test_provenance_graph_rejects_duplicate_record_digests():
    records = [
        {"record_id": "p1", "record_digest": "same"},
        {"record_id": "p2", "record_digest": "same"},
    ]
    with pytest.raises(ValueError, match="duplicate provenance record digest"):
        build_provenance_graph(records)


def test_evidence_graph_rejects_duplicate_record_ids():
    records = [
        {"record_id": "ev-1", "metric": "SF"},
        {"record_id": "ev-1", "metric": "RFR"},
    ]
    with pytest.raises(ValueError, match="duplicate evidence record identifier"):
        build_evidence_graph(records)


def test_graph_rejects_conflicting_node_definitions():
    from knowledge_graphs import GraphNode, _add_node

    nodes = {"entity:E1": GraphNode("entity:E1", "entity", "Customer", {})}
    with pytest.raises(ValueError, match="conflicting graph node definition"):
        _add_node(nodes, "entity:E1", "entity", "Supplier")


def test_semantic_graph_namespaces_identifiers_by_node_type():
    record = {
        "record_id": "case-cross-type-id",
        "entities": [
            {"id": "E1", "type": "PERSON", "label": "Customer"},
            {"id": "E2", "type": "ACCOUNT", "label": "Account"},
        ],
        "relations": [
            {"id": "E1", "type": "OWNS", "subject_id": "E1", "object_id": "E2"}
        ],
    }
    graph = build_semantic_graph(record)
    assert any(
        edge.source == "relation:E1" and edge.target == "entity:E1"
        and edge.relation == "subject"
        for edge in graph.edges
    )



def test_provenance_graph_resolves_predecessor_when_records_are_out_of_order():
    records = [
        {"record_id": "p2", "activity": "transform", "record_digest": "r2",
         "previous_record_digest": "r1"},
        {"record_id": "p1", "activity": "extract", "record_digest": "r1",
         "previous_record_digest": None},
    ]
    graph = build_provenance_graph(records)
    assert any(
        edge.source == "provenance:p1"
        and edge.target == "provenance:p2"
        and edge.relation == "precedes"
        for edge in graph.edges
    )

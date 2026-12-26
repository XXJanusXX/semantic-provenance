from copy import deepcopy

from knowledge_graph_constraints import (
    EdgeConstraint,
    NodeTypeConstraint,
    OntologyConstraintProfile,
    validate_constraint_profile,
    validate_knowledge_graph,
)


def _profile():
    return OntologyConstraintProfile(
        profile_id="lens-core",
        schema_version="0.1.0",
        node_types=(
            NodeTypeConstraint("assertion", ("predicate",), ("predicate", "state")),
            NodeTypeConstraint("source", ("uri",), ("uri", "digest")),
        ),
        edge_constraints=(
            EdgeConstraint(
                "supported_by", ("assertion",), ("source",),
                min_count=1, require_evidence=True,
            ),
        ),
    )


def _graph():
    return {
        "nodes": [
            {"node_id": "a1", "node_type": "assertion",
             "properties": {"predicate": "has_status"}},
            {"node_id": "s1", "node_type": "source",
             "properties": {"uri": "https://example.org/source"}},
        ],
        "edges": [
            {"edge_id": "e1", "source": "a1", "target": "s1",
             "predicate": "supported_by", "evidence_locator_ids": ["loc-1"]},
        ],
    }


def test_profile_and_graph_validate_deterministically():
    profile = _profile()
    graph = _graph()
    first = validate_knowledge_graph(graph, profile, evidence_locator_ids=("loc-1",))
    second = validate_knowledge_graph(graph, profile, evidence_locator_ids=("loc-1",))
    assert first.conforms
    assert first == second
    assert first.profile_id == "lens-core"
    assert first.schema_version == "0.1.0"


def test_validator_reports_unknown_types_predicates_and_unresolved_endpoints():
    graph = _graph()
    graph["nodes"][0]["node_type"] = "unregistered"
    graph["edges"][0].update(source="missing", target="missing-2", predicate="unknown")
    codes = {item.code for item in validate_knowledge_graph(graph, _profile()).violations}
    assert {"UNKNOWN_NODE_TYPE", "EDGE_SOURCE_UNRESOLVED",
            "EDGE_TARGET_UNRESOLVED", "UNKNOWN_PREDICATE"} <= codes


def test_validator_enforces_domain_range_and_required_properties():
    graph = _graph()
    graph["nodes"][0]["properties"] = {}
    graph["edges"][0]["target"] = "a1"
    codes = {item.code for item in validate_knowledge_graph(graph, _profile()).violations}
    assert "REQUIRED_PROPERTY_MISSING" in codes
    assert "RANGE_VIOLATION" in codes


def test_validator_enforces_minimum_cardinality_and_evidence_closure():
    graph = _graph()
    graph["edges"] = []
    report = validate_knowledge_graph(graph, _profile())
    assert any(item.code == "MIN_CARDINALITY" for item in report.violations)

    graph = _graph()
    graph["edges"][0]["evidence_locator_ids"] = ["unknown"]
    report = validate_knowledge_graph(graph, _profile())
    assert any(item.code == "EVIDENCE_LOCATOR_UNRESOLVED" for item in report.violations)


def test_validator_enforces_maximum_cardinality_and_unique_ids():
    profile = OntologyConstraintProfile(
        "bounded", "0.1.0",
        (NodeTypeConstraint("a"), NodeTypeConstraint("b")),
        (EdgeConstraint("links", ("a",), ("b",), max_count=1),),
    )
    graph = {
        "nodes": [
            {"node_id": "a1", "node_type": "a"},
            {"node_id": "b1", "node_type": "b"},
            {"node_id": "b2", "node_type": "b"},
        ],
        "edges": [
            {"edge_id": "e", "source": "a1", "target": "b1", "predicate": "links"},
            {"edge_id": "e", "source": "a1", "target": "b2", "predicate": "links"},
        ],
    }
    codes = {item.code for item in validate_knowledge_graph(graph, profile).violations}
    assert {"MAX_CARDINALITY", "DUPLICATE_EDGE_ID"} <= codes


def test_profile_rejects_invalid_cardinality_and_unknown_domain_type():
    profile = OntologyConstraintProfile(
        "bad", "0.1.0", (NodeTypeConstraint("a"),),
        (EdgeConstraint("links", ("missing",), ("a",), min_count=2, max_count=1),),
    )
    errors = validate_constraint_profile(profile)
    assert "INVALID_CARDINALITY:links" in errors
    assert "UNKNOWN_SOURCE_TYPE:links" in errors


def test_validator_does_not_mutate_graph_input():
    graph = _graph()
    before = deepcopy(graph)
    validate_knowledge_graph(graph, _profile(), evidence_locator_ids=("loc-1",))
    assert graph == before


def test_validator_distinguishes_structural_conformance_from_research_admission():
    report = validate_knowledge_graph(_graph(), _profile(), evidence_locator_ids=("loc-1",))
    assert report.conforms
    assert not hasattr(report, "admitted")
    assert not hasattr(report, "truth")


def test_validator_reports_unhashable_graph_identifiers_instead_of_raising():
    graph = {
        "nodes": [
            {"node_id": "a1", "node_type": ["not", "hashable"]},
        ],
        "edges": [
            {"edge_id": "e1", "source": [], "target": {}, "predicate": []},
        ],
    }
    report = validate_knowledge_graph(graph, _profile())
    codes = {item.code for item in report.violations}
    assert {"UNKNOWN_NODE_TYPE", "EDGE_SOURCE_UNRESOLVED",
            "EDGE_TARGET_UNRESOLVED", "UNKNOWN_PREDICATE"} <= codes

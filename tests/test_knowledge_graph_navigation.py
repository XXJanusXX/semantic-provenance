import pytest

from incremental_knowledge_graph import IncrementalGraphChange, build_incremental_graph_revision
from knowledge_graph_navigation import build_graph_navigation_view, find_graph_path
from knowledge_graph_revisions import build_graph_revision


def _revision():
    return build_graph_revision(
        graph_id="KG-KGE13",
        graph_schema_version="0.1.0",
        graph_payload={
            "nodes": [
                {"node_id": "a", "label": "A"},
                {"node_id": "b", "label": "B"},
                {"node_id": "c", "label": "C"},
                {"node_id": "d", "label": "D"},
            ],
            "edges": [
                {"edge_id": "ab", "source": "a", "target": "b", "relation": "links"},
                {"edge_id": "bc", "source": "b", "target": "c", "relation": "supports"},
                {"edge_id": "cd", "source": "c", "target": "d", "relation": "references"},
                {"edge_id": "da", "source": "d", "target": "a", "relation": "returns"},
            ],
        },
        author="fixture",
        created_at="2026-12-27T00:00:00Z",
    )


def test_full_view_is_deterministic_and_has_stable_coordinates():
    revision = _revision()
    first = build_graph_navigation_view(revision)
    second = build_graph_navigation_view(revision)
    assert first == second
    assert [node.node_id for node in first.nodes] == ["a", "b", "c", "d"]
    assert len(first.edges) == 4
    assert first.revision_id == revision.revision_id


def test_neighborhood_traversal_respects_direction_and_depth():
    revision = _revision()
    outgoing = build_graph_navigation_view(
        revision, center_node_id="a", direction="out", max_depth=2
    )
    assert [node.node_id for node in outgoing.nodes] == ["a", "b", "c"]
    incoming = build_graph_navigation_view(
        revision, center_node_id="a", direction="in", max_depth=1
    )
    assert [node.node_id for node in incoming.nodes] == ["a", "d"]
    assert len(incoming.edges) == 1


def test_limit_marks_truncated_view():
    view = build_graph_navigation_view(_revision(), limit=2)
    assert len(view.nodes) == 2
    assert view.truncated


def test_shortest_path_is_deterministic_and_directional():
    revision = _revision()
    assert find_graph_path(
        revision, source_node_id="a", target_node_id="c", direction="out"
    ) == ("a", "b", "c")
    assert find_graph_path(
        revision, source_node_id="c", target_node_id="a", direction="out"
    ) == ("c", "d", "a")
    assert find_graph_path(
        revision, source_node_id="a", target_node_id="c", direction="in"
    ) == ("a", "d", "c")


def test_unknown_center_and_invalid_direction_rejected():
    with pytest.raises(ValueError, match="unknown center"):
        build_graph_navigation_view(_revision(), center_node_id="missing")
    with pytest.raises(ValueError, match="direction"):
        find_graph_path(
            _revision(), source_node_id="a", target_node_id="b", direction="sideways"
        )


def test_missing_edge_endpoint_rejected():
    bad = build_graph_revision(
        graph_id="KG-BAD",
        graph_schema_version="0.1.0",
        graph_payload={
            "nodes": [{"node_id": "a"}],
            "edges": [{"edge_id": "bad", "source": "a", "target": "missing", "relation": "x"}],
        },
        author="fixture",
        created_at="2026-12-27T00:00:00Z",
    )
    with pytest.raises(ValueError, match="endpoint"):
        build_graph_navigation_view(bad)


def test_layout_is_not_written_back_to_revision():
    revision = _revision()
    original = revision.graph_payload.copy()
    build_graph_navigation_view(revision, width=800, height=600)
    assert revision.graph_payload == original


def test_incremental_view_uses_new_revision_without_mutating_parent():
    base = _revision()
    child = build_incremental_graph_revision(
        base,
        IncrementalGraphChange(add_nodes=({"node_id": "e"},)),
        author="fixture",
        created_at="2026-12-27T01:00:00Z",
    ).revision
    assert [node.node_id for node in build_graph_navigation_view(child).nodes] == [
        "a", "b", "c", "d", "e"
    ]
    assert len(build_graph_navigation_view(base).nodes) == 4

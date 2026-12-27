from copy import deepcopy
from dataclasses import replace

import pytest

from incremental_knowledge_graph import (
    IncrementalGraphChange,
    build_incremental_graph_revision,
)
from knowledge_graph_revisions import build_graph_revision, verify_graph_revision


def _base():
    return build_graph_revision(
        graph_id="KG-KGE12",
        graph_schema_version="0.1.0",
        graph_payload={
            "title": "Synthetic graph",
            "nodes": [
                {"node_id": "n1", "label": "One"},
                {"node_id": "n2", "label": "Two"},
            ],
            "edges": [
                {"edge_id": "e1", "source": "n1", "target": "n2", "relation": "links"}
            ],
        },
        author="fixture",
        created_at="2026-12-27T00:00:00Z",
    )


def test_incremental_build_is_deterministic_and_links_parent():
    base = _base()
    change = IncrementalGraphChange(
        add_nodes=({"node_id": "n3", "label": "Three"},),
        update_nodes=({"node_id": "n1", "label": "Updated"},),
        add_edges=(
            {"edge_id": "e2", "source": "n2", "target": "n3", "relation": "links"},
        ),
    )
    first = build_incremental_graph_revision(
        base, change, author="fixture", created_at="2026-12-27T01:00:00Z"
    )
    second = build_incremental_graph_revision(
        base, change, author="fixture", created_at="2026-12-27T01:00:00Z"
    )
    assert first.revision.revision_digest == second.revision.revision_digest
    assert first.revision.parent_revision_ids == (base.revision_id,)
    assert first.valid
    assert first.added_node_ids == ("n3",)
    assert first.updated_node_ids == ("n1",)
    assert first.added_edge_ids == ("e2",)


def test_removal_only_changes_derived_projection_and_preserves_parent():
    base = _base()
    before = deepcopy(base.graph_payload)
    report = build_incremental_graph_revision(
        base,
        IncrementalGraphChange(remove_node_ids=("n2",), remove_edge_ids=("e1",)),
        author="fixture",
        created_at="2026-12-27T01:00:00Z",
    )
    assert report.removed_node_ids == ("n2",)
    assert report.removed_edge_ids == ("e1",)
    assert base.graph_payload == before
    assert report.revision.graph_payload["nodes"] == [{"node_id": "n1", "label": "One"}]
    assert report.revision.graph_payload["edges"] == []
    assert verify_graph_revision(base).valid


def test_preserves_unrelated_graph_level_fields():
    base = _base()
    report = build_incremental_graph_revision(
        base,
        IncrementalGraphChange(add_nodes=({"node_id": "n3"},)),
        author="fixture",
        created_at="2026-12-27T01:00:00Z",
    )
    assert report.revision.graph_payload["title"] == "Synthetic graph"


@pytest.mark.parametrize(
    "change",
    [
        IncrementalGraphChange(add_nodes=({"node_id": "n1"},)),
        IncrementalGraphChange(update_nodes=({"node_id": "missing"},)),
        IncrementalGraphChange(remove_node_ids=("missing",)),
        IncrementalGraphChange(update_nodes=({"node_id": "n1"},), remove_node_ids=("n1",)),
        IncrementalGraphChange(add_edges=({"edge_id": "e1"},)),
    ],
)
def test_rejects_conflicting_or_unknown_delta_identifiers(change):
    with pytest.raises(ValueError):
        build_incremental_graph_revision(
            _base(), change, author="fixture", created_at="2026-12-27T01:00:00Z"
        )


def test_rejects_invalid_parent_revision():
    base = replace(_base(), revision_digest="0" * 64, revision_id="0" * 64)
    with pytest.raises(ValueError, match="base graph revision is invalid"):
        build_incremental_graph_revision(
            base,
            IncrementalGraphChange(),
            author="fixture",
            created_at="2026-12-27T01:00:00Z",
        )


def test_rejects_duplicate_identifiers_in_base_graph():
    base = _base()
    payload = deepcopy(base.graph_payload)
    payload["nodes"].append({"node_id": "n1", "label": "duplicate"})
    corrupted = build_graph_revision(
        graph_id=base.graph_id,
        graph_schema_version=base.graph_schema_version,
        graph_payload=payload,
        author="fixture",
        created_at="2026-12-27T00:00:00Z",
    )
    with pytest.raises(ValueError, match="duplicate graph node"):
        build_incremental_graph_revision(
            corrupted,
            IncrementalGraphChange(),
            author="fixture",
            created_at="2026-12-27T01:00:00Z",
        )

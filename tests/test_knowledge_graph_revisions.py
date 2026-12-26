from dataclasses import replace

import pytest

from knowledge_graph_revisions import (
    build_graph_revision,
    diff_graph_revisions,
    sign_graph_revision,
    verify_graph_revision,
    verify_signed_graph_revision,
)
from semantic_provenance_crypto import generate_ed25519_keypair


def _graph(nodes=None, edges=None, title="Graph"):
    return {
        "graph_id": "KG01",
        "title": title,
        "nodes": nodes or [],
        "edges": edges or [],
    }


def _revision(payload, *, parents=()):
    return build_graph_revision(
        graph_id="KG01",
        graph_schema_version="0.1.0",
        graph_payload=payload,
        author="test-researcher",
        created_at="2026-12-27T00:00:00Z",
        parent_revision_ids=parents,
    )


def test_revision_is_deterministic_and_uses_jcs_content_addressing():
    first = _revision({"b": 2, "a": 1, "nodes": [], "edges": []})
    second = _revision({"edges": [], "a": 1, "nodes": [], "b": 2})
    assert first.graph_digest == second.graph_digest
    assert first.revision_digest == second.revision_digest
    assert first.revision_id == first.revision_digest
    assert verify_graph_revision(first).valid


def test_revision_normalizes_parent_order_and_rejects_duplicates():
    parents = ("a" * 64, "b" * 64)
    first = _revision(_graph(), parents=parents)
    second = _revision(_graph(), parents=tuple(reversed(parents)))
    assert first.revision_digest == second.revision_digest
    with pytest.raises(ValueError, match="must be unique"):
        _revision(_graph(), parents=("a" * 64, "a" * 64))


def test_revision_rejects_malformed_parent_digest():
    with pytest.raises(ValueError, match="lowercase SHA-256"):
        _revision(_graph(), parents=("not-a-digest",))


def test_verification_detects_graph_payload_tampering():
    revision = _revision(_graph(nodes=[{"node_id": "n1", "label": "Original"}]))
    tampered = replace(
        revision,
        graph_payload=_graph(nodes=[{"node_id": "n1", "label": "Changed"}]),
    )
    report = verify_graph_revision(tampered)
    assert not report.valid
    assert "GRAPH_DIGEST_MISMATCH" in report.errors


def test_semantic_diff_classifies_node_and_edge_changes():
    base = _revision(_graph(
        nodes=[
            {"node_id": "n1", "label": "One"},
            {"node_id": "n2", "label": "Two"},
        ],
        edges=[
            {"edge_id": "e1", "source": "n1", "target": "n2", "relation": "links"},
            {"edge_id": "e2", "source": "n2", "target": "n1", "relation": "back"},
        ],
    ))
    target = _revision(_graph(
        nodes=[
            {"node_id": "n1", "label": "One updated"},
            {"node_id": "n3", "label": "Three"},
        ],
        edges=[
            {"edge_id": "e1", "source": "n1", "target": "n3", "relation": "links"},
            {"edge_id": "e3", "source": "n3", "target": "n1", "relation": "new"},
        ],
        title="Updated graph",
    ), parents=(base.revision_id,))
    diff = diff_graph_revisions(base, target)
    assert diff.added_node_ids == ("n3",)
    assert diff.removed_node_ids == ("n2",)
    assert diff.changed_node_ids == ("n1",)
    assert diff.added_edge_ids == ("e3",)
    assert diff.removed_edge_ids == ("e2",)
    assert diff.changed_edge_ids == ("e1",)
    assert diff.changed_graph_fields == ("title",)
    assert not diff.is_empty


def test_semantic_diff_is_empty_for_equivalent_graph_payloads():
    base = _revision(_graph(nodes=[{"node_id": "n1"}]))
    target = _revision(_graph(nodes=[{"node_id": "n1"}]), parents=(base.revision_id,))
    assert diff_graph_revisions(base, target).is_empty


def test_semantic_diff_rejects_different_graphs_and_invalid_revisions():
    base = _revision(_graph())
    other = build_graph_revision(
        graph_id="KG03",
        graph_schema_version="0.1.0",
        graph_payload={"nodes": [], "edges": []},
        author="test-researcher",
        created_at="2026-12-27T00:00:00Z",
    )
    with pytest.raises(ValueError, match="same graph_id"):
        diff_graph_revisions(base, other)
    tampered = replace(base, revision_digest="0" * 64, revision_id="0" * 64)
    with pytest.raises(ValueError, match="invalid graph revision"):
        diff_graph_revisions(base, tampered)


def test_semantic_diff_rejects_duplicate_node_and_edge_ids():
    duplicate_nodes = _revision(_graph(nodes=[
        {"node_id": "same"}, {"node_id": "same"}
    ]))
    with pytest.raises(ValueError, match="duplicate graph node"):
        diff_graph_revisions(duplicate_nodes, duplicate_nodes)

    duplicate_edges = _revision(_graph(edges=[
        {"edge_id": "same", "source": "a", "target": "b", "relation": "r"},
        {"edge_id": "same", "source": "b", "target": "a", "relation": "r"},
    ]))
    with pytest.raises(ValueError, match="duplicate graph edge"):
        diff_graph_revisions(duplicate_edges, duplicate_edges)


def test_signed_graph_revision_verifies_with_trusted_key():
    private_key, public_key = generate_ed25519_keypair()
    revision = _revision(_graph(nodes=[{"node_id": "n1"}]))
    signed = sign_graph_revision(
        revision,
        private_key_pem=private_key,
        public_key_pem=public_key,
        key_id="research-key-1",
    )
    trusted = {"research-key-1": signed.signature.public_key_fingerprint}
    result = verify_signed_graph_revision(signed, trusted_keys=trusted)
    assert result.valid
    assert result.provenance_binding_valid
    assert result.signature_verification.trusted


def test_signed_graph_revision_distinguishes_valid_untrusted_signature():
    private_key, public_key = generate_ed25519_keypair()
    signed = sign_graph_revision(
        _revision(_graph()),
        private_key_pem=private_key,
        public_key_pem=public_key,
        key_id="unregistered-key",
    )
    result = verify_signed_graph_revision(signed)
    assert not result.valid
    assert result.signature_verification.valid
    assert not result.signature_verification.trusted
    permissive = verify_signed_graph_revision(signed, require_trusted=False)
    assert permissive.valid


def test_signed_graph_revision_rejects_tampered_revision():
    private_key, public_key = generate_ed25519_keypair()
    signed = sign_graph_revision(
        _revision(_graph(nodes=[{"node_id": "n1"}])),
        private_key_pem=private_key,
        public_key_pem=public_key,
        key_id="research-key-1",
    )
    tampered_revision = replace(
        signed.revision,
        graph_payload=_graph(nodes=[{"node_id": "n1", "tampered": True}]),
    )
    tampered = replace(signed, revision=tampered_revision)
    result = verify_signed_graph_revision(
        tampered,
        trusted_keys={"research-key-1": signed.signature.public_key_fingerprint},
    )
    assert not result.valid
    assert not result.revision_verification.valid
    assert not result.provenance_binding_valid


def test_semantic_diff_reports_graph_schema_version_change():
    base = _revision(_graph())
    target = build_graph_revision(
        graph_id="KG01",
        graph_schema_version="0.2.0",
        graph_payload=_graph(),
        author="test-researcher",
        created_at="2026-12-27T00:00:00Z",
        parent_revision_ids=(base.revision_id,),
    )
    diff = diff_graph_revisions(base, target)
    assert diff.changed_graph_fields == ("@graph_schema_version",)
    assert not diff.is_empty



def test_semantic_diff_uses_stable_triple_identity_when_edge_id_is_absent():
    base = _revision(_graph(edges=[
        {"source": "n1", "target": "n2", "relation": "supports", "weight": 1}
    ]))
    target = _revision(_graph(edges=[
        {"source": "n1", "target": "n2", "relation": "supports", "weight": 2}
    ]), parents=(base.revision_id,))
    diff = diff_graph_revisions(base, target)
    assert diff.added_edge_ids == ()
    assert diff.removed_edge_ids == ()
    assert len(diff.changed_edge_ids) == 1
    assert diff.changed_edge_ids[0].startswith("triple:")


def test_semantic_diff_reports_added_and_removed_graph_level_fields():
    base = _revision({"nodes": [], "edges": [], "retired_field": "old"})
    target = _revision({"nodes": [], "edges": [], "new_field": "new"},
                       parents=(base.revision_id,))
    diff = diff_graph_revisions(base, target)
    assert diff.changed_graph_fields == ("new_field", "retired_field")


def test_semantic_diff_does_not_mutate_revision_payloads():
    from copy import deepcopy

    base_payload = _graph(nodes=[{"node_id": "n1", "metadata": {"rank": 1}}])
    target_payload = _graph(nodes=[{"node_id": "n1", "metadata": {"rank": 2}}])
    base = _revision(base_payload)
    target = _revision(target_payload, parents=(base.revision_id,))
    base_before = deepcopy(base.graph_payload)
    target_before = deepcopy(target.graph_payload)
    diff_graph_revisions(base, target)
    assert base.graph_payload == base_before
    assert target.graph_payload == target_before

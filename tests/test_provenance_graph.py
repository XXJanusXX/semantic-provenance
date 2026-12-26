from datetime import UTC, datetime

from provenance_graph import (
    EvidenceItem,
    ProvenanceGraphNode,
    build_graph_node,
    build_signed_evidence_bundle,
    validate_provenance_graph,
    verify_signed_evidence_bundle,
)
from semantic_provenance import build_provenance_record
from semantic_provenance_crypto import generate_ed25519_keypair, sign_provenance_record


def _record(record_id, previous=None):
    return build_provenance_record(
        record_id=record_id,
        activity="transform",
        input_value={"id": record_id},
        output_value={"id": record_id, "out": True},
        agent="test-agent",
        previous_record=previous,
        created_at=datetime(2026, 1, 1, tzinfo=UTC),
    )


def test_graph_supports_fork_and_merge_topology():
    root = _record("root")
    left = _record("left", root)
    right = _record("right", root)
    merged = build_provenance_record(
        record_id="merged",
        activity="merge",
        input_value={"id": "left"},
        output_value={"id": "merged"},
        agent="test-agent",
        previous_record=left,
        metadata={"parent_digests": [right.record_digest]},
        created_at=datetime(2026, 1, 1, tzinfo=UTC),
    )
    nodes = [
        build_graph_node(root),
        build_graph_node(left),
        build_graph_node(right, parent_digests=(root.record_digest,)),
        build_graph_node(
            merged,
            parent_digests=(left.record_digest, right.record_digest),
        ),
    ]
    assert validate_provenance_graph(nodes).valid


def test_graph_rejects_missing_parent_and_cycle():
    node = ProvenanceGraphNode("a", "a" * 64, ("b" * 64,))
    assert not validate_provenance_graph([node]).valid
    cycle_a = ProvenanceGraphNode("a", "a" * 64, ("b" * 64,))
    cycle_b = ProvenanceGraphNode("b", "b" * 64, ("a" * 64,))
    errors = validate_provenance_graph([cycle_a, cycle_b]).errors
    assert any("cycle" in error for error in errors)


def test_graph_rejects_duplicate_record_ids():
    nodes = [
        ProvenanceGraphNode("same", "a" * 64, ()),
        ProvenanceGraphNode("same", "b" * 64, ()),
    ]
    errors = validate_provenance_graph(nodes).errors
    assert any("duplicate record ID" in error for error in errors)


def test_signed_evidence_bundle_verifies_with_trusted_key():
    private, public = generate_ed25519_keypair()
    record = _record("signed")
    envelope = sign_provenance_record(record, private_key_pem=private, key_id="key-1")
    item = EvidenceItem(record, (), envelope, public)
    bundle = build_signed_evidence_bundle("bundle-1", [item])
    result = verify_signed_evidence_bundle(
        bundle,
        trusted_keys={"key-1": envelope.public_key_fingerprint},
    )
    assert result.valid
    assert result.bundle_digest_valid


def test_signed_evidence_bundle_rejects_tampered_bundle_digest():
    from dataclasses import replace

    private, public = generate_ed25519_keypair()
    record = _record("signed")
    envelope = sign_provenance_record(record, private_key_pem=private, key_id="key-1")
    bundle = build_signed_evidence_bundle(
        "bundle-1", [EvidenceItem(record, (), envelope, public)]
    )
    tampered = replace(bundle, bundle_id="changed")
    result = verify_signed_evidence_bundle(
        tampered,
        trusted_keys={"key-1": envelope.public_key_fingerprint},
    )
    assert not result.valid
    assert not result.bundle_digest_valid


def test_graph_rejects_parent_edges_not_committed_by_record():
    root = _record("root")
    child = _record("child", root)
    try:
        build_graph_node(child, parent_digests=("f" * 64,))
    except ValueError as exc:
        assert "signed provenance payload" in str(exc)
    else:
        raise AssertionError("unsigned graph edge must be rejected")



def test_signed_evidence_bundle_rejects_empty_inventory():
    from dataclasses import replace

    from provenance_graph import _bundle_payload
    from semantic_provenance import sha256_digest

    private, public = generate_ed25519_keypair()
    record = _record("signed")
    envelope = sign_provenance_record(record, private_key_pem=private, key_id="key-1")
    bundle = build_signed_evidence_bundle(
        "bundle-1", [EvidenceItem(record, (), envelope, public)]
    )
    empty_nodes = ()
    empty_evidence = ()
    empty_digest = sha256_digest(_bundle_payload("bundle-1", empty_nodes, empty_evidence))
    empty_bundle = replace(
        bundle, nodes=empty_nodes, evidence=empty_evidence, bundle_digest=empty_digest
    )
    result = verify_signed_evidence_bundle(empty_bundle, trusted_keys={})
    assert not result.valid

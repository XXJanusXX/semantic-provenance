import math
from dataclasses import replace

import pytest

from annotation import AnnotationVote, cohen_kappa
from provenance_graph import (
    EvidenceItem,
    build_signed_evidence_bundle,
    verify_signed_evidence_bundle,
)
from semantic_paths import parse_semantic_path, resolve_semantic_path
from semantic_provenance import InvariantStatus, build_provenance_record
from semantic_provenance_crypto import generate_ed25519_keypair, sign_provenance_record
from semantic_reconciliation import reconcile_semantic_records, SemanticChangeType
from sap_contract import (
    EndpointSpec,
    EndpointStatistic,
    create_sap_plan,
    freeze_sap_plan,
    run_sap_analysis,
)
from trust_store import (
    KeyLifecycleStatus,
    create_trust_store,
    change_key_status,
)
from datetime import UTC, datetime


def test_single_quoted_unicode_and_escaped_path_properties():
    payload = {"café": {"a'b": {"slash\\key": 7}}}
    path = "$['café'][\"a'b\"]['slash\\\\key']"
    assert parse_semantic_path("$['café']") == ("café",)
    assert resolve_semantic_path(payload, path).value == 7


def test_reconciliation_rejects_duplicate_ids_instead_of_overwriting():
    source = {
        "entities": [
            {"id": "e1", "label": "first"},
            {"id": "e1", "label": "second"},
        ]
    }
    with pytest.raises(ValueError, match="duplicate semantic item ID"):
        reconcile_semantic_records(source, {"entities": []})


def test_decimal_unit_conversion_avoids_binary_float_comparison():
    source = {
        "quantities": [
            {"id": "q1", "value": 0.3, "unit": "m", "dimension": "length"}
        ]
    }
    target = {
        "quantities": [
            {"id": "q1", "value": 30, "unit": "cm", "dimension": "length"}
        ]
    }
    report = reconcile_semantic_records(source, target)
    assert report.changes[0].change_type is SemanticChangeType.UNIT_CONVERSION


def test_cohen_kappa_rejects_duplicate_votes_and_same_annotator():
    duplicate = [
        AnnotationVote("c1", "i1", "a1", InvariantStatus.PASS),
        AnnotationVote("c1", "i1", "a1", InvariantStatus.FAIL),
    ]
    other = [AnnotationVote("c1", "i1", "a2", InvariantStatus.PASS)]
    with pytest.raises(ValueError, match="duplicate annotation vote"):
        cohen_kappa(duplicate, other)
    same_annotator = [AnnotationVote("c1", "i1", "a1", InvariantStatus.PASS)]
    with pytest.raises(ValueError, match="distinct annotators"):
        cohen_kappa(same_annotator, same_annotator)


def _sap():
    return create_sap_plan(
        plan_id="hardening-sap",
        version="0.1.0",
        endpoints=[
            EndpointSpec(
                "H1", "H1", "PRIMARY", "paired difference", "eligible cases",
                "paired-v1", "predeclared", "primary", 0.05, 0.95,
            )
        ],
    )


def test_sap_rejects_nonfinite_p_values_and_observation_count_mismatch():
    with pytest.raises(ValueError, match="finite"):
        from sap_contract import adjust_p_values

        adjust_p_values({"H1": math.nan}, method="HOLM")

    frozen = freeze_sap_plan(
        _sap(),
        approval_reference="test-fixture-only",
        frozen_at="2026-01-01T00:00:00Z",
    )

    def wrong_n(data, endpoint):
        return EndpointStatistic(
            endpoint.endpoint_id, 1, 0.2, (0.1, 0.3), 0.01,
            endpoint.analysis_method, {},
        )

    with pytest.raises(ValueError, match="sample size must match"):
        run_sap_analysis(
            frozen,
            observations={"H1": [1, 2]},
            methods={"paired-v1": wrong_n},
        )


def test_sap_rejects_nonfinite_statistical_outputs():
    frozen = freeze_sap_plan(
        _sap(),
        approval_reference="test-fixture-only",
        frozen_at="2026-01-01T00:00:00Z",
    )

    def nonfinite(data, endpoint):
        return EndpointStatistic(
            endpoint.endpoint_id, len(data), math.inf, (0.1, 0.3), 0.01,
            endpoint.analysis_method, {},
        )

    with pytest.raises(ValueError, match="non-finite"):
        run_sap_analysis(
            frozen,
            observations={"H1": [1]},
            methods={"paired-v1": nonfinite},
        )


def test_trust_store_rejects_lifecycle_transition_from_non_active_key():
    now = datetime(2026, 1, 1, tzinfo=UTC)
    store = create_trust_store(
        key_id="key-1", fingerprint="a" * 64, created_at=now
    )
    revoked = change_key_status(
        store,
        key_id="key-1",
        status=KeyLifecycleStatus.REVOKED,
        reason="test revocation",
    )
    with pytest.raises(ValueError, match="only an ACTIVE key"):
        change_key_status(
            revoked,
            key_id="key-1",
            status=KeyLifecycleStatus.COMPROMISED,
            reason="second transition",
        )


def test_signed_bundle_verification_rejects_duplicate_evidence_inventory():
    private, public = generate_ed25519_keypair()
    record = build_provenance_record(
        record_id="bundle-record",
        activity="transform",
        input_value={"x": 1},
        output_value={"x": 2},
        agent="test-agent",
        created_at=datetime(2026, 1, 1, tzinfo=UTC),
    )
    envelope = sign_provenance_record(
        record, private_key_pem=private, key_id="key-1"
    )
    item = EvidenceItem(record, (), envelope, public)
    bundle = build_signed_evidence_bundle("bundle-1", [item])
    duplicated = replace(bundle, evidence=(item, item))
    result = verify_signed_evidence_bundle(
        duplicated,
        trusted_keys={"key-1": envelope.public_key_fingerprint},
    )
    assert not result.valid


def test_replication_preflight_requires_hash_pinned_lockfile(tmp_path):
    from replication_preflight import verify_replication_inputs
    from test_replication_preflight import _fixtures

    root, lock = _fixtures(tmp_path)
    lock.write_text("example-package==1.0.0\\n", encoding="utf-8")
    with pytest.raises(ValueError, match="package hashes"):
        verify_replication_inputs(
            dataset_manifest=root / "dataset.json",
            experiment_manifest=root / "experiment.json",
            sap_plan=root / "sap.json",
            environment_lock=lock,
            container_image="python:3.13-slim@sha256:" + "d" * 64,
            current_revision="b" * 40,
        )

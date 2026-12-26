import json
from pathlib import Path

import pytest

from replication_preflight import verify_replication_inputs
from semantic_provenance import sha256_digest


def _write_hashed(path: Path, payload: dict, key: str):
    document = dict(payload)
    document[key] = sha256_digest(payload)
    path.write_text(json.dumps(document), encoding="utf-8")
    return document


def _fixtures(tmp_path):
    dataset_payload = {
        "schema_version": "0.1.0",
        "dataset_id": "dataset-1",
        "dataset_version": "1.0.0",
        "license_id": "CC-BY-4.0",
        "source_citations": [],
        "case_ids": ["case-1"],
        "case_digests": [["case-1", "a" * 64]],
    }
    dataset = _write_hashed(tmp_path / "dataset.json", dataset_payload, "manifest_digest")
    experiment_payload = {
        "schema_version": "0.1.0",
        "experiment_id": "exp-1",
        "protocol_version": "1.0",
        "sap_version": "1.0",
        "code_revision": "b" * 40,
        "dataset_digest": dataset["manifest_digest"],
        "condition_id": "B0",
        "environment": {"python": "3.13"},
        "seed": 1,
        "created_at": "2026-01-01T00:00:00Z",
    }
    _write_hashed(tmp_path / "experiment.json", experiment_payload, "manifest_digest")
    sap_payload = {
        "schema_version": "0.1.0",
        "plan_id": "sap-1",
        "version": "1.0",
        "status": "FROZEN",
        "endpoints": [
            {
                "endpoint_id": "H1",
                "hypothesis_id": "H1",
                "role": "PRIMARY",
                "estimand": "paired difference",
                "population": "benchmark cases",
                "analysis_method": "method-v1",
                "missing_data_rule": "retain missing",
                "multiplicity_family": "primary",
                "alpha": 0.05,
                "confidence_level": 0.95,
            }
        ],
        "multiplicity_method": "HOLM",
        "approval_reference": "approval-1",
        "frozen_at": "2026-01-01T00:00:00Z",
    }
    _write_hashed(tmp_path / "sap.json", sap_payload, "plan_digest")
    lock = tmp_path / "requirements.lock.txt"
    lock.write_text("example-package==1.0.0 --hash=sha256:" + "c" * 64, encoding="utf-8")
    return tmp_path, lock


def test_replication_preflight_accepts_consistent_pinned_inputs(tmp_path):
    root, lock = _fixtures(tmp_path)
    result = verify_replication_inputs(
        dataset_manifest=root / "dataset.json",
        experiment_manifest=root / "experiment.json",
        sap_plan=root / "sap.json",
        environment_lock=lock,
        container_image="python:3.13-slim@sha256:" + "d" * 64,
        current_revision="b" * 40,
    )
    assert result["dataset_digest"]
    assert result["environment_lock_sha256"]


def test_replication_preflight_rejects_mismatched_revision(tmp_path):
    root, lock = _fixtures(tmp_path)
    with pytest.raises(ValueError, match="code revision"):
        verify_replication_inputs(
            dataset_manifest=root / "dataset.json",
            experiment_manifest=root / "experiment.json",
            sap_plan=root / "sap.json",
            environment_lock=lock,
            container_image="python:3.13-slim@sha256:" + "d" * 64,
            current_revision="e" * 40,
        )


def test_replication_preflight_rejects_mutated_manifest_and_tag_only_image(tmp_path):
    root, lock = _fixtures(tmp_path)
    dataset = root / "dataset.json"
    document = json.loads(dataset.read_text(encoding="utf-8"))
    document["dataset_id"] = "tampered"
    dataset.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(ValueError, match="digest"):
        verify_replication_inputs(
            dataset_manifest=dataset,
            experiment_manifest=root / "experiment.json",
            sap_plan=root / "sap.json",
            environment_lock=lock,
            container_image="python:3.13-slim",
            current_revision="b" * 40,
        )

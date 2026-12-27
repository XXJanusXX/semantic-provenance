"""Tests for fail-closed replication input and environment validation."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from replication_preflight import verify_replication_inputs
from semantic_provenance import sha256_digest

REVISION = "b" * 40
IMAGE = "python:3.13-slim@sha256:" + "d" * 64
LOCK_HASH = "c" * 64


def _write_hashed(path: Path, payload: dict, key: str) -> dict:
    document = dict(payload)
    document[key] = sha256_digest(payload)
    path.write_text(json.dumps(document), encoding="utf-8")
    return document


def _fixtures(tmp_path: Path) -> tuple[Path, Path]:
    source_register = {
        "schema_version": "0.1.0",
        "sources": [{
            "source_id": "SYNTHETIC_FIXTURES",
            "citation": "Synthetic fixtures generated for preflight tests.",
            "status": "synthetic-fixture",
        }],
    }
    (tmp_path / "source-register.json").write_text(
        json.dumps(source_register), encoding="utf-8"
    )
    dataset_payload = {
        "schema_version": "0.1.0",
        "dataset_id": "synthetic-dataset",
        "dataset_version": "1.0.0",
        "license_id": "Apache-2.0",
        "source_citations": ["Synthetic fixtures generated for preflight tests."],
        "source_references": [{
            "source_id": "SYNTHETIC_FIXTURES",
            "record_id": "synthetic://preflight/case-1",
            "citation": "Synthetic fixtures generated for preflight tests.",
        }],
        "source_registry_digest": sha256_digest(source_register),
        "case_ids": ["synthetic-case-1"],
        "case_digests": [["synthetic-case-1", "a" * 64]],
    }
    dataset = _write_hashed(
        tmp_path / "dataset.json", dataset_payload, "manifest_digest"
    )
    experiment_payload = {
        "schema_version": "0.1.0",
        "experiment_id": "synthetic-experiment",
        "protocol_version": "1.0",
        "sap_version": "1.0",
        "code_revision": REVISION,
        "dataset_digest": dataset["manifest_digest"],
        "condition_id": "B0",
        "environment": {"python": "3.13"},
        "seed": 1,
        "created_at": "2026-01-01T00:00:00Z",
    }
    _write_hashed(
        tmp_path / "experiment.json", experiment_payload, "manifest_digest"
    )
    sap_payload = {
        "schema_version": "0.1.0",
        "plan_id": "synthetic-sap",
        "version": "1.0",
        "status": "FROZEN",
        "endpoints": [
            {
                "endpoint_id": "H1",
                "hypothesis_id": "H1",
                "role": "PRIMARY",
                "estimand": "synthetic paired difference",
                "population": "synthetic benchmark cases",
                "analysis_method": "synthetic-method-v1",
                "missing_data_rule": "retain missing",
                "multiplicity_family": "primary",
                "alpha": 0.05,
                "confidence_level": 0.95,
            }
        ],
        "multiplicity_method": "HOLM",
        "approval_reference": "synthetic-test-reference",
        "frozen_at": "2026-01-01T00:00:00Z",
    }
    _write_hashed(tmp_path / "sap.json", sap_payload, "plan_digest")
    lock = tmp_path / "requirements.lock.txt"
    lock.write_text(
        f"example-package==1.0.0 --hash=sha256:{LOCK_HASH}\n",
        encoding="utf-8",
    )
    return tmp_path, lock


def _verify(root: Path, lock: Path, **overrides):
    arguments = {
        "dataset_manifest": root / "dataset.json",
        "experiment_manifest": root / "experiment.json",
        "sap_plan": root / "sap.json",
        "environment_lock": lock,
        "container_image": IMAGE,
        "current_revision": REVISION,
        "source_register": root / "source-register.json",
    }
    arguments.update(overrides)
    return verify_replication_inputs(**arguments)


def _init_git_repo(root: Path, *, tracked_lock: Path | None = None) -> None:
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(
        ["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True
    )
    subprocess.run(
        ["git", "config", "user.name", "Synthetic Test"], cwd=root, check=True
    )
    if tracked_lock is not None:
        subprocess.run(
            ["git", "add", str(tracked_lock.relative_to(root))], cwd=root, check=True
        )
        subprocess.run(
            ["git", "commit", "-qm", "Add synthetic lockfile"], cwd=root, check=True
        )


def test_replication_preflight_accepts_consistent_synthetic_inputs(
    tmp_path: Path,
) -> None:
    root, lock = _fixtures(tmp_path)
    result = _verify(root, lock)
    assert result["preflight_scope"] == "integrity-and-reproducibility-checks-only-not-research-authorization"
    assert result["dataset_digest"]
    assert result["environment_lock_sha256"]
    assert result["code_revision"] == REVISION


def test_replication_preflight_rejects_mismatched_revision(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    with pytest.raises(ValueError, match="code revision"):
        _verify(root, lock, current_revision="e" * 40)


def test_replication_preflight_rejects_dataset_digest_mismatch(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    experiment_path = root / "experiment.json"
    experiment = json.loads(experiment_path.read_text(encoding="utf-8"))
    experiment["dataset_digest"] = "f" * 64
    payload = {key: value for key, value in experiment.items() if key != "manifest_digest"}
    _write_hashed(experiment_path, payload, "manifest_digest")
    with pytest.raises(ValueError, match="different dataset"):
        _verify(root, lock)


def test_replication_preflight_rejects_mutated_manifest(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    dataset_path = root / "dataset.json"
    document = json.loads(dataset_path.read_text(encoding="utf-8"))
    document["dataset_id"] = "tampered"
    dataset_path.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(ValueError, match="digest"):
        _verify(root, lock)


def test_replication_preflight_rejects_non_frozen_sap(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    sap_path = root / "sap.json"
    document = json.loads(sap_path.read_text(encoding="utf-8"))
    document["status"] = "DRAFT"
    payload = {key: value for key, value in document.items() if key != "plan_digest"}
    _write_hashed(sap_path, payload, "plan_digest")
    with pytest.raises(ValueError, match="frozen"):
        _verify(root, lock)


def test_replication_preflight_rejects_tag_only_container_image(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    with pytest.raises(ValueError, match="immutable sha256"):
        _verify(root, lock, container_image="python:3.13-slim")


def test_replication_preflight_rejects_missing_and_empty_lockfiles(
    tmp_path: Path,
) -> None:
    root, lock = _fixtures(tmp_path)
    with pytest.raises(ValueError, match="environment lock"):
        _verify(root, root / "missing.lock")
    lock.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="environment lock"):
        _verify(root, lock)


def test_lockfile_requires_exact_package_pins(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    lock.write_text(f"example-package>=1.0.0 --hash=sha256:{LOCK_HASH}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="exact package version pins"):
        _verify(root, lock)


def test_lockfile_requires_a_hash_for_every_pinned_package(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    lock.write_text(
        f"first-package==1.0.0 --hash=sha256:{LOCK_HASH}\n"
        "second-package==2.0.0\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="every pinned package"):
        _verify(root, lock)


@pytest.mark.parametrize(
    "hash_token",
    ["sha256:abc", "sha256:" + "g" * 64, "sha512:" + "a" * 128, "sha256:"],
)
def test_lockfile_rejects_malformed_hashes(tmp_path: Path, hash_token: str) -> None:
    root, lock = _fixtures(tmp_path)
    lock.write_text(f"example-package==1.0.0 --hash={hash_token}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="invalid SHA-256 hash"):
        _verify(root, lock)


def test_lockfile_accepts_hash_on_continuation_line(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    lock.write_text(
        "example-package==1.0.0 \\\n"
        f"    --hash=sha256:{LOCK_HASH}\n",
        encoding="utf-8",
    )
    assert _verify(root, lock)["environment_lock_sha256"]


def test_committed_clean_lockfile_passes_git_preflight(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root, lock = _fixtures(tmp_path)
    _init_git_repo(root, tracked_lock=lock)
    monkeypatch.chdir(root)
    result = _verify(root, lock, require_committed_lock=True)
    assert result["environment_lock_sha256"]


def test_untracked_lockfile_fails_git_preflight(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root, lock = _fixtures(tmp_path)
    _init_git_repo(root)
    monkeypatch.chdir(root)
    with pytest.raises(ValueError, match="tracked by Git"):
        _verify(root, lock, require_committed_lock=True)


def test_modified_lockfile_fails_git_preflight(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root, lock = _fixtures(tmp_path)
    _init_git_repo(root, tracked_lock=lock)
    lock.write_text(
        f"example-package==1.0.1 --hash=sha256:{LOCK_HASH}\n", encoding="utf-8"
    )
    monkeypatch.chdir(root)
    with pytest.raises(ValueError, match="committed and clean"):
        _verify(root, lock, require_committed_lock=True)


def test_lockfile_outside_git_repository_fails_preflight(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root, lock = _fixtures(tmp_path)
    _init_git_repo(root)
    outside_lock = tmp_path.parent / f"{tmp_path.name}-outside.lock"
    outside_lock.write_text(
        f"example-package==1.0.0 --hash=sha256:{LOCK_HASH}\n", encoding="utf-8"
    )
    monkeypatch.chdir(root)
    with pytest.raises(ValueError, match="inside the Git repository"):
        _verify(root, outside_lock, require_committed_lock=True)


def test_committed_lock_check_requires_git_repository(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root, lock = _fixtures(tmp_path)
    monkeypatch.chdir(root)
    with pytest.raises(ValueError, match="requires a Git repository"):
        _verify(root, lock, require_committed_lock=True)



def test_replication_preflight_rejects_unregistered_or_changed_source_register(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    register_path = root / "source-register.json"
    register = json.loads(register_path.read_text(encoding="utf-8"))
    register["sources"][0]["source_id"] = "CHANGED_SOURCE"
    register_path.write_text(json.dumps(register), encoding="utf-8")
    with pytest.raises(ValueError, match="source register digest"):
        _verify(root, lock)


def test_replication_preflight_rejects_duplicate_source_references(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    dataset_path = root / "dataset.json"
    dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
    payload = {key: value for key, value in dataset.items() if key != "manifest_digest"}
    duplicate = dict(payload["source_references"][0])
    duplicate["citation"] = "A conflicting citation for the same source record."
    payload["source_references"].append(duplicate)
    payload["source_citations"].append(duplicate["citation"])
    _write_hashed(dataset_path, payload, "manifest_digest")
    with pytest.raises(ValueError, match="contain duplicates"):
        _verify(root, lock)


def test_replication_preflight_rejects_unregistered_source_id(tmp_path: Path) -> None:
    root, lock = _fixtures(tmp_path)
    dataset_path = root / "dataset.json"
    dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
    payload = {key: value for key, value in dataset.items() if key != "manifest_digest"}
    payload["source_references"][0]["source_id"] = "NOT_REGISTERED"
    _write_hashed(dataset_path, payload, "manifest_digest")
    with pytest.raises(ValueError, match="unregistered source"):
        _verify(root, lock)

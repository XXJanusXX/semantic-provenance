import hashlib
import json
import subprocess
from pathlib import Path

from scripts.verify_lens_evidence_provenance import verify


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def test_verifies_git_blob_sha256_and_path_ref(tmp_path):
    repo = tmp_path / "source"
    repo.mkdir()
    git(repo, "init")
    git(repo, "config", "user.email", "test@example.invalid")
    git(repo, "config", "user.name", "Test")
    artifact = repo / "fixture.json"
    artifact.write_text('{"case": 1}\n', encoding="utf-8")
    git(repo, "add", "fixture.json")
    git(repo, "commit", "-m", "fixture")
    commit = git(repo, "rev-parse", "HEAD")
    blob = git(repo, "rev-parse", "HEAD:fixture.json")
    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()

    register = {
        "records": [{
            "evidence_id": "TEST",
            "execution_commit": commit,
            "artifacts": [{
                "role": "fixture", "path": "fixture.json",
                "git_blob_sha": blob, "sha256": digest,
            }],
        }]
    }
    report = verify(register, repo)
    assert report["summary"]["passed"] is True
    assert report["summary"]["verified"] == 1
    assert report["records"][0]["artifacts"][0]["path_ref"] == commit


def test_detects_sha256_mismatch(tmp_path):
    repo = tmp_path / "source"
    repo.mkdir()
    git(repo, "init")
    git(repo, "config", "user.email", "test@example.invalid")
    git(repo, "config", "user.name", "Test")
    artifact = repo / "fixture.json"
    artifact.write_text('{"case": 1}\n', encoding="utf-8")
    git(repo, "add", "fixture.json")
    git(repo, "commit", "-m", "fixture")
    commit = git(repo, "rev-parse", "HEAD")
    blob = git(repo, "rev-parse", "HEAD:fixture.json")

    register = {
        "records": [{
            "evidence_id": "TEST",
            "execution_commit": commit,
            "artifacts": [{
                "role": "fixture", "path": "fixture.json",
                "git_blob_sha": blob, "sha256": "0" * 64,
            }],
        }]
    }
    report = verify(register, repo)
    assert report["summary"]["passed"] is False
    assert report["summary"]["sha256_mismatch"] == 1

#!/usr/bin/env python3
"""Verify externally referenced LENS evidence against a local Git object database.

The tool is deliberately read-only: it never checks out files, runs benchmark code,
or changes either repository. It verifies Git blob identity and, where recorded,
the SHA-256 digest of the blob's raw bytes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def git(repo: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def candidate_refs(record: dict[str, Any]) -> list[str]:
    keys = (
        "execution_commit",
        "provenance_capture_commit",
        "execution_commit_recorded_in_manifest",
        "package_commit_cited_in_reconciliation",
    )
    refs: list[str] = []
    for key in keys:
        value = record.get(key)
        if isinstance(value, str) and value and value not in refs:
            refs.append(value)
    return refs


def verify(register: dict[str, Any], repo: Path) -> dict[str, Any]:
    records_out: list[dict[str, Any]] = []
    for record in register.get("records", []):
        artifacts_out = []
        refs = candidate_refs(record)
        for artifact in record.get("artifacts", []):
            expected_blob = artifact.get("git_blob_sha")
            expected_sha256 = artifact.get("sha256")
            item = {
                "role": artifact.get("role"),
                "path": artifact.get("path"),
                "expected_git_blob_sha": expected_blob,
                "expected_sha256": expected_sha256,
                "path_ref": None,
                "status": "UNVERIFIED",
            }
            if not expected_blob:
                item["status"] = "NO_RECORDED_BLOB_SHA"
                artifacts_out.append(item)
                continue
            try:
                raw = git(repo, "cat-file", "blob", expected_blob)
            except subprocess.CalledProcessError:
                item["status"] = "MISSING_GIT_OBJECT"
                artifacts_out.append(item)
                continue

            actual_blob = hashlib.sha1(
                b"blob " + str(len(raw)).encode("ascii") + b"\\0" + raw
            ).hexdigest()
            actual_sha256 = hashlib.sha256(raw).hexdigest()
            item["actual_git_blob_sha"] = actual_blob
            item["actual_sha256"] = actual_sha256
            item["blob_sha_match"] = actual_blob == expected_blob
            item["sha256_match"] = (
                actual_sha256 == expected_sha256 if expected_sha256 else None
            )

            for ref in refs:
                try:
                    path_blob = git(repo, "rev-parse", "--verify", f"{ref}:{artifact['path']}").decode().strip()
                except (subprocess.CalledProcessError, KeyError):
                    continue
                if path_blob == expected_blob:
                    item["path_ref"] = ref
                    break

            if not item["blob_sha_match"]:
                item["status"] = "GIT_BLOB_MISMATCH"
            elif expected_sha256 and not item["sha256_match"]:
                item["status"] = "SHA256_MISMATCH"
            elif refs and item["path_ref"] is None:
                item["status"] = "BLOB_VERIFIED_PATH_REF_UNCONFIRMED"
            else:
                item["status"] = "VERIFIED"
            artifacts_out.append(item)

        records_out.append({
            "evidence_id": record.get("evidence_id"),
            "artifacts": artifacts_out,
        })

    statuses = [a["status"] for r in records_out for a in r["artifacts"]]
    failures = {"MISSING_GIT_OBJECT", "GIT_BLOB_MISMATCH", "SHA256_MISMATCH"}
    return {
        "schema_version": "1.0.0",
        "verification_mode": "READ_ONLY_GIT_OBJECT_AND_SHA256",
        "source_repository": str(repo.resolve()),
        "records": records_out,
        "summary": {
            "artifacts_total": len(statuses),
            "verified": statuses.count("VERIFIED"),
            "blob_verified_path_ref_unconfirmed": statuses.count("BLOB_VERIFIED_PATH_REF_UNCONFIRMED"),
            "missing_git_object": statuses.count("MISSING_GIT_OBJECT"),
            "sha256_mismatch": statuses.count("SHA256_MISMATCH"),
            "git_blob_mismatch": statuses.count("GIT_BLOB_MISMATCH"),
            "without_recorded_blob_sha": statuses.count("NO_RECORDED_BLOB_SHA"),
            "passed": not any(s in failures for s in statuses),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-repo", required=True, type=Path,
                        help="Path to a local clone of XXJanusXX/universal-language")
    parser.add_argument("--register", type=Path,
                        default=Path("evidence/external/universal-language/lens-evidence-provenance-v1.0.json"))
    parser.add_argument("--output", type=Path,
                        help="Optional JSON report path; stdout when omitted")
    args = parser.parse_args()

    if not (args.source_repo / ".git").exists():
        parser.error("--source-repo must point to a Git working tree")
    register = json.loads(args.register.read_text(encoding="utf-8"))
    report = verify(register, args.source_repo)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0 if report["summary"]["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

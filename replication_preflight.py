"""Fail-closed preflight for an independently reproducible research package."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Any

from semantic_provenance import sha256_digest


def _load_hashed_json(path: Path, digest_key: str) -> tuple[dict[str, Any], str]:
    document = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(document, dict):
        raise ValueError(f"{path} must contain a JSON object")
    declared = document.get(digest_key)
    payload = dict(document)
    payload.pop(digest_key, None)
    if not isinstance(declared, str) or sha256_digest(payload) != declared:
        raise ValueError(f"{path} digest verification failed")
    return document, declared


def verify_replication_inputs(
    *,
    dataset_manifest: Path,
    experiment_manifest: Path,
    sap_plan: Path,
    environment_lock: Path,
    container_image: str,
    current_revision: str,
    require_committed_lock: bool = False,
) -> dict[str, str]:
    dataset, dataset_digest = _load_hashed_json(dataset_manifest, "manifest_digest")
    experiment, _ = _load_hashed_json(experiment_manifest, "manifest_digest")
    sap, _ = _load_hashed_json(sap_plan, "plan_digest")

    if experiment.get("dataset_digest") != dataset_digest:
        raise ValueError("experiment manifest references a different dataset")
    if experiment.get("code_revision") != current_revision:
        raise ValueError("experiment code revision does not match the checked-out revision")
    if sap.get("status") != "FROZEN" or not sap.get("approval_reference"):
        raise ValueError("replication requires a frozen, externally approved SAP")
    if not re.fullmatch(r".+@sha256:[0-9a-f]{64}", container_image):
        raise ValueError("container image must be pinned by immutable sha256 digest")
    if not environment_lock.is_file() or not environment_lock.read_bytes().strip():
        raise ValueError("a non-empty, committed environment lock file is required")

    if require_committed_lock:
        root = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        try:
            relative_lock = environment_lock.resolve().relative_to(Path(root))
        except ValueError as exc:
            raise ValueError("environment lock must be inside the Git repository") from exc
        subprocess.run(
            ["git", "ls-files", "--error-unmatch", "--", str(relative_lock)],
            check=True,
            capture_output=True,
            text=True,
        )
        clean = subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", str(relative_lock)],
            check=False,
        )
        if clean.returncode != 0:
            raise ValueError("environment lock must be committed and clean at HEAD")

    lock_bytes = environment_lock.read_bytes()
    lock_text = lock_bytes.decode("utf-8")
    package_hashes: list[bool] = []
    for line in lock_text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0].isspace():
            if package_hashes and "--hash=sha256:" in line:
                package_hashes[-1] = True
            continue
        if re.match(r"^[A-Za-z0-9_.-]+(?:\[[A-Za-z0-9_,.-]+\])?==\S+", line):
            package_hashes.append("--hash=sha256:" in line)
    if not package_hashes:
        raise ValueError("environment lock must contain exact package version pins")
    if not all(package_hashes):
        raise ValueError("every pinned package must include at least one SHA-256 hash")
    lock_digest = hashlib.sha256(lock_bytes).hexdigest()
    return {
        "dataset_digest": dataset_digest,
        "experiment_digest": experiment["manifest_digest"],
        "sap_digest": sap["plan_digest"],
        "environment_lock_sha256": lock_digest,
        "code_revision": current_revision,
        "container_image": container_image,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-manifest", type=Path, required=True)
    parser.add_argument("--experiment-manifest", type=Path, required=True)
    parser.add_argument("--sap-plan", type=Path, required=True)
    parser.add_argument("--environment-lock", type=Path, required=True)
    parser.add_argument("--container-image", required=True)
    args = parser.parse_args()
    revision = subprocess.run(
        ["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()
    result = verify_replication_inputs(
        dataset_manifest=args.dataset_manifest,
        experiment_manifest=args.experiment_manifest,
        sap_plan=args.sap_plan,
        environment_lock=args.environment_lock,
        container_image=args.container_image,
        current_revision=revision,
        require_committed_lock=True,
    )
    print(json.dumps({"ready": True, **result}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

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

_PIN_PATTERN = re.compile(
    r"^[A-Za-z0-9_.-]+(?:\[[A-Za-z0-9_,.-]+\])?=="
    r"[A-Za-z0-9][A-Za-z0-9.!+_-]*(?:\s|\\|$)"
)
_HASH_PATTERN = re.compile(r"--hash=([^\s\\]*)")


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


def _validate_environment_lock(lock_text: str) -> None:
    """Require exact pins and at least one well-formed SHA-256 per package."""
    package_hashes: list[bool] = []
    current_package: int | None = None

    for line in lock_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if line[0].isspace():
            if current_package is None:
                continue
        else:
            if not _PIN_PATTERN.match(stripped):
                raise ValueError(
                    "environment lock must contain exact package version pins"
                )
            package_hashes.append(False)
            current_package = len(package_hashes) - 1

        for match in _HASH_PATTERN.finditer(line):
            hash_value = match.group(1)
            algorithm, separator, digest = hash_value.partition(":")
            if (
                not separator
                or algorithm != "sha256"
                or re.fullmatch(r"[0-9a-fA-F]{64}", digest) is None
            ):
                raise ValueError("environment lock contains an invalid SHA-256 hash")
            package_hashes[current_package] = True  # type: ignore[index]

        if "--hash=" in line and not _HASH_PATTERN.search(line):
            raise ValueError("environment lock contains an invalid SHA-256 hash")

    if not package_hashes:
        raise ValueError("environment lock must contain exact package version pins")
    if not all(package_hashes):
        raise ValueError("every pinned package must include at least one SHA-256 hash")


def verify_replication_inputs(
    *,
    dataset_manifest: Path,
    experiment_manifest: Path,
    sap_plan: Path,
    environment_lock: Path,
    container_image: str,
    current_revision: str,
    source_register: Path = Path("research/source-register.json"),
    require_committed_lock: bool = False,
) -> dict[str, str]:
    dataset, dataset_digest = _load_hashed_json(dataset_manifest, "manifest_digest")
    source_register_document = json.loads(source_register.read_text(encoding="utf-8"))
    if not isinstance(source_register_document, dict) or source_register_document.get("schema_version") != "0.1.0":
        raise ValueError("source register must be a version 0.1.0 JSON object")
    if dataset.get("source_registry_digest") != sha256_digest(source_register_document):
        raise ValueError("dataset manifest source register digest does not match the supplied register")
    entries = source_register_document.get("sources")
    if not isinstance(entries, list):
        raise ValueError("source register must contain a sources array")
    indexed: dict[str, dict[str, Any]] = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("source_id"), str):
            raise ValueError("source register contains an invalid entry")
        if entry["source_id"] in indexed:
            raise ValueError("source register contains duplicate source IDs")
        indexed[entry["source_id"]] = entry
    references = dataset.get("source_references")
    if not isinstance(references, list) or not references:
        raise ValueError("dataset manifest must contain source_references")
    reference_citations: set[str] = set()
    reference_keys: set[tuple[str, str, str]] = set()
    for reference in references:
        if not isinstance(reference, dict):
            raise ValueError("dataset source reference must be an object")
        source_id = reference.get("source_id")
        record_id = reference.get("record_id")
        citation = reference.get("citation")
        if not all(isinstance(value, str) and value.strip() for value in (source_id, record_id, citation)):
            raise ValueError("dataset source reference requires source_id, record_id and citation")
        reference_key = (source_id, record_id, citation)
        if reference_key in reference_keys:
            raise ValueError("dataset source references contain duplicates")
        reference_keys.add(reference_key)
        registered = indexed.get(source_id)
        if registered is None:
            raise ValueError(f"dataset references unregistered source: {source_id}")
        if registered.get("status") not in {"admitted", "synthetic-fixture"}:
            raise ValueError(f"dataset source is not admitted: {source_id}")
        if registered.get("citation") != citation:
            raise ValueError(f"dataset source citation mismatch: {source_id}")
        reference_citations.add(citation)
    declared_citations = dataset.get("source_citations")
    if (
        not isinstance(declared_citations, list)
        or not all(isinstance(item, str) and item.strip() for item in declared_citations)
        or len(declared_citations) != len(set(declared_citations))
        or sorted(reference_citations) != sorted(declared_citations)
    ):
        raise ValueError("dataset source citations do not match registered source references")
    experiment, _ = _load_hashed_json(experiment_manifest, "manifest_digest")
    sap, _ = _load_hashed_json(sap_plan, "plan_digest")

    if experiment.get("dataset_digest") != dataset_digest:
        raise ValueError("experiment manifest references a different dataset")
    if experiment.get("code_revision") != current_revision:
        raise ValueError("experiment code revision does not match the checked-out revision")
    if sap.get("status") != "FROZEN" or not sap.get("approval_reference"):
        raise ValueError("replication requires a frozen SAP declaration and approval reference; reference authenticity and execution authorization must be verified externally")
    if not re.fullmatch(r".+@sha256:[0-9a-f]{64}", container_image):
        raise ValueError("container image must be pinned by immutable sha256 digest")
    if not environment_lock.is_file() or not environment_lock.read_bytes().strip():
        raise ValueError("a non-empty, committed environment lock file is required")

    if require_committed_lock:
        try:
            root = subprocess.run(
                ["git", "rev-parse", "--show-toplevel"],
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
        except subprocess.CalledProcessError as exc:
            raise ValueError(
                "committed-lock verification requires a Git repository"
            ) from exc
        try:
            relative_lock = environment_lock.resolve().relative_to(Path(root))
        except ValueError as exc:
            raise ValueError("environment lock must be inside the Git repository") from exc
        try:
            subprocess.run(
                ["git", "ls-files", "--error-unmatch", "--", str(relative_lock)],
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as exc:
            raise ValueError("environment lock must be tracked by Git") from exc
        clean = subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", str(relative_lock)],
            check=False,
        )
        if clean.returncode != 0:
            raise ValueError("environment lock must be committed and clean at HEAD")

    lock_bytes = environment_lock.read_bytes()
    lock_text = lock_bytes.decode("utf-8")
    _validate_environment_lock(lock_text)
    lock_digest = hashlib.sha256(lock_bytes).hexdigest()
    return {
        "preflight_scope": "integrity-and-reproducibility-checks-only-not-research-authorization",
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
    parser.add_argument("--source-register", type=Path, default=Path("research/source-register.json"))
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
        source_register=args.source_register,
        require_committed_lock=True,
    )
    print(json.dumps({"ready": True, **result}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

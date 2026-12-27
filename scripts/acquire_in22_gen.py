
#!/usr/bin/env python3
"""Acquire a pinned copy of AI4Bharat/IN22-Gen and write integrity manifests.

The acquisition preserves a pinned Hugging Face repository snapshot separately
from the decoded datasets representation. It never commits dataset payloads.
Authenticate first with the Hugging Face CLI.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


DATASET_ID = "ai4bharat/IN22-Gen"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inventory_files(root: Path, relative_to: Path) -> list[dict[str, Any]]:
    """Inventory regular files without following symlinks."""
    records: list[dict[str, Any]] = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and not path.is_symlink():
            records.append(
                {
                    "path": path.relative_to(relative_to).as_posix(),
                    "size_bytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                }
            )
    return records


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/external/in22_gen"),
        help="Local output directory (default: data/external/in22_gen)",
    )
    parser.add_argument(
        "--revision",
        help="Optional exact Hugging Face commit SHA. If omitted, resolve current dataset HEAD.",
    )
    parser.add_argument(
        "--allow-existing",
        action="store_true",
        help="Allow an existing output directory only when empty.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    output: Path = args.output.expanduser().resolve()
    if output.exists() and (not args.allow_existing or any(output.iterdir())):
        print(
            f"Refusing to overwrite non-empty output directory: {output}\n"
            "Choose a new --output path or move the existing directory first.",
            file=sys.stderr,
        )
        return 2

    try:
        from datasets import load_dataset
        from huggingface_hub import HfApi, snapshot_download
    except ImportError as exc:
        print(
            "Missing acquisition dependencies. Install with: "
            "pip install -e '.[research]'",
            file=sys.stderr,
        )
        raise SystemExit(2) from exc

    try:
        info = HfApi().dataset_info(DATASET_ID, revision=args.revision)
    except Exception as exc:  # Provider surfaces gated/auth failures here.
        print(
            f"Could not access {DATASET_ID}. Confirm access approval and authenticate. "
            f"Provider response: {exc}",
            file=sys.stderr,
        )
        return 3

    revision = info.sha
    if not revision:
        print("Hugging Face did not return a resolved commit SHA; stopping.", file=sys.stderr)
        return 4

    print(f"Dataset: {DATASET_ID}")
    print(f"Resolved revision: {revision}")
    print(f"Local output: {output}")
    print("Downloading the pinned provider repository snapshot...")

    # A temporary sibling keeps normal access/download failures from leaving
    # an empty output directory that blocks the next ordinary retry.
    staging = output.with_name(f".{output.name}.staging")
    if staging.exists():
        if any(staging.iterdir()):
            print(
                f"Refusing to reuse non-empty staging directory: {staging}. "
                "Inspect or remove it manually.",
                file=sys.stderr,
            )
            return 6
        staging.rmdir()

    try:
        staging.mkdir(parents=True, exist_ok=False)
        provider_dir = staging / "provider_snapshot"
        snapshot_download(
            repo_id=DATASET_ID,
            repo_type="dataset",
            revision=revision,
            local_dir=str(provider_dir),
        )
        provider_files = inventory_files(provider_dir, staging)
        if not provider_files:
            raise RuntimeError("Pinned provider snapshot contains no regular files.")

        print("Loading dataset at the exact resolved revision...")
        dataset = load_dataset(DATASET_ID, revision=revision)
        data_dir = staging / "dataset"
        dataset.save_to_disk(str(data_dir))
        dataset_files = inventory_files(data_dir, staging)

        split_records: dict[str, dict[str, Any]] = {}
        for split_name, split in dataset.items():
            split_records[split_name] = {
                "rows": len(split),
                "features": {
                    name: str(feature) for name, feature in split.features.items()
                },
                "fingerprint": getattr(split, "_fingerprint", None),
            }

        manifest = {
            "dataset_id": DATASET_ID,
            "resolved_revision": revision,
            "provider_last_modified": (
                info.last_modified.isoformat() if info.last_modified else None
            ),
            "retrieved_at_utc": datetime.now(UTC).isoformat(),
            "license_metadata": info.card_data.license if info.card_data else None,
            "provider_snapshot": {
                "directory": "provider_snapshot",
                "files": provider_files,
                "total_files": len(provider_files),
                "total_bytes": sum(item["size_bytes"] for item in provider_files),
            },
            "decoded_dataset": {
                "directory": "dataset",
                "format": "Hugging Face datasets save_to_disk",
                "files": dataset_files,
                "total_files": len(dataset_files),
                "total_bytes": sum(item["size_bytes"] for item in dataset_files),
            },
            "splits": split_records,
            "admission_status": "PENDING_RESEARCHER_REVIEW",
            "notes": [
                "provider_snapshot preserves the pinned provider repository files.",
                "dataset is a separately decoded/serialized representation.",
                "Both inventories are SHA-256 hashed; neither is modified in place.",
                "This manifest records technical acquisition, not final dataset admission.",
                "Do not commit licensed/gated payloads unless redistribution is "
                "expressly permitted.",
            ],
        }

        manifest_path = staging / "acquisition-manifest.json"
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

        if output.exists():
            if any(output.iterdir()):
                raise FileExistsError(
                    f"Output directory became non-empty during acquisition: {output}"
                )
            output.rmdir()
        staging.rename(output)
    except Exception as exc:
        print(f"Acquisition failed; staged files remain at {staging}: {exc}", file=sys.stderr)
        return 5

    print("\nAcquisition completed.")
    print(f"Manifest: {output / 'acquisition-manifest.json'}")
    print(f"Provider files hashed: {len(provider_files)}")
    print(f"Decoded dataset files hashed: {len(dataset_files)}")
    print(f"Splits: {', '.join(split_records) or '(none)'}")
    for name, record in split_records.items():
        print(f"  {name}: {record['rows']} rows")
    print("Admission remains PENDING until the manifest and dataset pass documented checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

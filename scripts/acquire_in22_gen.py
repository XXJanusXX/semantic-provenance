#!/usr/bin/env python3
"""Acquire a pinned copy of AI4Bharat/IN22-Gen and write an integrity manifest.

This script downloads data locally. It never commits dataset payloads to Git.
Authenticate first with: hf auth login
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


DATASET_ID = "ai4bharat/IN22-Gen"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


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
        help="Optional exact Hugging Face commit SHA. If omitted, resolve and pin current dataset HEAD.",
    )
    parser.add_argument(
        "--allow-existing",
        action="store_true",
        help="Allow an existing output directory only when it is empty.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    output: Path = args.output.expanduser().resolve()
    if output.exists():
        if not args.allow_existing or any(output.iterdir()):
            print(
                f"Refusing to overwrite non-empty output directory: {output}\n"
                "Choose a new --output path or move the existing directory first.",
                file=sys.stderr,
            )
            return 2
    output.mkdir(parents=True, exist_ok=True)

    try:
        from datasets import load_dataset
        from huggingface_hub import HfApi
    except ImportError as exc:
        print(
            "Missing acquisition dependencies. Install with: "
            "pip install -e '.[research]'",
            file=sys.stderr,
        )
        raise SystemExit(2) from exc

    try:
        info = HfApi().dataset_info(DATASET_ID, revision=args.revision)
    except Exception as exc:  # Hugging Face surfaces gated/auth failures here.
        print(
            f"Could not access {DATASET_ID}. Confirm access approval and run "
            f"'hf auth login'. Provider response: {exc}",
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
    print("Loading dataset at the exact resolved revision...")

    try:
        dataset = load_dataset(DATASET_ID, revision=revision)
    except Exception as exc:
        print(f"Dataset download failed: {exc}", file=sys.stderr)
        return 5

    data_dir = output / "dataset"
    dataset.save_to_disk(str(data_dir))

    split_records: dict[str, dict[str, Any]] = {}
    for split_name, split in dataset.items():
        split_records[split_name] = {
            "rows": len(split),
            "features": {name: str(feature) for name, feature in split.features.items()},
            "fingerprint": getattr(split, "_fingerprint", None),
        }

    file_records = []
    for path in sorted(p for p in data_dir.rglob("*") if p.is_file()):
        file_records.append(
            {
                "path": path.relative_to(output).as_posix(),
                "size_bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )

    manifest = {
        "dataset_id": DATASET_ID,
        "resolved_revision": revision,
        "provider_last_modified": (
            info.last_modified.isoformat() if info.last_modified else None
        ),
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "license_metadata": info.card_data.license if info.card_data else None,
        "local_format": "Hugging Face datasets save_to_disk",
        "splits": split_records,
        "files": file_records,
        "total_files": len(file_records),
        "total_bytes": sum(item["size_bytes"] for item in file_records),
        "admission_status": "PENDING_RESEARCHER_REVIEW",
        "notes": [
            "Raw acquisition copy; do not edit in place.",
            "This manifest records technical acquisition and integrity, not final dataset admission.",
            "Do not commit licensed/gated dataset payloads unless provider terms expressly permit redistribution.",
        ],
    }

    manifest_path = output / "acquisition-manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("\nAcquisition completed.")
    print(f"Manifest: {manifest_path}")
    print(f"Splits: {', '.join(split_records) or '(none)'}")
    for name, record in split_records.items():
        print(f"  {name}: {record['rows']} rows")
    print(f"Files hashed: {len(file_records)}")
    print(f"Total bytes: {manifest['total_bytes']}")
    print("Admission remains PENDING until the manifest and dataset pass the documented checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Compare two IN22-Gen acquisition manifests without modifying either acquisition.

The comparison checks the pinned provider revision, file inventories (relative
paths, sizes and SHA-256 digests), split row counts, and admission states.
It does not inspect or change dataset payloads.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_ORIGINAL = Path("data/external/in22_gen/acquisition-manifest.json")
DEFAULT_REACQUIRED = Path(
    "data/external/in22_gen_reacquisition_20261228/acquisition-manifest.json"
)
INVENTORY_KEYS = ("provider_snapshot", "decoded_dataset")
SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def load_manifest(path: Path) -> dict[str, Any]:
    """Load and minimally validate an acquisition manifest."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"Manifest not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc

    if not isinstance(value, dict):
        raise ValueError(f"Manifest root must be a JSON object: {path}")
    for field in ("dataset_id", "resolved_revision", "splits", *INVENTORY_KEYS):
        if field not in value:
            raise ValueError(f"Manifest {path} is missing required field: {field}")
    if not isinstance(value["splits"], dict):
        raise ValueError(f"Manifest splits must be an object: {path}")
    return value


def inventory(manifest: dict[str, Any], key: str, label: str) -> dict[str, dict[str, Any]]:
    """Validate and index one manifest inventory by relative path."""
    section = manifest[key]
    if not isinstance(section, dict) or not isinstance(section.get("files"), list):
        raise ValueError(f"{label} {key}.files must be a list")

    indexed: dict[str, dict[str, Any]] = {}
    for item in section["files"]:
        if not isinstance(item, dict):
            raise ValueError(f"{label} {key} contains a non-object file record")
        path = item.get("path")
        size = item.get("size_bytes")
        digest = item.get("sha256")
        if not isinstance(path, str) or not path:
            raise ValueError(f"{label} {key} contains a missing/invalid path")
        if path in indexed:
            raise ValueError(f"{label} {key} contains duplicate path: {path}")
        if not isinstance(size, int) or size < 0:
            raise ValueError(f"{label} {key} has invalid size for {path}")
        if not isinstance(digest, str) or not SHA256_PATTERN.fullmatch(digest):
            raise ValueError(f"{label} {key} has invalid SHA-256 for {path}")
        indexed[path] = item
    return indexed


def compare_inventory(
    original: dict[str, Any],
    reacquired: dict[str, Any],
    key: str,
) -> dict[str, Any]:
    left = inventory(original, key, "Original")
    right = inventory(reacquired, key, "Reacquired")
    common = left.keys() & right.keys()
    changed = sorted(
        path
        for path in common
        if left[path]["sha256"] != right[path]["sha256"]
        or left[path]["size_bytes"] != right[path]["size_bytes"]
    )
    added = sorted(right.keys() - left.keys())
    removed = sorted(left.keys() - right.keys())
    identical = len(common) - len(changed)
    return {
        "original_files": len(left),
        "reacquired_files": len(right),
        "identical_files": identical,
        "changed_files": changed,
        "added_files": added,
        "removed_files": removed,
        "byte_identical": not changed and not added and not removed,
    }


def split_rows(manifest: dict[str, Any], label: str) -> dict[str, int]:
    rows: dict[str, int] = {}
    for name, record in manifest["splits"].items():
        if not isinstance(record, dict):
            raise ValueError(f"{label} split {name!r} must be an object")
        count = record.get("rows")
        if not isinstance(count, int) or count < 0:
            raise ValueError(f"{label} split {name!r} has invalid row count")
        rows[name] = count
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", type=Path, default=DEFAULT_ORIGINAL)
    parser.add_argument("--reacquired", type=Path, default=DEFAULT_REACQUIRED)
    parser.add_argument(
        "--fail-on-differences",
        action="store_true",
        help="Return exit status 1 if revisions, inventories, splits or admission differ.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print the complete comparison report as JSON.",
    )
    args = parser.parse_args()

    try:
        original = load_manifest(args.original)
        reacquired = load_manifest(args.reacquired)
        if original["dataset_id"] != reacquired["dataset_id"]:
            raise ValueError(
                "Dataset IDs differ: "
                f"{original['dataset_id']!r} vs {reacquired['dataset_id']!r}"
            )

        report: dict[str, Any] = {
            "dataset_id": original["dataset_id"],
            "original_revision": original["resolved_revision"],
            "reacquired_revision": reacquired["resolved_revision"],
            "same_revision": (
                original["resolved_revision"] == reacquired["resolved_revision"]
            ),
            "inventories": {
                key: compare_inventory(original, reacquired, key)
                for key in INVENTORY_KEYS
            },
            "original_splits": split_rows(original, "Original"),
            "reacquired_splits": split_rows(reacquired, "Reacquired"),
            "same_splits": (
                split_rows(original, "Original")
                == split_rows(reacquired, "Reacquired")
            ),
            "original_admission": original.get("admission_status"),
            "reacquired_admission": reacquired.get("admission_status"),
            "same_admission": (
                original.get("admission_status")
                == reacquired.get("admission_status")
            ),
        }
    except (OSError, ValueError) as exc:
        print(f"Comparison failed: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Dataset: {report['dataset_id']}")
        print(f"Original revision:   {report['original_revision']}")
        print(f"Reacquired revision: {report['reacquired_revision']}")
        print(f"Same revision: {report['same_revision']}")
        for key, result in report["inventories"].items():
            print(f"\n{key}")
            print(f"  Original files:   {result['original_files']}")
            print(f"  Reacquired files: {result['reacquired_files']}")
            print(f"  Identical files:  {result['identical_files']}")
            print(f"  Changed files:    {len(result['changed_files'])}")
            print(f"  Added files:      {len(result['added_files'])}")
            print(f"  Removed files:    {len(result['removed_files'])}")
            for category in ("changed_files", "added_files", "removed_files"):
                for path in result[category]:
                    print(f"    {category}: {path}")
            print(f"  Byte-identical:   {result['byte_identical']}")
        print(f"\nOriginal splits:   {report['original_splits']}")
        print(f"Reacquired splits: {report['reacquired_splits']}")
        print(f"Same split rows:   {report['same_splits']}")
        print(f"Original admission:   {report['original_admission']}")
        print(f"Reacquired admission: {report['reacquired_admission']}")

    all_identical = (
        report["same_revision"]
        and all(item["byte_identical"] for item in report["inventories"].values())
        and report["same_splits"]
        and report["same_admission"]
    )
    print(f"\nOverall exact manifest comparison: {'MATCH' if all_identical else 'DIFFERENCES FOUND'}")
    if args.fail_on_differences and not all_identical:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

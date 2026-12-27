#!/usr/bin/env python3
"""Create a deterministic, metadata-only IN22-Gen four-language diagnostic inventory.

The script reads an existing local Hugging Face save_to_disk acquisition. It
never changes source data, creates partitions, performs semantic assessment or
exposes licensed segment text in the output inventory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

DATASET_ID = "ai4bharat/IN22-Gen"
PINNED_REVISION = "e042ab3d3063110b1a85efa0a59bdbf8553bb928"
TARGET_LANGUAGES = {
    "tam_Taml": "Tamil",
    "mal_Mlym": "Malayalam",
    "tel_Telu": "Telugu",
    "kan_Knda": "Kannada",
}
REQUIRED_COLUMNS = {"source", "url", "eng_Latn", *TARGET_LANGUAGES}


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--acquisition",
        type=Path,
        default=Path("data/external/in22_gen"),
        help="Existing acquisition directory containing acquisition-manifest.json",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/processed/in22_gen_rq1_diagnostic_selection_v0.1"),
        help="New output directory for metadata-only inventory and report",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    acquisition = args.acquisition.expanduser().resolve()
    output = args.output.expanduser().resolve()
    manifest_path = acquisition / "acquisition-manifest.json"
    dataset_path = acquisition / "dataset"

    if not manifest_path.is_file() or not dataset_path.is_dir():
        print("Acquisition manifest or decoded dataset directory is missing.", file=sys.stderr)
        return 2
    if output.exists():
        print(f"Refusing to overwrite existing output directory: {output}", file=sys.stderr)
        return 2

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read acquisition manifest: {exc}", file=sys.stderr)
        return 2

    if manifest.get("dataset_id") != DATASET_ID:
        print("Acquisition manifest dataset_id does not match IN22-Gen.", file=sys.stderr)
        return 3
    if manifest.get("resolved_revision") != PINNED_REVISION:
        print("Acquisition manifest revision does not match the approved pinned revision.", file=sys.stderr)
        return 3
    if manifest.get("admission_status") != "PENDING_RESEARCHER_REVIEW":
        print("Unexpected admission status; refusing selection.", file=sys.stderr)
        return 3

    try:
        from datasets import load_from_disk
    except ImportError as exc:
        print("Install research dependencies: pip install -e '.[research]'", file=sys.stderr)
        raise SystemExit(2) from exc

    dataset = load_from_disk(str(dataset_path))
    if "test" not in dataset:
        print("Provider test split is missing.", file=sys.stderr)
        return 3
    split = dataset["test"]
    absent = REQUIRED_COLUMNS - set(split.column_names)
    if absent:
        print(f"Required columns missing: {sorted(absent)}", file=sys.stderr)
        return 3

    groups: dict[str, list[int]] = defaultdict(list)
    exclusions: list[dict[str, Any]] = []
    selected: list[dict[str, Any]] = []
    anomaly_rows = {302, 325}

    for row_index in range(len(split)):
        row = split[row_index]
        if row.get("source") != "wiki":
            continue
        missing_columns = [
            column for column in ("eng_Latn", *TARGET_LANGUAGES)
            if not nonempty(row.get(column))
        ]
        raw_url = row.get("url")
        if not nonempty(raw_url):
            exclusions.append({
                "row_index": row_index,
                "reason": "MISSING_RAW_WIKI_URL",
                "missing_columns": missing_columns,
            })
            continue
        if missing_columns:
            exclusions.append({
                "row_index": row_index,
                "reason": "EMPTY_REQUIRED_LANGUAGE_TEXT",
                "missing_columns": missing_columns,
            })
            continue

        group_key = raw_url
        groups[group_key].append(row_index)
        selected.append({
            "source_row_id": f"IN22-Gen:test:{row_index}",
            "row_index": row_index,
            "source": "wiki",
            "raw_url": raw_url,
            "source_group_key": group_key,
            "language_pair_observation_ids": [
                f"IN22-Gen:test:{row_index}:eng_Latn-{column}"
                for column in TARGET_LANGUAGES
            ],
            "data_quality_flags": (
                ["KNOWN_TAMIL_REPEATED_VALUE_ANOMALY_REVIEW"]
                if row_index in anomaly_rows else []
            ),
            "url_normalizer_scope": (
                "OUT_OF_SCOPE_WIKIVOYAGE"
                if "en.wikivoyage.org" in raw_url.lower()
                else "NOT_CANONICAL_IDENTITY_VERIFIED"
            ),
        })

    selected.sort(key=lambda item: item["row_index"])
    pair_counts = {
        f"eng_Latn-{column}": len(selected) for column in TARGET_LANGUAGES
    }
    inventory = {
        "protocol": "IN22-Gen RQ1 diagnostic protocol v0.1",
        "selection_decision": "IN22-Gen RQ1 diagnostic selection decision v0.1",
        "dataset_id": DATASET_ID,
        "resolved_revision": PINNED_REVISION,
        "provider_split": "test",
        "selection_design": "CENSUS_OF_ELIGIBLE_WIKIPEDIA_SOURCE_ROWS",
        "source_stratum": "wiki",
        "source_row_identity": "provider zero-based row index in pinned test split",
        "grouping_policy": "exact raw URL; no lexical normalization or alias merging",
        "target_languages": TARGET_LANGUAGES,
        "source_acquisition_manifest_sha256": sha256_file(manifest_path),
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "selected_source_rows": selected,
        "excluded_rows": exclusions,
        "source_group_summary": {
            "group_count": len(groups),
            "rows_in_groups": sum(len(indices) for indices in groups.values()),
            "repeated_group_count": sum(len(indices) > 1 for indices in groups.values()),
            "group_size_distribution": {
                str(size): sum(len(indices) == size for indices in groups.values())
                for size in sorted({len(indices) for indices in groups.values()})
            },
        },
        "language_pair_observation_counts": pair_counts,
        "total_language_pair_observations": sum(pair_counts.values()),
        "web_rows": {
            "selection_status": "EXCLUDED_FROM_SOURCE_GROUP_AWARE_SELECTION",
            "reason": "No URL or source/document identifier in acquired fields",
        },
        "known_anomaly_rows_flagged_if_selected": sorted(anomaly_rows),
        "admission_status": "PENDING_RESEARCHER_REVIEW",
        "confirmatory_execution_authorized": False,
        "notes": [
            "Metadata-only inventory; segment text is not copied into output.",
            "All selected language pairs share the same source-row and raw-URL group identity.",
            "Raw URL grouping does not establish canonical document identity.",
            "No random split, partition or semantic assessment is created.",
            "Actual counts are observed output, not forced to match planning counts.",
        ],
    }
    serialized = (json.dumps(inventory, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    output.mkdir(parents=True, exist_ok=False)
    inventory_path = output / "selection-inventory.json"
    inventory_path.write_bytes(serialized)
    digest_path = output / "selection-inventory.sha256"
    digest_path.write_text(f"{sha256_bytes(serialized)}  selection-inventory.json\n", encoding="utf-8")

    print(f"Selection inventory: {inventory_path}")
    print(f"SHA-256: {sha256_bytes(serialized)}")
    print(f"Selected Wikipedia source rows: {len(selected)}")
    print(f"Raw URL groups: {len(groups)}")
    print(f"Excluded rows: {len(exclusions)}")
    print(f"Language-pair observations: {sum(pair_counts.values())}")
    print("Admission remains PENDING_RESEARCHER_REVIEW; no assessment or confirmatory execution performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

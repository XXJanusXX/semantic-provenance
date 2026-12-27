"""Read-only structural and quality profile for an acquired IN22-Gen dataset.

Run from the repository root:
    python scripts/profile_in22_gen.py

The script distinguishes missing values from valid non-string values (for example,
integer columns). It does not modify the acquired dataset or make an admission
decision.
"""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from numbers import Number
from pathlib import Path
from statistics import median

from datasets import load_from_disk

ROOT = Path("data/external/in22_gen")
MANIFEST_PATH = ROOT / "acquisition-manifest.json"
DATASET_PATH = ROOT / "dataset"
LANGUAGE_COLUMN = re.compile(r"^[a-z]{3}_[A-Z][a-z]{3}$")


def is_missing(value: object) -> bool:
    """Return True only for null-like or blank-string values."""
    if value is None:
        return True
    if isinstance(value, str):
        return not value.strip()
    if isinstance(value, float):
        return math.isnan(value)
    return False


def is_populated_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def main() -> int:
    if not MANIFEST_PATH.is_file():
        raise SystemExit(f"Missing acquisition manifest: {MANIFEST_PATH}")
    if not DATASET_PATH.is_dir():
        raise SystemExit(f"Missing acquired dataset directory: {DATASET_PATH}")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    dataset_dict = load_from_disk(str(DATASET_PATH))
    if "test" not in dataset_dict:
        raise SystemExit("Expected 'test' split is absent.")
    data = dataset_dict["test"]
    columns = data.column_names
    language_columns = [c for c in columns if LANGUAGE_COLUMN.fullmatch(c)]

    print("=== DATASET IDENTITY ===")
    print(f"Dataset: {manifest.get('dataset_id')}")
    print(f"Revision: {manifest.get('resolved_revision')}")
    print(f"Manifest admission status: {manifest.get('admission_status')}")
    print(f"Splits: {list(dataset_dict.keys())}")
    print(f"Rows: {len(data)}")
    print(f"Columns: {len(columns)}")
    print(f"Language columns ({len(language_columns)}): {', '.join(language_columns)}")

    print("\n=== TYPE-AWARE MISSINGNESS ===")
    for column in columns:
        values = data[column]
        missing_count = sum(is_missing(value) for value in values)
        print(f"{column}: missing={missing_count}/{len(data)}")
        if values and isinstance(values[0], Number) and not isinstance(values[0], bool):
            numeric_values = [
                value for value in values
                if not is_missing(value)
                and isinstance(value, Number)
                and not isinstance(value, bool)
            ]
            if numeric_values:
                print(
                    f"  numeric_summary: n={len(numeric_values)}, "
                    f"min={min(numeric_values)}, max={max(numeric_values)}, "
                    f"median={median(numeric_values)}"
                )

    print("\n=== LANGUAGE TEXT COVERAGE ===")
    for column in language_columns:
        populated_count = sum(is_populated_text(value) for value in data[column])
        print(f"{column}: populated={populated_count}/{len(data)}")

    print("\n=== METADATA DISTRIBUTIONS ===")
    for column in ("source", "domain", "bucket"):
        if column in columns:
            print(f"{column}: {Counter(data[column]).most_common(30)}")

    print("\n=== DUPLICATE / GROUPING PROFILE ===")
    for column in ("context", "eng_Latn"):
        if column not in columns:
            continue
        counts = Counter(
            value.strip()
            for value in data[column]
            if is_populated_text(value)
        )
        repeated = [(value, count) for value, count in counts.items() if count > 1]
        print(
            f"{column}: unique_nonempty={len(counts)}, "
            f"repeated_values={len(repeated)}, "
            f"largest_groups={sorted((n for _, n in repeated), reverse=True)[:15]}"
        )

    exact_rows = [
        tuple(str(data[index][column]) for column in columns)
        for index in range(len(data))
    ]
    print("\n=== EXACT ROW DUPLICATES ===")
    print(f"Duplicate rows: {len(exact_rows) - len(set(exact_rows))}")

    if "url" in columns:
        url_count = sum(not is_missing(value) for value in data["url"])
        print("\n=== URL COVERAGE ===")
        print(f"Non-missing URLs: {url_count}/{len(data)}")
        print(f"Missing URLs: {len(data) - url_count}")

    if "context" in columns:
        context_counts = Counter(
            value.strip()
            for value in data["context"]
            if is_populated_text(value)
        )
        print("\n=== CONTEXT GROUP SIZES ===")
        print(f"Unique non-empty contexts: {len(context_counts)}")
        print(
            "Contexts occurring more than once: "
            f"{sum(count > 1 for count in context_counts.values())}"
        )
        print(f"Group-size distribution: {Counter(context_counts.values()).most_common(20)}")

        print("\n=== EXAMPLES OF REPEATED CONTEXTS ===")
        shown = 0
        for context, count in context_counts.most_common():
            if count < 2:
                break
            print(f"Group size: {count}")
            print(f"Context: {context[:250]}")
            matching_indices = [
                index
                for index, value in enumerate(data["context"])
                if is_populated_text(value) and value.strip() == context
            ]
            for index in matching_indices[:5]:
                example = {"row": index}
                if "eng_Latn" in columns:
                    example["eng_Latn"] = str(data[index]["eng_Latn"])[:200]
                if "tam_Taml" in columns:
                    example["tam_Taml"] = str(data[index]["tam_Taml"])[:150]
                print(json.dumps(example, ensure_ascii=False))
            shown += 1
            if shown == 5:
                break

    print("\nPROFILE COMPLETE — read-only; no admission decision made.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

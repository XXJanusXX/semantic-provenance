"""Read-only IN22-Gen grouping, provenance and alignment diagnostics.

Run from the repository root:
    python scripts/audit_in22_gen_groups.py

This is a diagnostic audit only. It does not assign dataset admission, create
partitions, label semantic fidelity, or modify source data.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

from in22_gen_url_grouping import canonicalize_wikipedia_article_url

from datasets import load_from_disk

ROOT = Path("data/external/in22_gen")
DATASET_PATH = ROOT / "dataset"
MANIFEST_PATH = ROOT / "acquisition-manifest.json"


def text(value: object) -> str:
    return value.strip() if isinstance(value, str) else ""


def missing(value: object) -> bool:
    if value is None:
        return True
    if isinstance(value, str):
        return not value.strip()
    if isinstance(value, float):
        return math.isnan(value)
    return False


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def main() -> int:
    if not MANIFEST_PATH.is_file() or not DATASET_PATH.is_dir():
        raise SystemExit("Acquired IN22-Gen manifest or dataset directory is missing.")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    dataset = load_from_disk(str(DATASET_PATH))
    if "test" not in dataset:
        raise SystemExit("Expected test split is missing.")
    data = dataset["test"]
    columns = set(data.column_names)
    required = {"context", "source", "url", "domain", "num_words", "eng_Latn"}
    absent = required - columns
    if absent:
        raise SystemExit(f"Required fields missing: {sorted(absent)}")

    groups: dict[str, list[int]] = defaultdict(list)
    for index, value in enumerate(data["context"]):
        value_text = text(value)
        if value_text:
            groups[digest(value_text)].append(index)

    print("=== PROVENANCE / URL CROSS-TABS ===")
    for source in sorted(set(data["source"])):
        indices = [i for i, value in enumerate(data["source"]) if value == source]
        missing_urls = sum(missing(data[i]["url"]) for i in indices)
        print(
            f"source={source!r}: rows={len(indices)}, "
            f"missing_url={missing_urls}, present_url={len(indices)-missing_urls}"
        )

    print("\n=== DOMAIN URL COVERAGE ===")
    domains = sorted(set(data["domain"]))
    for domain in domains:
        indices = [i for i, value in enumerate(data["domain"]) if value == domain]
        missing_urls = sum(missing(data[i]["url"]) for i in indices)
        print(
            f"domain={domain!r}: rows={len(indices)}, "
            f"missing_url={missing_urls}, present_url={len(indices)-missing_urls}"
        )

    print("\n=== CONTEXT GROUP CONSISTENCY ===")
    sizes = Counter(len(indices) for indices in groups.values())
    print(f"unique_context_groups={len(groups)}")
    print(f"group_size_distribution={dict(sorted(sizes.items()))}")
    multi = [indices for indices in groups.values() if len(indices) > 1]
    source_mixed = 0
    domain_mixed = 0
    url_mixed = 0
    url_partial = 0
    for indices in multi:
        if len({data[i]["source"] for i in indices}) > 1:
            source_mixed += 1
        if len({data[i]["domain"] for i in indices}) > 1:
            domain_mixed += 1
        urls = {text(data[i]["url"]) for i in indices if text(data[i]["url"])}
        if len(urls) > 1:
            url_mixed += 1
        if urls and any(missing(data[i]["url"]) for i in indices):
            url_partial += 1
    print(f"multirow_groups={len(multi)}")
    print(f"multirow_groups_crossing_source={source_mixed}")
    print(f"multirow_groups_crossing_domain={domain_mixed}")
    print(f"multirow_groups_with_multiple_nonempty_urls={url_mixed}")
    print(f"multirow_groups_with_partial_url_missingness={url_partial}")

    print("\n=== SEGMENT / LANGUAGE DUPLICATE PROFILE ===")
    language_columns = [
        name for name in data.column_names
        if name not in {"context", "source", "url", "domain", "num_words", "bucket"}
    ]
    for column in language_columns:
        values = [text(value) for value in data[column]]
        counts = Counter(value for value in values if value)
        repeated = sum(count > 1 for count in counts.values())
        print(
            f"{column}: unique_nonempty={len(counts)}, "
            f"repeated_values={repeated}, "
            f"duplicate_excess={sum(count - 1 for count in counts.values())}"
        )

    print("\n=== NUM_WORDS DIAGNOSTIC ===")
    numbers = [data[i]["num_words"] for i in range(len(data)) if not missing(data[i]["num_words"])]
    english_whitespace_counts = [
        len(text(value).split()) for value in data["eng_Latn"]
    ]
    exact_match = sum(
        data[i]["num_words"] == english_whitespace_counts[i]
        for i in range(len(data))
    )
    absolute_differences = [
        abs(data[i]["num_words"] - english_whitespace_counts[i])
        for i in range(len(data))
    ]
    print(
        f"num_words_n={len(numbers)}, min={min(numbers)}, "
        f"max={max(numbers)}, median={median(numbers)}"
    )
    print(
        "num_words_vs_English_whitespace_token_count: "
        f"exact_matches={exact_match}/{len(data)}, "
        f"median_absolute_difference={median(absolute_differences)}, "
        f"max_absolute_difference={max(absolute_differences)}"
    )
    print("Note: whitespace token comparison is diagnostic, not a validity rule.")

    print("\n=== TARGETED CROSS-DOMAIN GROUP INSPECTION ===")
    cross_domain_groups = [
        indices for indices in multi
        if len({str(data[i]["domain"]) for i in indices}) > 1
    ]
    for indices in sorted(cross_domain_groups, key=lambda group: (group[0], len(group))):
        first = indices[0]
        record = {
            "context_sha256": digest(text(data[first]["context"])),
            "row_indices": indices,
            "source_values": sorted({str(data[i]["source"]) for i in indices}),
            "domain_values": sorted({str(data[i]["domain"]) for i in indices}),
            "url_values": sorted({text(data[i]["url"]) for i in indices}),
            "records": [
                {
                    "row_index": i,
                    "source": data[i]["source"],
                    "domain": data[i]["domain"],
                    "url": text(data[i]["url"]),
                    "english": text(data[i]["eng_Latn"])[:400],
                    "tamil": text(data[i]["tam_Taml"])[:400] if "tam_Taml" in columns else None,
                }
                for i in indices
            ],
        }
        print(json.dumps(record, ensure_ascii=False))

    print("\n=== TARGETED MULTIPLE-URL GROUP INSPECTION ===")
    multiple_url_groups = [
        indices for indices in multi
        if len({text(data[i]["url"]) for i in indices if text(data[i]["url"])}) > 1
    ]
    for indices in sorted(multiple_url_groups, key=lambda group: group[0]):
        first = indices[0]
        record = {
            "context_sha256": digest(text(data[first]["context"])),
            "row_indices": indices,
            "records": [
                {
                    "row_index": i,
                    "source": data[i]["source"],
                    "domain": data[i]["domain"],
                    "url": text(data[i]["url"]),
                    "english": text(data[i]["eng_Latn"])[:400],
                    "tamil": text(data[i]["tam_Taml"])[:400] if "tam_Taml" in columns else None,
                }
                for i in indices
            ],
        }
        print(json.dumps(record, ensure_ascii=False))

    print("\n=== WIKIPEDIA ARTICLE-URL GROUPING PROFILE ===")
    wiki_url_groups: dict[str, list[int]] = defaultdict(list)
    for i in range(len(data)):
        if str(data[i]["source"]).lower() == "wiki" and text(data[i]["url"]):
            wiki_url_groups[text(data[i]["url"])].append(i)
    wiki_group_sizes = Counter(len(indices) for indices in wiki_url_groups.values())
    print(
        f"unique_raw_wiki_urls={len(wiki_url_groups)}, "
        f"rows_with_wiki_urls={sum(len(v) for v in wiki_url_groups.values())}, "
        f"url_group_size_distribution={dict(sorted(wiki_group_sizes.items()))}"
    )
    for url, indices in sorted(wiki_url_groups.items()):
        if len(indices) > 1:
            print(json.dumps({
                "url": url,
                "row_indices": indices,
                "domains": sorted({str(data[i]["domain"]) for i in indices}),
                "context_group_count": len({digest(text(data[i]["context"])) for i in indices}),
                "english_segments": [text(data[i]["eng_Latn"])[:240] for i in indices],
            }, ensure_ascii=False))

    print("\\n=== DETERMINISTIC WIKIPEDIA URL NORMALIZATION PROFILE ===")
    normalized_wiki_groups: dict[str, list[int]] = defaultdict(list)
    normalization_errors: list[dict[str, object]] = []
    for i in range(len(data)):
        if str(data[i]["source"]).lower() != "wiki" or not text(data[i]["url"]):
            continue
        raw_url = text(data[i]["url"])
        try:
            key = canonicalize_wikipedia_article_url(raw_url)
        except ValueError as exc:
            normalization_errors.append({
                "row_index": i,
                "raw_url": raw_url,
                "error": str(exc),
            })
            continue
        normalized_wiki_groups[key].append(i)
    normalized_sizes = Counter(len(indices) for indices in normalized_wiki_groups.values())
    print(
        f"normalized_wiki_groups={len(normalized_wiki_groups)}, "
        f"rows_grouped={sum(len(v) for v in normalized_wiki_groups.values())}, "
        f"group_size_distribution={dict(sorted(normalized_sizes.items()))}, "
        f"normalization_errors={len(normalization_errors)}"
    )
    for item in normalization_errors:
        print(json.dumps(item, ensure_ascii=False))
    for key, indices in sorted(normalized_wiki_groups.items()):
        if len(indices) > 1 and len({text(data[i]["url"]) for i in indices}) > 1:
            print(json.dumps({
                "normalized_key": key,
                "row_indices": indices,
                "raw_urls": sorted({text(data[i]["url"]) for i in indices}),
            }, ensure_ascii=False))
    print(
        "Note: lexical normalization is offline; it does not resolve redirects "
        "or establish canonical page identity."
    )

    print("\n=== TARGETED TAMIL DUPLICATE INSPECTION ===")
    if "tam_Taml" in columns:
        tamil_counts = Counter(text(value) for value in data["tam_Taml"] if text(value))
        repeated_tamil = {
            value for value, count in tamil_counts.items() if count > 1
        }
        if not repeated_tamil:
            print("No repeated non-empty Tamil values found.")
        for value in sorted(repeated_tamil):
            indices = [
                i for i, candidate in enumerate(data["tam_Taml"])
                if text(candidate) == value
            ]
            for i in indices:
                print(
                    json.dumps(
                        {
                            "row_index": i,
                            "tamil": value,
                            "english": text(data[i]["eng_Latn"])[:500],
                            "context_sha256": digest(text(data[i]["context"])),
                            "context_excerpt": text(data[i]["context"])[:1200],
                            "english_occurs_in_context": text(data[i]["eng_Latn"]) in text(data[i]["context"]),
                            "source": data[i]["source"],
                            "domain": data[i]["domain"],
                            "url": text(data[i]["url"]),
                        },
                        ensure_ascii=False,
                    )
                )
    else:
        print("tam_Taml column is absent; Tamil duplicate inspection skipped.")

    print("\n=== GROUPED RECORD EXAMPLES ===")
    shown = 0
    for indices in sorted(multi, key=lambda group: (-len(group), group[0]))[:10]:
        first = indices[0]
        print(
            json.dumps(
                {
                    "context_sha256": digest(text(data[first]["context"])),
                    "row_indices": indices,
                    "source_values": sorted({str(data[i]["source"]) for i in indices}),
                    "domain_values": sorted({str(data[i]["domain"]) for i in indices}),
                    "url_values": sorted({text(data[i]["url"]) for i in indices}),
                    "english_segments": [text(data[i]["eng_Latn"])[:180] for i in indices],
                },
                ensure_ascii=False,
            )
        )
        shown += 1
        if shown == 10:
            break

    print("\nAUDIT COMPLETE — read-only; no partitions or admission decision created.")
    print(f"Dataset revision: {manifest.get('resolved_revision')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

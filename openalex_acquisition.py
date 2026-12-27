"""Bounded, provenance-preserving OpenAlex Works API acquisition.

This module acquires only a small, explicitly parameterized metadata sample.
It excludes abstracts and full text and writes raw responses plus a digest-bound
acquisition manifest. It does not assess institutional ethics or authorize research.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_URL = "https://api.openalex.org/works"
LICENSE_ID = "CC0-1.0"
LICENSE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
PROVIDER_LICENSE_URL = "https://help.openalex.org/data/licenses/"
SOURCE_CITATION = "OpenAlex. (n.d.). OpenAlex data and API. https://openalex.org/"
DOI_PATTERN = re.compile(r"https?://doi\.org/10\.\d{4,9}/\S+", re.IGNORECASE)
OPENALEX_ID_PATTERN = re.compile(r"https://openalex\.org/W[0-9]+")
SELECT_FIELDS = (
    "id",
    "doi",
    "display_name",
    "publication_date",
    "type",
    "primary_location",
    "topics",
    "referenced_works",
)


def canonical_json_bytes(value: Any) -> bytes:
    """Serialize JSON deterministically for local manifest hashing."""
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def build_query_params(*, sample_size: int, seed: int) -> dict[str, str]:
    """Build the frozen-shape, bounded query parameters."""
    if not 1 <= sample_size <= 100:
        raise ValueError("sample_size must be between 1 and 100")
    if seed < 0:
        raise ValueError("seed must be non-negative")
    return {
        "filter": (
            "type:article,from_publication_date:2020-01-01,"
            "to_publication_date:2025-12-31,has_doi:true"
        ),
        "sample": str(sample_size),
        "per_page": str(sample_size),
        "seed": str(seed),
        "select": ",".join(SELECT_FIELDS),
    }


def validate_response(payload: Any) -> None:
    """Validate the minimum response envelope and enforce content exclusions."""
    if not isinstance(payload, dict):
        raise ValueError("OpenAlex response must be a JSON object")
    metadata = payload.get("meta")
    if not isinstance(metadata, dict):
        raise ValueError("OpenAlex response meta must be an object")
    matching_count = metadata.get("count")
    if (
        not isinstance(matching_count, int)
        or isinstance(matching_count, bool)
        or matching_count < 0
    ):
        raise ValueError("OpenAlex response meta.count must be a non-negative integer")
    results = payload.get("results")
    if not isinstance(results, list):
        raise ValueError("OpenAlex response results must be a list")
    seen_ids: set[str] = set()
    excluded_fields = (
        "abstract", "abstract_inverted_index", "abstracts",
        "fulltext", "full_text", "content", "pdf",
    )
    for index, record in enumerate(results):
        if not isinstance(record, dict):
            raise ValueError(f"OpenAlex result {index} must be an object")
        if any(field in record for field in excluded_fields):
            raise ValueError(
                f"OpenAlex result {index} contains excluded abstract/full-text content"
            )
        work_id = record.get("id")
        if not isinstance(work_id, str) or not OPENALEX_ID_PATTERN.fullmatch(work_id):
            raise ValueError(f"OpenAlex result {index} is missing a valid stable OpenAlex work ID")
        if work_id in seen_ids:
            raise ValueError(f"OpenAlex response contains duplicate work ID: {work_id}")
        seen_ids.add(work_id)
        doi = record.get("doi")
        if not isinstance(doi, str) or not DOI_PATTERN.fullmatch(doi):
            raise ValueError(f"OpenAlex result {index} is missing a valid DOI URL")


def build_manifest(
    *,
    params: dict[str, str],
    response: dict[str, Any],
    raw_response_sha256: str,
    retrieved_at: str,
) -> dict[str, Any]:
    """Build an acquisition manifest with a self-excluding digest."""
    manifest: dict[str, Any] = {
        "manifest_schema_version": "0.1.0",
        "dataset_id": "openalex-scholarly-metadata-candidate",
        "dataset_version": "api-sample-seed-" + params["seed"],
        "provider": "OpenAlex",
        "source_register_id": "OPENALEX_API",
        "endpoint": API_URL,
        "query_parameters": params,
        "retrieved_at_utc": retrieved_at,
        "provider_license_statement": PROVIDER_LICENSE_URL,
        "license_id": LICENSE_ID,
        "license_url": LICENSE_URL,
        "source_citation": SOURCE_CITATION,
        "raw_response_sha256": raw_response_sha256,
        "api_result_count": len(response["results"]),
        "api_matching_count": response.get("meta", {}).get("count"),
        "record_ids": [record["id"] for record in response["results"]],
        "excluded_fields": ["abstract", "fulltext", "content", "pdf"],
        "research_status": "candidate-acquisition-only-not-approved-for-analysis",
    }
    manifest["manifest_sha256"] = hashlib.sha256(
        canonical_json_bytes(manifest)
    ).hexdigest()
    return manifest


def acquire(
    *,
    output_dir: Path,
    sample_size: int = 100,
    seed: int = 20261226,
    timeout_seconds: int = 45,
) -> tuple[Path, Path]:
    """Fetch one bounded sample and persist raw response and acquisition manifest."""
    params = build_query_params(sample_size=sample_size, seed=seed)
    url = API_URL + "?" + urlencode(params)
    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "semantic-provenance-research/0.1 (metadata-only)",
        },
    )
    try:
        with urlopen(request, timeout=timeout_seconds) as response_stream:
            raw = response_stream.read()
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"OpenAlex acquisition failed: {exc}") from exc

    payload = json.loads(raw.decode("utf-8"))
    validate_response(payload)
    if len(payload["results"]) > sample_size:
        raise ValueError("OpenAlex returned more records than the requested sample")

    response_path = output_dir / "openalex-works-response.json"
    manifest_path = output_dir / "openalex-acquisition-manifest.json"
    if response_path.exists() or manifest_path.exists():
        raise ValueError("refusing to overwrite existing acquisition artifacts")
    output_dir.mkdir(parents=True, exist_ok=True)
    response_path.write_bytes(raw)
    manifest = build_manifest(
        params=params,
        response=payload,
        raw_response_sha256=hashlib.sha256(raw).hexdigest(),
        retrieved_at=datetime.now(UTC).isoformat().replace("+00:00", "Z"),
    )
    manifest_path.write_bytes(canonical_json_bytes(manifest) + b"\n")
    return response_path, manifest_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--sample-size", type=int, default=100)
    parser.add_argument("--seed", type=int, default=20261226)
    args = parser.parse_args(argv)
    try:
        response_path, manifest_path = acquire(
            output_dir=args.output_dir,
            sample_size=args.sample_size,
            seed=args.seed,
        )
    except (RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(f"Raw response: {response_path}")
    print(f"Acquisition manifest: {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

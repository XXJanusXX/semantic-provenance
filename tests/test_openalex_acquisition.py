"""Tests for the OpenAlex acquisition request and manifest helpers."""

from __future__ import annotations

import hashlib
import json

import pytest

from openalex_acquisition import (
    build_query_params,
    build_manifest,
    canonical_json_bytes,
    validate_response,
)


def test_query_is_bounded_and_excludes_abstracts() -> None:
    params = build_query_params(sample_size=100, seed=20261226)
    assert params["sample"] == "100"
    assert params["per_page"] == "100"
    assert params["seed"] == "20261226"
    assert "has_doi:true" in params["filter"]
    assert "abstract" not in params["select"].split(",")
    assert "fulltext" not in params["select"].split(",")


@pytest.mark.parametrize("sample_size", [0, 101, -1])
def test_query_rejects_invalid_sample_size(sample_size: int) -> None:
    with pytest.raises(ValueError):
        build_query_params(sample_size=sample_size, seed=1)


def test_response_requires_results_and_excludes_abstracts() -> None:
    valid = {
        "meta": {"count": 100, "per_page": 1},
        "results": [
            {
                "id": "https://openalex.org/W1",
                "doi": "https://doi.org/10.1234/example",
                "display_name": "Example work",
            }
        ],
    }
    validate_response(valid)
    with pytest.raises(ValueError, match="abstract"):
        validate_response(
            {"meta": {}, "results": [{"id": "W1", "abstract": {"1": "text"}}]}
        )
    with pytest.raises(ValueError, match="results"):
        validate_response({"meta": {}, "results": "not-a-list"})


def test_manifest_digest_is_reproducible() -> None:
    response = {"meta": {"count": 1}, "results": [{"id": "W1"}]}
    raw = json.dumps(response, ensure_ascii=False).encode("utf-8")
    manifest = build_manifest(
        params=build_query_params(sample_size=1, seed=7),
        response=response,
        raw_response_sha256=hashlib.sha256(raw).hexdigest(),
        retrieved_at="2026-12-26T00:00:00Z",
    )
    digest = manifest.pop("manifest_sha256")
    assert digest == hashlib.sha256(canonical_json_bytes(manifest)).hexdigest()
    assert manifest["record_ids"] == ["W1"]

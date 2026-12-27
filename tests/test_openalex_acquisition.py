"""Tests for bounded OpenAlex acquisition and manifest integrity."""

from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
from urllib.error import HTTPError, URLError

import pytest

import openalex_acquisition as acquisition


def _record(work_id: str = "W1", doi: str = "https://doi.org/10.1234/example") -> dict:
    return {
        "id": f"https://openalex.org/{work_id}",
        "doi": doi,
        "display_name": "Synthetic example work",
    }


def _payload(records: list[dict] | None = None) -> dict:
    return {"meta": {"count": len(records or [])}, "results": records or []}


def _install_response(monkeypatch: pytest.MonkeyPatch, payload: dict) -> bytes:
    raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")

    def fake_urlopen(request, timeout):
        assert request.full_url.startswith(acquisition.API_URL + "?")
        assert timeout == 45
        return io.BytesIO(raw)

    monkeypatch.setattr(acquisition, "urlopen", fake_urlopen)
    return raw


def test_query_is_bounded_and_selects_metadata_only() -> None:
    params = acquisition.build_query_params(sample_size=100, seed=20261226)
    assert params["sample"] == "100"
    assert params["per_page"] == "100"
    assert params["seed"] == "20261226"
    assert "has_doi:true" in params["filter"]
    selected = params["select"].split(",")
    assert "doi" in selected
    assert "abstract" not in selected
    assert "fulltext" not in selected
    assert "content" not in selected
    assert "pdf" not in selected


@pytest.mark.parametrize("sample_size", [1, 100])
def test_query_accepts_inclusive_sample_boundaries(sample_size: int) -> None:
    assert acquisition.build_query_params(sample_size=sample_size, seed=0)["sample"] == str(
        sample_size
    )


@pytest.mark.parametrize("sample_size", [0, 101, -1])
def test_query_rejects_invalid_sample_size(sample_size: int) -> None:
    with pytest.raises(ValueError, match="sample_size"):
        acquisition.build_query_params(sample_size=sample_size, seed=1)


def test_query_rejects_negative_seed() -> None:
    with pytest.raises(ValueError, match="seed"):
        acquisition.build_query_params(sample_size=1, seed=-1)


def test_response_accepts_empty_results() -> None:
    acquisition.validate_response(_payload())
    assert acquisition.build_manifest(
        params=acquisition.build_query_params(sample_size=1, seed=3),
        response=_payload(),
        raw_response_sha256="a" * 64,
        retrieved_at="2026-12-26T00:00:00Z",
    )["api_result_count"] == 0


@pytest.mark.parametrize(
    ("payload", "message"),
    [
        ([], "JSON object"),
        ({"results": []}, "meta"),
        ({"meta": {"count": 0}, "results": {}}, "results"),
        ({"meta": {"count": 1}, "results": ["not-a-record"]}, "must be an object"),
        ({"meta": {"count": 1}, "results": [{"doi": "https://doi.org/10.1234/x"}]}, "stable OpenAlex work ID"),
    ],
)
def test_response_rejects_malformed_envelopes(payload, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        acquisition.validate_response(payload)


@pytest.mark.parametrize(
    "doi",
    [None, "", "10.1234/example", "https://example.com/10.1234/example", "https://doi.org/not-a-doi"],
)
def test_response_rejects_missing_or_invalid_doi(doi) -> None:
    with pytest.raises(ValueError, match="valid DOI"):
        acquisition.validate_response(_payload([_record(doi=doi)]))


def test_response_rejects_invalid_openalex_work_id() -> None:
    record = _record()
    record["id"] = "W123"
    with pytest.raises(ValueError, match="stable OpenAlex work ID"):
        acquisition.validate_response(_payload([record]))


def test_response_rejects_duplicate_openalex_work_ids() -> None:
    with pytest.raises(ValueError, match="duplicate work ID"):
        acquisition.validate_response(_payload([_record(), _record()]))


@pytest.mark.parametrize("count", [-1, True, "1", None])
def test_response_rejects_invalid_matching_count(count) -> None:
    with pytest.raises(ValueError, match="meta.count"):
        acquisition.validate_response({"meta": {"count": count}, "results": []})


@pytest.mark.parametrize("field", ["abstract", "abstract_inverted_index", "abstracts", "fulltext", "full_text", "content", "pdf"])
def test_response_rejects_excluded_content(field: str) -> None:
    record = _record()
    record[field] = {"synthetic": "content"}
    with pytest.raises(ValueError, match="excluded"):
        acquisition.validate_response(_payload([record]))


def test_acquire_writes_raw_response_and_digest_bound_manifest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = _install_response(monkeypatch, _payload([_record(), _record("W2", "https://doi.org/10.1234/second")]))
    response_path, manifest_path = acquisition.acquire(
        output_dir=tmp_path / "nested" / "candidate", sample_size=2, seed=9
    )

    assert response_path.read_bytes() == raw
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["raw_response_sha256"] == hashlib.sha256(raw).hexdigest()
    declared_digest = manifest.pop("manifest_sha256")
    assert declared_digest == hashlib.sha256(acquisition.canonical_json_bytes(manifest)).hexdigest()
    assert manifest["record_ids"] == [
        "https://openalex.org/W1",
        "https://openalex.org/W2",
    ]
    assert manifest["research_status"] == "candidate-acquisition-only-not-approved-for-analysis"
    assert manifest["excluded_fields"] == [
        "abstract", "abstract_inverted_index", "abstracts", "fulltext",
        "full_text", "content", "pdf",
    ]


def test_acquire_refuses_to_overwrite_existing_evidence(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    output_dir = tmp_path / "existing"
    output_dir.mkdir()
    response_path = output_dir / "openalex-works-response.json"
    response_path.write_bytes(b"preserve-original")
    _install_response(monkeypatch, _payload([_record()]))
    with pytest.raises(ValueError, match="refusing to overwrite"):
        acquisition.acquire(output_dir=output_dir, sample_size=1)
    assert response_path.read_bytes() == b"preserve-original"
    assert not (output_dir / "openalex-acquisition-manifest.json").exists()


def test_acquire_does_not_write_files_for_empty_or_invalid_payloads(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _install_response(monkeypatch, {"meta": {"count": 1}, "results": [{"id": "https://openalex.org/W1", "doi": None}]})
    output_dir = tmp_path / "not-created"
    with pytest.raises(ValueError, match="valid DOI"):
        acquisition.acquire(output_dir=output_dir, sample_size=1)
    assert not output_dir.exists()


@pytest.mark.parametrize(
    "error",
    [
        HTTPError(acquisition.API_URL, 503, "Unavailable", hdrs=None, fp=None),
        URLError("synthetic connection failure"),
        TimeoutError("synthetic timeout"),
    ],
)
def test_acquire_wraps_network_failures(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, error: Exception
) -> None:
    def fail_urlopen(request, timeout):
        raise error

    monkeypatch.setattr(acquisition, "urlopen", fail_urlopen)
    with pytest.raises(RuntimeError, match="OpenAlex acquisition failed"):
        acquisition.acquire(output_dir=tmp_path / "network-failure", sample_size=1)


def test_acquire_rejects_invalid_json(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(acquisition, "urlopen", lambda request, timeout: io.BytesIO(b"{bad json"))
    with pytest.raises(json.JSONDecodeError):
        acquisition.acquire(output_dir=tmp_path / "invalid-json", sample_size=1)


def test_acquire_rejects_more_records_than_requested(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _install_response(monkeypatch, _payload([_record(), _record("W2")]))
    output_dir = tmp_path / "oversized"
    with pytest.raises(ValueError, match="more records"):
        acquisition.acquire(output_dir=output_dir, sample_size=1)
    assert not output_dir.exists()


def test_main_reports_success_and_failure(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    expected = (tmp_path / "raw.json", tmp_path / "manifest.json")
    monkeypatch.setattr(acquisition, "acquire", lambda **kwargs: expected)
    assert acquisition.main(["--output-dir", str(tmp_path), "--sample-size", "1"]) == 0
    assert "Raw response:" in capsys.readouterr().out

    def fail_acquire(**kwargs):
        raise RuntimeError("synthetic acquisition failure")

    monkeypatch.setattr(acquisition, "acquire", fail_acquire)
    assert acquisition.main(["--output-dir", str(tmp_path)]) == 2
    assert "synthetic acquisition failure" in capsys.readouterr().err

# OpenAlex Acquisition Utility v0.1 — DRAFT

## Purpose

The repository includes a bounded metadata-only acquisition utility in `openalex_acquisition.py`. It is designed to retrieve a reproducible candidate sample from the OpenAlex Works API while retaining the exact query, raw response digest, retrieval timestamp and record identifiers.

The utility is not a dataset approval, ethics determination, benchmark execution, or authorization for pilot/confirmatory research.

## Query profile

Defaults:
- Endpoint: `https://api.openalex.org/works`
- Work type: journal article
- Publication dates: 2020-01-01 through 2025-12-31
- DOI: required
- Sample: 100 records maximum in one request
- Seed: 20261226
- Selected fields: work ID, DOI, title, publication date, type, primary location, topics and referenced-work IDs; author names, ORCIDs, authorship details and institutional affiliations are not selected
- Excluded fields: abstracts, full text, content and PDFs

The sample seed makes the API sample reproducible for a given provider dataset state. It does not guarantee that a future API call will return identical records after OpenAlex updates its underlying data. The raw response and its digest are therefore the authoritative record of a particular acquisition.

## Run

From the repository root, after reviewing the candidate terms and obtaining any required institutional approval:

    python openalex_acquisition.py --output-dir ./workspace/openalex-candidate

Optional bounded sample parameters:

    python openalex_acquisition.py --output-dir ./workspace/openalex-candidate --sample-size 100 --seed 20261226

The sample size is restricted to 1–100 so the utility performs one bounded request. It is a feasibility sample, not a statistical sample-size determination.

## Outputs

The output directory contains:
- `openalex-works-response.json`: exact raw API response;
- `openalex-acquisition-manifest.json`: query parameters, provider/license references, retrieval timestamp, record IDs, raw-response SHA-256 and manifest SHA-256. The manifest binds the acquisition to source-register entry `OPENALEX_API` and includes the provider citation.

Do not commit the acquired response or derived records to the public repository by default. Retain the files in an approved research workspace and apply the applicable access, retention, backup and ethics requirements. The manifest may be shared only after review for unintended disclosure and institutional requirements.

## Verification

Recompute the SHA-256 digest of the raw response and compare it with `raw_response_sha256`. Recompute the manifest digest over the manifest object with `manifest_sha256` omitted, using UTF-8 JSON with sorted keys and compact separators.

A matching digest establishes consistency with the captured bytes; it does not establish provider accuracy, semantic correctness, or independent annotation ground truth.

## Admission gate

Before this candidate is used as an empirical benchmark:
1. verify current OpenAlex terms and retain dated evidence;
2. obtain the institution’s written ethics-review or exemption determination, and confirm the data-management controls below;
3. inspect the acquired sample for schema suitability, missingness, duplicates and known limitations;
4. approve the invariant codebook and annotation plan;
5. freeze the acquisition manifest and benchmark inclusion rules;
6. establish independent annotation and adjudication.

No hypothesis testing or SCI-12/LENS pilot or confirmatory execution is authorized by this utility.

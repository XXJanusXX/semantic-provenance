# OpenAlex source and API review — 2026-12-26

**Review status:** Desk review completed against current public OpenAlex documentation. This is a source-level technical and licensing assessment, not legal advice, institutional ethics approval, dataset admission, or authorization to acquire or analyse records.

**Repository status:** Prepared on the research-readiness branch. No API request to retrieve Works records was made for this review. No dataset has been acquired.

## 1. Decision summary

OpenAlex standard API / standard snapshot remains a supplementary candidate for a metadata-only feasibility benchmark, subject to investigator and institutional review at acquisition time. It is not the primary benchmark for the approved proposal's Dravidian-language evaluation focus and cannot establish enterprise generalisability.

The standard OpenAlex data is stated by OpenAlex to be released under CC0. The legacy MAG-format snapshot is an explicit exception and is not in scope. The licence assigned to an underlying open-access copy of a scholarly work is a separate property of that location; it must not be confused with the licence under which OpenAlex releases its own aggregated metadata.

The proposed benchmark excludes abstracts, full text, PDFs and publisher-hosted content. It uses selected structured metadata fields only. This reduces content-rights exposure but does not replace an institutional rights, privacy or ethics assessment.

## 2. Official source review

The following official documentation was reviewed on 2026-12-26:

| Topic | Source finding | Implementation consequence |
|---|---|---|
| OpenAlex data licence | OpenAlex states that its data is released under CC0. The legacy MAG-format snapshot is an exception under ODC-BY. | Restrict the candidate to the standard API / standard snapshot. Do not use MAG format. |
| Authentication | Basic API queries can be made without a key. A free API key raises the daily usage budget and is recommended for sustained use. | A single bounded feasibility request does not require a key according to current documentation. If a key is later used, keep it outside source control and redact it from logs/manifests. |
| Rate limits | Current documentation describes credit-based daily budgets and per-second limits, with HTTP 429 for exceeded limits. | Record response headers and retrieval metadata where available; do not assume legacy limits. |
| Filtering | Works supports comma-separated filters and publication-date range filters. The Works filter reference documents `has_doi`. | The proposed type/date/DOI filter shape is supported by the current documentation. |
| Sampling | The current API reference documents `sample` and seeded sampling. | Preserve the exact sample size and seed. The seed does not freeze provider data across future updates. |
| Field selection | The API reference documents `select` to limit returned fields. | Continue to request only the predeclared metadata fields. Verify every selected field against the live response schema before admission. |

## 3. Candidate query profile

The supplementary candidate acquisition profile remains:

- Endpoint: `https://api.openalex.org/works`
- Work type: `article`
- Publication-date interval: 2020-01-01 through 2025-12-31
- DOI: required using the `has_doi:true` filter
- Sample ceiling: 100 records in one request
- Seed: 20261226
- Fields: `id`, `doi`, `display_name`, `publication_date`, `type`, `primary_location`, `topics`, and `referenced_works`
- Excluded author-level fields: `authorships`, author names, ORCIDs and institutional affiliations, consistent with the data-minimisation assessment
- Exclusions: abstracts, full text, content and PDFs

The filter and sample parameters are a feasibility query, not a frozen statistical sampling plan. The seed makes a sample repeatable for a given provider data state; it does not guarantee identical results after OpenAlex updates its corpus or sampling implementation.

The DOI filter is an OpenAlex work-record criterion. It does not establish that the underlying article is itself openly licensed, nor does a DOI establish scholarly validity.

## 4. Rights and provenance distinctions

Three separate concepts must be retained in the dataset register and manifest:

1. **OpenAlex dataset licence:** OpenAlex's statement that its own data is CC0.
2. **Underlying work/location licence:** a licence associated with a particular copy of a scholarly work, represented in OpenAlex location metadata. This is not the licence for OpenAlex's aggregated database.
3. **Research/institutional permission:** the investigator's and institution's determination that the proposed collection, processing, storage, analysis, publication and redistribution are permissible.

A CC0 statement for OpenAlex data must not be represented as a blanket licence for article full text, abstracts or publisher content. The planned exclusion of those content types remains in force.

## 5. API operational controls

Before any authorized acquisition:

- Recheck the current authentication and rate-limit documentation.
- Decide whether a free API key is needed. Do not request or create one without the investigator's explicit direction.
- If an API key is used, supply it through an environment variable or secret manager; never commit it, place it in a manifest, or print a request URL containing it.
- Capture the non-secret query parameters, UTC retrieval time, HTTP status, relevant rate-limit headers, API response metadata and exact raw response bytes.
- Record the current API documentation access date and any observed schema/version indicators.
- Validate the response against the predeclared field allowlist and exclusion rules.
- Retain the raw response and digest in the approved research workspace; do not commit acquired records to the public repository by default.

The current acquisition utility makes one bounded request and does not currently expose API-key configuration or persist response headers. These are implementation enhancements to consider before a larger or repeated acquisition. They are not required to run the current one-request feasibility profile, but the limitation must be documented.

## 6. Admission blockers

The source review does not clear the following gates:

- Investigator/institutional approval of the research use and data-handling plan.
- Privacy and ethics assessment, including whether the proposed metadata and any identifiers require additional safeguards.
- Final decision on storage, retention, backup, access control and publication/redistribution.
- Acquisition-time re-verification of OpenAlex terms and API behavior.
- Sample inspection for completeness, duplicate records, malformed values, representativeness and suitability for the invariant registry.
- Approval of the benchmark protocol, codebook and independent annotation arrangements.
- Frozen inclusion/exclusion rules and benchmark manifest.

No source records may be admitted to an empirical benchmark until these gates are documented as satisfied.

## 7. Sources reviewed

- OpenAlex, Licenses: https://help.openalex.org/data/licenses/
- OpenAlex, Authentication: https://help.openalex.org/api/authentication/
- OpenAlex, Filtering: https://help.openalex.org/api/filtering/
- OpenAlex, LLM Quick Reference (sampling and select-field reference): https://help.openalex.org/api/llm-quick-reference/
- OpenAlex, Snapshot: https://help.openalex.org/access/snapshot/
- OpenAlex, Deprecations: https://help.openalex.org/api/deprecations/

**Freeze rule:** This source review is a dated desk assessment only. Repeat the review immediately before acquisition and preserve the then-current terms and API documentation evidence. It does not authorize acquisition, annotation, pilot execution or confirmatory analysis.

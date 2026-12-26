# Dataset Eligibility and Acquisition Register v0.2 — DRAFT

**Status:** Candidate assessment completed at source-document level. OpenAlex is a supplementary scholarly-metadata candidate only; it does not satisfy the approved proposal's principal Dravidian-language evaluation focus or establish enterprise generalisability. No records have been acquired, frozen, annotated, or approved for empirical evaluation.

## Candidate decision summary

| Candidate | Proposed role | Source-level license assessment | Decision |
|---|---|---|---|
| OpenAlex standard API / standard snapshot | Supplementary scholarly-metadata source for source-record fidelity and reproducibility tooling | OpenAlex states that standard data is CC0, including API and standard snapshot data, with reuse and redistribution permitted. | Preferred candidate; conditional admission only |
| Crossref bibliographic metadata | Secondary source / cross-check | Crossref states that most bibliographic metadata is reusable without restriction and Crossref-generated data is CC0. Abstracts retain publisher/author copyright. | Secondary candidate; exclude abstracts unless separately cleared |
| Semantic Scholar Open Research Corpus (S2ORC) | Not selected | S2ORC is distributed under ODC-By 1.0, which introduces attribution and database-right obligations. | Defer; assess only if needed |

This is a source-level assessment, not legal advice or a final institutional determination. Re-check authoritative terms at acquisition time and retain dated copies or snapshots of applicable terms. The machine-readable entries are maintained in [research/source-register.json](../research/source-register.json), validated by [research-source-register.schema.json](../schemas/research-source-register.schema.json), under the [source citation and provenance policy](research-source-citation-and-provenance-policy-v0.1.md).

## OpenAlex candidate scope

Supplementary candidate: standard OpenAlex Works API, with a bounded, deterministic, query-defined sample. It must not replace the primary Dravidian-language/semantic-transformation benchmark required by the approved proposal.

Proposed scope:
- Entity type: scholarly works (/works).
- Work type: journal articles (type:article).
- Publication-date window: 2020-01-01 through 2025-12-31 inclusive (provisional).
- DOI: required where the selected API filter is supported and validated.
- Initial target: up to 100 works, subject to API sampling and eligibility yield.
- Candidate fields: OpenAlex work ID, DOI, title/display name, publication date, work type, source/location identifiers, topic identifiers, and selected stable relationship identifiers where returned.
- Exclude: author names, ORCIDs, authorship details, institutional affiliations, abstracts, full text, PDFs, publisher-hosted content, and third-party copyrighted text not independently cleared.
- Exclude the legacy MAG-format snapshot; this assessment applies only to standard OpenAlex API / standard snapshot data.

The proposed filter, sample size and field selection are design parameters, not a frozen sampling plan. The selected fields deliberately exclude authorships, author names, ORCIDs and institutional affiliations. Validate current API schema, filter syntax, selection behavior, rate limits and returned field availability before acquisition.

## Crossref secondary-source scope

Crossref may be used to independently cross-check DOI-level bibliographic metadata, subject to:
- retaining only fields whose reuse status is supported by Crossref's current metadata-license documentation;
- excluding abstracts and other content whose original rights remain with publishers/authors unless a separate license is verified;
- preserving DOI, source URL, retrieval timestamp and record-level license metadata where available;
- recording discrepancies rather than silently reconciling them.

Do not merge OpenAlex and Crossref fields into a single presumed ground-truth record without a documented field-level authority and conflict policy.

## Eligibility checklist

| Criterion | Required evidence | Status |
|---|---|---|
| Research relevance | Mapping from dataset fields/cases to RQ1–RQ3 and hypotheses | Proposed; pending protocol approval |
| Source provenance | Authoritative provider, stable source URL, API query and retrieval date | Provider identified; acquisition pending |
| License | Exact license text/version and dated evidence | CC0 stated by provider; acquisition-time verification pending |
| Redistribution | Explicit permission to package or redistribute data, if required | Provider-level permission stated for standard OpenAlex data; final review pending |
| Attribution | Required citation, notices and attribution text | Record provider citation and access date; final review pending |
| Privacy and ethics | Data minimisation, public-source assessment, no human participants in baseline scope, institutional ethics/privacy determination | Project-level safeguards specified; institutional determination pending |
| Dataset quality | Coverage, missingness, known bias, representativeness and limitations | Pending sample inspection |
| Annotation suitability | Unit of analysis, codebook fit and adjudication feasibility | Proposed case-by-invariant design; pending review |
| Leakage controls | Duplicate detection, source overlap and train/test separation | Pending |
| Reproducibility | Query, API/schema version where available, response archive, manifest and content digests | Acquisition procedure proposed; pending execution |
| Independent access | Confirmation that an independent evaluator can lawfully access the same version | Provider access is public; independent rerun not yet tested |

## Acquisition record

For each acquired dataset release, record:
- dataset name and provider;
- source-register ID and human-readable citation;
- authoritative source URL and API endpoint;
- exact query/filter, selected fields, sample seed and pagination details;
- API and schema documentation version or access date;
- retrieval timestamp in UTC and responsible researcher;
- license identifier, dated copy or archived reference, and permitted uses;
- research, modification, publication and redistribution permissions;
- data dictionary and schema;
- inclusion/exclusion criteria and record counts at each stage;
- privacy/ethics review reference;
- raw response archive digest and normalized manifest digest;
- case inventory digest and benchmark generator version;
- known limitations and residual risks;
- approval decision, approver and date.

## Admission rule

A candidate must not enter an empirical benchmark until its license, research-use permissions, data provenance, privacy/ethics position and reproducibility conditions have been reviewed. Do not infer redistribution rights from public availability. Do not commit restricted or copyrighted source data to this repository.

No dataset is bundled by this document. Synthetic software fixtures remain engineering tests and must not be relabelled as empirical observations or independent ground truth.

## Dated source review — 2026-12-26

A separate desk review of current OpenAlex documentation is recorded in [OpenAlex source and API review — 2026-12-26](implementation/openalex-source-review-2026-12-26.md). It confirms that OpenAlex currently states its own standard data is CC0 and that the legacy MAG-format snapshot is an exception. It also records current API authentication, rate-limit, filtering, sampling and field-selection documentation.

Important distinction: the CC0 statement applies to OpenAlex's own data release. It must not be confused with the licence attached to an underlying scholarly work copy in a primary_location or locations field. The proposed benchmark continues to exclude abstracts, full text, PDFs and publisher-hosted content. This dated desk review does not constitute legal advice, institutional approval, dataset admission or acquisition authorization.

## Source references

- OpenAlex licensing: https://help.openalex.org/data/licenses/
- OpenAlex pricing and reuse statement: https://help.openalex.org/access/pricing/
- OpenAlex API reference: https://help.openalex.org/api/
- OpenAlex snapshot documentation: https://help.openalex.org/access/snapshot/
- Crossref metadata licensing: https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-metadata-license-information/
- S2ORC license statement: https://github.com/allenai/s2orc

**Scope rule:** OpenAlex may support bounded scholarly-metadata transformation and provenance demonstrations only. The primary benchmark portfolio must separately operationalise the approved proposal's Dravidian-language emphasis and relevant semantic-transformation tasks. **Freeze rule:** This register remains a draft until the investigator verifies current terms, completes sample inspection and records applicable institutional approval.

# Dataset Eligibility and Acquisition Register v0.2 — DRAFT

**Status:** Candidate assessment completed at source-document level. OpenAlex is a supplementary scholarly-metadata candidate only; it does not satisfy the approved proposal's principal Dravidian-language evaluation focus or establish enterprise generalisability. No records have been acquired, frozen, annotated, or approved for empirical evaluation.

## Candidate decision summary

| Candidate | Proposed role | Source-level license assessment | Decision |
|---|---|---|---|
| AI4Bharat IN22-Gen / IN22-Conv | Primary Dravidian-language parallel evaluation candidate (Tamil, Telugu, Kannada, Malayalam configurations) | Dataset cards state CC-BY-4.0; Hugging Face access is gated by acceptance of access conditions and sharing account information. | Preferred primary candidate; source terms and exact revision must be verified |
| OpenAlex standard API / standard snapshot | Supplementary scholarly-metadata source for source-record fidelity and reproducibility tooling | OpenAlex states that standard data is CC0, including API and standard snapshot data, with reuse and redistribution permitted. | Supplementary candidate; conditional admission only |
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

## IN22 Dravidian-language benchmark candidate

The preferred primary candidate for the approved proposal's Dravidian-language emphasis is the AI4Bharat IN22 evaluation suite:

- **IN22-Gen:** 1,024 aligned sentences across 22 Indic languages and 506 translation directions, drawn from Wikipedia and web sources across multiple domains.
- **IN22-Conv:** 1,503 conversational sentences across 22 Indic languages and 506 directions, with conversation/document identifiers, sentence order, speaker and turn metadata.
- Candidate Dravidian configurations: Kannada (`kan_Knda`), Malayalam (`mal_Mlym`), Tamil (`tam_Taml`) and Telugu (`tel_Telu`), paired with English or other approved language configurations where justified.
- The Hugging Face dataset cards state CC-BY-4.0 and require acceptance of access conditions and sharing Hugging Face account information before file access. Verify and retain those terms, attribution requirements and the exact dataset revision before acquisition. Do not presume institutional ethics review is mandatory for a public, licensed dataset where no human participants or restricted personal data are involved; document applicability where institutional rules require it.
- IN22 is a translation evaluation resource, not pre-adjudicated ground truth for LENS semantic invariants. Selected cases require the frozen sole-researcher blinded reference-assessment procedure. Source-derived researcher labels must remain distinct from the independent-reference basis required for H3; deterministic synthetic oracle labels, if used, are limited to their declared operators and must be admitted by the frozen SAP.
- Preserve all aligned translations of the same source sentence in one partition. For IN22-Conv, keep every turn from a `doc_id` in the same partition to prevent conversation leakage.
- The initial candidate does not cover every Dravidian language (for example, Tulu) and does not by itself establish enterprise generalisability.

Official dataset cards: [IN22-Gen](https://huggingface.co/datasets/ai4bharat/IN22-Gen) and [IN22-Conv](https://huggingface.co/datasets/ai4bharat/IN22-Conv). Source documentation: [AI4Bharat IndicTrans2](https://github.com/AI4Bharat/IndicTrans2). Accessed 2026-12-27. Record exact revision and file digests at admission.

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
| Privacy and ethics | Data minimisation, public-source assessment and documented applicability of institutional ethics/privacy requirements; no external human participants in the baseline design | Source-specific applicability to be recorded; no blanket review requirement assumed |
| Dataset quality | Coverage, missingness, known bias, representativeness and limitations | Pending sample inspection |
| Reference-assessment suitability | Unit of analysis, codebook fit, sole-researcher feasibility and H3 independent-reference eligibility | Proposed case-by-invariant design; pending review |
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
- any applicable privacy/ethics determination or documented reason that no institutional review is required;
- raw response archive digest and normalized manifest digest;
- case inventory digest and benchmark generator version;
- known limitations and residual risks;
- approval decision, approver and date.

## Source eligibility rule

A candidate may be used in an empirical benchmark after its licence, access conditions, research-use permissions, data provenance, privacy/data-handling applicability and reproducibility conditions have been checked and recorded. Institutional ethics review is not presumed for every public, licensed, non-participant dataset; follow the applicable institutional rules and document the decision. Do not infer redistribution rights from public availability. Do not commit restricted or copyrighted source data to this repository.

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

**Scope rule:** IN22-Gen/IN22-Conv are the primary Dravidian-language dataset candidates, subject to source licence/access verification, exact revision pinning, sample inspection and the sole-researcher reference-assessment protocol. No blanket institutional review or formal dataset-admission requirement is presumed for public, licensed, non-participant use; document any determination required by institutional rules. OpenAlex may support bounded supplementary scholarly-metadata transformation and provenance demonstrations only. Enterprise-style synthetic/anonymized cases remain a separate supporting layer and cannot be inferred from IN22 results. **Freeze rule:** This register remains a draft until the investigator verifies current terms, completes sample inspection and records the source-eligibility decision.

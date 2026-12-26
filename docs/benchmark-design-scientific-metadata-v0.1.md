# Scientific Metadata Benchmark Design v0.1 — DRAFT

**Status:** Proposed benchmark design for review. No dataset acquisition, annotation exercise, pilot, or confirmatory execution is authorized by this document.

## 1. Purpose and research alignment

The benchmark is intended to evaluate the software framework's ability to preserve task-relevant semantic information across structured metadata transformations, establish verifiable provenance and support reproducible evaluation.

- **RQ1:** assess whether semantic invariants are preserved or changed by controlled transformations.
- **RQ2:** assess whether canonicalization, digests, signatures and provenance records detect integrity changes and preserve traceability.
- **RQ3:** assess whether a benchmark can be reconstructed from documented source records, transformation specifications, manifests and versioned procedures.

The benchmark does not establish the truth or quality of scholarly claims. It evaluates fidelity to declared source-record semantics and transformation-specific expected outcomes.

## 2. Two complementary benchmark layers

### Layer A — Controlled synthetic cases

Generate machine-readable records with known ground truth and explicit transformation specifications. This layer tests edge cases that may be rare in naturally occurring metadata:
- omitted or introduced fields;
- entity substitution;
- identifier substitution;
- relation changes (e.g., author-to-work or institution-to-authorship association);
- polarity or status reversal where the schema supports such a field;
- temporal shifts;
- unit conversion and unit errors where applicable;
- contradiction between duplicated or linked fields;
- malformed identifiers and broken references;
- Unicode, normalization and canonicalization edge cases.

Each case must record its generator version, seed, source template (if any), transformation operator, expected invariant outcomes and case digest. Purely synthetic cases must be labelled as synthetic.

### Layer B — OpenAlex-derived scholarly metadata

Subject to admission review, use a bounded sample of standard OpenAlex Works API records as source templates. Construct controlled transformations over selected metadata fields and relationships. Preserve a link to the source work ID and exact acquisition record.

The real-world layer is therefore a **source-grounded transformation benchmark**, not a claim that provider metadata is complete, error-free or authoritative ground truth about the underlying research.

## 3. Provisional source query design

Candidate endpoint: https://api.openalex.org/works

Provisional filter:
- type:article
- publication date from 2020-01-01 through 2025-12-31
- DOI present, if the current API supports the proposed filter as expected.

Provisional sample target: up to 100 works, with a fixed documented sample seed where API sampling is used. The actual query, seed, response metadata, retrieval time and complete selected-field list must be recorded before a dataset release is frozen.

Candidate selected fields:
- id
- doi
- display_name
- publication_date
- type
- primary_location
- topics
- referenced_works only if the current response schema supports it and the field is needed.

Author-level fields (authorships, author names, ORCIDs and institutional affiliations) are excluded from this benchmark profile, consistent with the data-minimisation assessment.

Exclude abstract, full text, PDF content and publisher-hosted content from the initial benchmark. The standard OpenAlex API/standard snapshot is the candidate; do not use the legacy MAG-format snapshot under this plan.

This query is an acquisition proposal, not a frozen sample definition. Confirm filter syntax and select-field behavior against current API documentation before execution.

## 4. Unit of analysis and case construction

Proposed unit: **one source record × one declared transformation × one invariant assessment**.

A benchmark case should contain:
1. stable case ID;
2. source provider and source-record ID;
3. source-record digest;
4. transformation operator and version;
5. transformed-record digest;
6. declared invariant set;
7. expected outcome per invariant;
8. evidence path(s) in source and transformed records;
9. applicability rationale;
10. generator and schema versions.

A case may contain multiple invariant assessments. Do not treat multiple invariants from one source record as independent observations without an explicit statistical rationale.

## 5. Semantic invariant families

The following are candidate families; final inclusion and operational definitions require codebook review:
- identity invariants: work, author, institution and source identifiers;
- authorship invariants: author identity, author order and work association;
- affiliation invariants: author-to-institution relationships;
- bibliographic invariants: title, publication date and work type;
- topical invariants: topic identifier and its association with the work;
- reference invariants: referenced-work identifiers and link direction, if included.

Do not infer semantic equivalence solely from string similarity. Define normalization rules separately from semantic preservation rules.

## 6. Annotation and adjudication

The existing provisional annotation approach is retained:
- two independent annotators assess the same frozen item inventory;
- annotators are blinded to each other's labels;
- disagreements are retained;
- a third independent adjudicator records a reasoned resolution;
- codebook version, item inventory digest, annotator identifiers, timestamps and adjudication rationale are retained.

Before annotation begins, define how to distinguish PRESERVED, OMITTED, INTRODUCED, SUBSTITUTED, CONTRADICTION, UNKNOWN and NOT_APPLICABLE in the specific metadata context. Do not assume all taxonomy labels apply to every invariant family.

The expected outcomes for controlled synthetic perturbations may be specified by their generator, but should be validated by an independent review process before they are used as benchmark ground truth. Source-derived cases must not be described as independently adjudicated ground truth until that process has occurred.

## 7. Partitioning and leakage controls

Partition at the source-work level, not at the individual transformation-case level, so that variants derived from the same work cannot appear across partitions.

Proposed partition labels: development, validation and held-out evaluation. Ratios and sample counts remain undecided until a sample inspection and power/precision rationale are completed.

Deduplicate using stable OpenAlex IDs and DOI where available; document DOI normalization and merged-record handling. Preserve original source IDs even when duplicates are excluded.

## 8. Integrity and provenance requirements

For each acquisition:
- archive exact API request parameters and response payloads;
- record UTC retrieval timestamp and API response metadata;
- compute SHA-256 digests for raw response files, normalized records, case manifests and benchmark packages;
- record canonicalization profile and version explicitly;
- sign release manifests only after key-management and trust configuration are approved;
- distinguish integrity verification from provider truth and semantic correctness.

A digest detects byte-level changes relative to a known digest; it does not prove source accuracy. A valid signature proves control of a signing key under the configured trust model; it does not prove institutional identity unless that identity is separately established.

## 9. Statistical protocol dependencies

No sample size, endpoint, estimand, threshold, statistical test, confidence interval method, alpha allocation or multiplicity procedure is selected here.

The final SAP must be completed only after:
- the exact benchmark population and sampling frame are established;
- invariant families and annotation procedures are approved;
- the independent ground-truth process is specified;
- baseline and governed conditions are operationally defined;
- case clustering and repeated-measure structure are addressed;
- missing, invalid and non-evaluable outcomes are defined;
- precision or sample-size rationale is documented.

No hypothesis testing or pilot/confirmatory execution is authorized by this draft.

## 10. Admission and release gates

A benchmark release requires:
1. verified source license and institutional eligibility review;
2. acquisition manifest and immutable source-response digests;
3. approved schema and codebook;
4. independent annotation and adjudication records;
5. deduplication and leakage audit;
6. benchmark manifest and generator version;
7. independent reconstruction procedure;
8. separate authorization for any governed pilot or confirmatory execution.

## 11. Known limitations

- OpenAlex metadata aggregates information from multiple sources and may contain omissions, merges, stale affiliations or incorrect classifications.
- Provider metadata should be treated as a source record, not as ground truth about the underlying scholarly work.
- The initial design excludes abstracts and full text; it therefore evaluates structured metadata transformations rather than full natural-language semantic preservation.
- A bounded API sample may be affected by API changes, sampling behavior and provider updates; immutable response archives and digests are necessary.
- Results from scholarly metadata do not, by themselves, establish generalisability to biomedical, enterprise or unrestricted natural-language domains.
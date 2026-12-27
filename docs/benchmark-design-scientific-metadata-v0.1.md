# Scientific Metadata Benchmark Design v0.1 — DRAFT

**Status:** Proposed benchmark design for review. No dataset acquisition, annotation exercise, pilot, or confirmatory execution is authorized by this document.

## 1. Purpose and research alignment

The benchmark is intended to evaluate the software framework's ability to preserve task-relevant semantic information across structured metadata transformations, establish verifiable provenance and support reproducible evaluation.

- **RQ1:** assess whether semantic invariants are preserved or changed by controlled transformations.
- **RQ2:** assess whether canonicalization, digests, signatures and provenance records detect integrity changes and preserve traceability.
- **RQ3:** assess whether a benchmark can be reconstructed from documented source records, transformation specifications, manifests and versioned procedures.

The benchmark does not establish the truth or quality of scholarly claims. It evaluates fidelity to declared source-record semantics and transformation-specific expected outcomes.

## 2. Controlled experimental conditions and confirmatory mapping

The approved proposal defines the following conditions. The condition labels and roles are fixed by the proposal; implementation readiness and execution authorization are separate matters.

| Condition | Definition | Role in the approved design |
|---|---|---|
| B0 | Direct transformation | Reference/diagnostic condition |
| B1 | Ollama-mediated direct transformation | Direct baseline for H1 and H2; adapter implemented, live runtime validation pending |
| B2 | Semantic/ontological mediation | Diagnostic/supporting comparator |
| B3 | Ollama with LENS contract and semantic validation | Governed condition for H1 and H2; end-to-end orchestration and matched-run validation pending |
| B4 | B3 plus conventional integrity and provenance mechanisms | Comparison condition for H4 |
| B5 | B4 plus distributed-ledger technology | Optional and deferred; outside the core four-hypothesis confirmatory design |

The confirmatory mappings are:

- **H1 (primary):** B3 versus B1 on Semantic Fidelity (SF).
- **H2 (secondary):** B3 versus B1 on Reconciliation Failure Rate (RFR).
- **H3 (secondary):** semantic-loss detector outputs versus prespecified reference labels on positive semantic-loss boundary cases. Reference labels may be deterministic synthetic oracle labels or researcher-assigned, source-supported labels; the SAP must identify the confirmatory reference-label population.
- **H4 (secondary):** B4 versus B3 on Provenance Continuity (PC).
- **RQ3:** reproducibility criteria and complete execution/evidence accounting; no separate confirmatory hypothesis.

B0 and B2 are diagnostic/supporting conditions. B5/DLT is deferred and exploratory, not a confirmatory H5. Do not add a DLT hypothesis or infer DLT superiority. For B1/B3 comparisons, hold model version, task, input, schema, environment and permitted resources constant where possible. Record additional calls, retries, tokens, latency and human repair as part of the whole governance-package comparison.

## 3. Three complementary benchmark layers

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

### Layer B — Dravidian-language parallel benchmark candidate (IN22)

Subject to institutional and dataset-admission review, use the AI4Bharat IN22-Gen and IN22-Conv evaluation resources as the primary multilingual/Dravidian-language candidate. Their dataset cards describe 22-language aligned evaluation sets and identify Tamil (`tam_Taml`), Telugu (`tel_Telu`), Kannada (`kan_Knda`) and Malayalam (`mal_Mlym`) configurations.

- IN22-Gen contains 1,024 aligned sentences across 22 languages and 506 directions, covering multiple domains from Wikipedia and web sources.
- IN22-Conv contains 1,503 conversational sentences across 22 languages and 506 directions, with conversation/document, sentence-order, speaker and turn metadata.
- The dataset cards state CC-BY-4.0. Hugging Face access requires acceptance of the access conditions and sharing account information. This is a candidate source-level assessment only; obtain institutional determination and review the exact access terms before downloading.
- Use only approved language configurations and pin the exact dataset revision, source files and digests. Do not assume the full 22-language set is required for the dissertation.
- IN22 is a translation benchmark, not reference labels for LENS semantic invariants. The designated researcher applies the frozen codebook to selected source/transformed cases and records evidence and rationale. These are researcher-assigned, source-supported reference labels, not independently adjudicated ground truth.
- Keep all aligned language variants of the same source sentence in one partition. For IN22-Conv, group by `doc_id` so every turn from one conversation remains in a single partition.
- The initial four-language subset does not cover every Dravidian language (including Tulu) and cannot alone establish enterprise generalisability.

Official source records: [IN22-Gen dataset card](https://huggingface.co/datasets/ai4bharat/IN22-Gen), [IN22-Conv dataset card](https://huggingface.co/datasets/ai4bharat/IN22-Conv), and [AI4Bharat IndicTrans2 repository](https://github.com/AI4Bharat/IndicTrans2). Accessed 2026-12-27. No data has been downloaded or admitted.

### Layer C — OpenAlex-derived scholarly metadata

Subject to admission review, use a bounded sample of standard OpenAlex Works API records as source templates. Construct controlled transformations over selected metadata fields and relationships. Preserve a link to the source work ID and exact acquisition record.

The real-world layer is therefore a **source-grounded transformation benchmark**, not a claim that provider metadata is complete, error-free or authoritative ground truth about the underlying research.

## 4. Provisional source query design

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

## 5. Unit of analysis and case construction

Proposed unit: **one source record × one declared transformation × one invariant assessment**. For IN22, retain the dataset name, exact revision, language-pair configuration and aligned sentence ID; for IN22-Conv also retain `doc_id` and `sent_id`. For OpenAlex, retain the OpenAlex Work ID.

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

## 6. Semantic invariant families

The following are candidate families; final inclusion and operational definitions require codebook review:
- entity identity invariants: stable entity and source identifiers;
- relation invariants: entity-to-entity association, relation type and direction;
- polarity and negation invariants;
- temporal ordering and time-reference invariants;
- modality, quantification and constraint invariants;
- quantity and unit invariants where applicable;
- bibliographic, topical and reference invariants for the supplementary OpenAlex layer only.

Do not infer semantic equivalence solely from string similarity. Define normalization rules separately from semantic preservation rules.

## 7. Researcher-led reference-label procedure

The principal researcher is the designated annotator under this provisional design. A second annotator, third-party adjudicator or external expert is optional, not mandatory, unless the approved proposal or applicable institutional determination expressly requires one.

- Freeze the codebook, invariant registry, decision rules and item inventory before assigning labels.
- Conceal detector predictions and condition-level results until the reference-label inventory is frozen.
- For controlled synthetic perturbations, derive oracle labels deterministically from the known generator/operator specification. Preserve generator version, seed, operator, source/target digests and expected invariant outcomes; keep the oracle manifest separate from detector inputs until predictions are committed.
- For source-derived cases, the researcher assigns labels by applying the frozen codebook to source and transformed evidence. Describe these as researcher-assigned, source-supported reference labels, not independent or independently adjudicated ground truth.
- Record case/invariant IDs, label, rationale, evidence references, applicability, uncertainty, codebook version, inventory digest and timestamps. Preserve corrections in an append-only history.
- Mark unresolved cases UNKNOWN rather than forcing adjudication. Optional expert review may be reported as a separate robustness check without replacing the original researcher assessment.

Before annotation begins, define how to distinguish PRESERVED, OMITTED, INTRODUCED, SUBSTITUTED, CONTRADICTION, UNKNOWN and NOT_APPLICABLE in the specific metadata context. Do not assume all taxonomy labels apply to every invariant family.

Predefine a repeat-assessment subset and washout interval for an intra-rater consistency check. Report exact agreement and a label-transition table. Cohen's kappa is not mandatory for a single annotator; use an agreement statistic only where justified by the design and frozen SAP.

## 8. Partitioning and leakage controls

Partition at the source-unit level, not the individual transformation-case level. For IN22-Gen, keep aligned language variants and transformed variants of the same sentence together. For IN22-Conv, keep every turn sharing a `doc_id` in one partition. For OpenAlex, keep all variants of a Work ID together. This prevents source-level leakage across partitions.

Proposed partition labels: development, validation and held-out evaluation. Ratios and sample counts remain undecided until a sample inspection and power/precision rationale are completed.

Deduplicate using stable OpenAlex IDs and DOI where available; document DOI normalization and merged-record handling. Preserve original source IDs even when duplicates are excluded.

## 9. Integrity and provenance requirements

For each acquisition:
- archive exact API request parameters and response payloads;
- record UTC retrieval timestamp and API response metadata;
- compute SHA-256 digests for raw response files, normalized records, case manifests and benchmark packages;
- record canonicalization profile and version explicitly;
- sign release manifests only after key-management and trust configuration are approved;
- distinguish integrity verification from provider truth and semantic correctness.

A digest detects byte-level changes relative to a known digest; it does not prove source accuracy. A valid signature proves control of a signing key under the configured trust model; it does not prove institutional identity unless that identity is separately established.

## 10. Statistical protocol dependencies

No sample size, endpoint, estimand, threshold, statistical test, confidence interval method, alpha allocation or multiplicity procedure is selected here.

The final SAP must be completed only after:
- the exact benchmark population and sampling frame are established;
- invariant families and annotation procedures are approved;
- the reference-label authority is specified, including synthetic oracle derivation and researcher-assigned source-supported labels;
- baseline and governed conditions are operationally defined;
- case clustering and repeated-measure structure are addressed;
- missing, invalid and non-evaluable outcomes are defined;
- precision or sample-size rationale is documented.

No hypothesis testing or pilot/confirmatory execution is authorized by this draft.

## 11. Admission and release gates

A benchmark release requires:
1. verified source license and institutional eligibility review;
2. acquisition manifest and immutable source-response digests;
3. approved schema and codebook;
4. frozen reference-label inventory, synthetic oracle derivation records and researcher annotation provenance;
5. deduplication and leakage audit;
6. benchmark manifest and generator version;
7. independent reconstruction procedure;
8. separate authorization for any governed pilot or confirmatory execution.

## 12. Known limitations

- IN22 is a translation evaluation benchmark; its aligned translations are not reference labels for the LENS semantic-invariant taxonomy.
- IN22 coverage is limited to the published languages and configurations; the initial Dravidian subset covers Tamil, Telugu, Kannada and Malayalam, not all Dravidian languages.
- IN22 does not by itself represent enterprise transformation workflows or prove enterprise generalisability.
- OpenAlex metadata aggregates information from multiple sources and may contain omissions, merges, stale affiliations or incorrect classifications.
- Provider metadata should be treated as a source record, not as ground truth about the underlying scholarly work.
- The initial design excludes abstracts and full text; it therefore evaluates structured metadata transformations rather than full natural-language semantic preservation.
- A bounded API sample may be affected by API changes, sampling behavior and provider updates; immutable response archives and digests are necessary.
- Results from scholarly metadata do not, by themselves, establish generalisability to biomedical, enterprise or unrestricted natural-language domains.
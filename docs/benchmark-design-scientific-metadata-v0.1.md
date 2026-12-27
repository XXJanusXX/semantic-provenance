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
- **H3 (secondary):** semantic-loss detector outputs versus an independently established ground-truth reference on prespecified positive semantic-loss boundary cases. The principal researcher may establish the H3 reference ground truth as the sole assessor, provided the assessment is independently conducted from detector predictions and condition outcomes, follows a frozen codebook, and is grounded in source evidence or a prespecified deterministic oracle. The SAP must define the eligible case strata, authority, performance criteria and analysis before confirmatory use. The proposal does not require a second annotator or third adjudicator.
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

Use the AI4Bharat IN22-Gen and IN22-Conv evaluation resources as the primary multilingual/Dravidian-language candidate after verifying the provider licence, access conditions, exact revision and data-handling requirements. Do not presume institutional ethics review is mandatory for a public, licensed dataset when no human participants or restricted personal data are involved; document the applicability decision where institutional rules require it. Their dataset cards describe 22-language aligned evaluation sets and identify Tamil (`tam_Taml`), Telugu (`tel_Telu`), Kannada (`kan_Knda`) and Malayalam (`mal_Mlym`) configurations.

- IN22-Gen contains 1,024 aligned sentences across 22 languages and 506 directions, covering multiple domains from Wikipedia and web sources.
- IN22-Conv contains 1,503 conversational sentences across 22 languages and 506 directions, with conversation/document, sentence-order, speaker and turn metadata.
- The dataset cards state CC-BY-4.0. Hugging Face access requires acceptance of the access conditions and sharing account information. Review and retain the exact access terms, licence evidence, attribution requirements and selected revision before acquisition. Any institutional ethics/privacy review is conditional on applicable institutional rules and the actual data use; it is not presumed solely because the dataset is multilingual.
- Use only approved language configurations and pin the exact dataset revision, source files and digests. Do not assume the full 22-language set is required for the dissertation.
- IN22 is a translation benchmark, not automatically ground truth for LENS semantic invariants. The principal researcher may independently assess each selected case/invariant against the source/target evidence under the frozen codebook, blinded to detector predictions, condition identity and outcome metrics. These sole-researcher labels may serve as H3 reference ground truth for the bounded source-fidelity question when the source authority, decision rules and eligibility are prespecified in the SAP. They do not establish truth beyond the named source/context, and they are not inter-rater adjudication or external validation.
- Keep all aligned language variants of the same source sentence in one partition. For IN22-Conv, group by `doc_id` so every turn from one conversation remains in a single partition.
- The initial four-language subset does not cover every Dravidian language (including Tulu) and cannot alone establish enterprise generalisability.

Official source records: [IN22-Gen dataset card](https://huggingface.co/datasets/ai4bharat/IN22-Gen), [IN22-Conv dataset card](https://huggingface.co/datasets/ai4bharat/IN22-Conv), and [AI4Bharat IndicTrans2 repository](https://github.com/AI4Bharat/IndicTrans2). Accessed 2026-12-27. No data has been downloaded or admitted.

### Layer C — OpenAlex-derived scholarly metadata

After verifying current API terms, selected fields, source provenance and privacy applicability, use a bounded sample of standard OpenAlex Works API records as source templates. Construct controlled transformations over selected metadata fields and relationships. Preserve a link to the source work ID and exact acquisition record.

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

## 7. Sole-researcher initial assessment and H3 ground-truth governance

The principal researcher serves as the sole independent reference assessor and ground-truth decision-maker. Independence means that reference decisions are made from frozen source evidence, declared semantic invariants and prespecified decision rules without access to detector predictions, condition outcomes or hypothesis results. This is procedural and evidentiary independence, not independent-person or inter-rater independence. The proposal does not prescribe exactly two annotators or a third adjudicator. The SAP must define the eligible case strata, source/oracle authority, blinding controls, performance criteria and analysis before confirmatory use.

### 7.1 Freeze and blind

- Freeze and hash the codebook, invariant registry, applicability/comparison rules, positive-boundary-case definitions and complete source-case inventory before assessment.
- Assign opaque case IDs and mask condition labels, model identifiers, detector predictions and outcome metrics wherever feasible.
- The researcher may inspect source records, transformed records and contextual materials permitted by the frozen protocol, but must not see detector predictions, automated labels, B1/B3 comparison results or hypothesis results during reference assessment.
- Keep the reference-label ledger separate from detector inputs and outputs.
- Freeze and hash the completed label ledger before any unblinding or join with detector results.
- Record the unblinding event, join procedure, joined-data digest and deviations.

### 7.2 Evidence-led assessment

For each case/invariant, the researcher records one approved label, source and target evidence paths/spans, applicability rationale, decision rationale, source-authority limitation, uncertainty, codebook/registry versions, assessor identifier, timestamp and inventory digest. Ambiguous or insufficient cases remain UNKNOWN. Corrections are append-only, preserving original and revised decisions.

### 7.3 Label-source strata

- **Source-derived cases:** call the output `SOLE_RESEARCHER_INDEPENDENT_REFERENCE_LABELS`. The sole researcher establishes these labels from the named source record and permitted context while blinded to detector and condition outcomes. They may serve as H3 reference ground truth for the bounded source-fidelity construct when source authority, evidence sufficiency and eligibility are prespecified in the SAP. Claims remain limited to fidelity against the named source/context; they do not assert wider-world truth.
- **Controlled synthetic cases:** deterministic generator/operator outcomes may be recorded as `SYNTHETIC_ORACLE_LABELS`, with generator version, seed, operator, source/target digests and expected invariant outcomes. A frozen oracle can provide an independent reference for the specific synthetic cases it deterministically defines, provided its expected outcomes are fixed independently of detector outputs, kept separate from detector inputs, and its eligibility is approved in the SAP. Claims are bounded to encoded operators and invariants; synthetic oracle evidence does not establish independent ground truth for real-world/source-derived cases.
- Do not pool these strata as though they have the same authority. The frozen SAP must specify which independently grounded strata enter H3, justify their eligibility, and report synthetic-oracle and source-derived researcher-assessed results separately. If source evidence or deterministic oracle rules are insufficient to establish a defensible reference for a stratum, exclude it from confirmatory H3 or report it as descriptive/exploratory; do not overstate the authority of its labels.

### 7.4 Repeatability and limitations

Predeclare a repeat-assessment subset and washout interval. During repeat assessment, do not consult earlier labels, rationales or detector outputs. Report exact agreement, label transitions and unresolved changes. This measures intra-rater repeatability only, not inter-rater agreement, independent adjudication or independent replication.

The procedure cannot eliminate prior knowledge, interpretive bias or expectation effects from a sole researcher. Mitigate and report these limitations through blinding, frozen decision rules, direct evidence, opaque IDs, append-only history, conservative UNKNOWN handling and prespecified sensitivity analyses.

Before empirical use, define label semantics for PRESERVED, OMITTED, INTRODUCED, SUBSTITUTED, CONTRADICTION, UNKNOWN and NOT_APPLICABLE in each invariant family. No label is assigned where the approved taxonomy does not apply.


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
- the sole-researcher reference-assessment process, blinding, source-authority rules and synthetic-oracle strata are specified;
- baseline and governed conditions are operationally defined;
- case clustering and repeated-measure structure are addressed;
- missing, invalid and non-evaluable outcomes are defined;
- precision or sample-size rationale is documented.

No hypothesis testing or pilot/confirmatory execution is authorized by this draft.

## 11. Source eligibility and release checks

A benchmark release requires:
1. verified source licence, access conditions, attribution and documented applicability of any institutional privacy/ethics requirements;
2. acquisition manifest and immutable source-response digests;
3. approved schema and codebook;
4. frozen sole-researcher reference-label ledger, source evidence, synthetic-oracle manifest and append-only correction history;
5. deduplication and leakage audit;
6. benchmark manifest and generator version;
7. independent reconstruction procedure;
8. separate authorization for any governed pilot or confirmatory execution.

## 12. Known limitations

- IN22 is a translation evaluation benchmark; aligned translations are not labels for the LENS semantic-invariant taxonomy. Sole-researcher labels assess fidelity to selected source/target evidence under the frozen codebook.
- IN22 coverage is limited to the published languages and configurations; the initial Dravidian subset covers Tamil, Telugu, Kannada and Malayalam, not all Dravidian languages.
- IN22 does not by itself represent enterprise transformation workflows or prove enterprise generalisability.
- OpenAlex metadata aggregates information from multiple sources and may contain omissions, merges, stale affiliations or incorrect classifications.
- Provider metadata should be treated as a source record, not as ground truth about the underlying scholarly work.
- The initial design excludes abstracts and full text; it therefore evaluates structured metadata transformations rather than full natural-language semantic preservation.
- A bounded API sample may be affected by API changes, sampling behavior and provider updates; immutable response archives and digests are necessary.
- Results from scholarly metadata do not, by themselves, establish generalisability to biomedical, enterprise or unrestricted natural-language domains.
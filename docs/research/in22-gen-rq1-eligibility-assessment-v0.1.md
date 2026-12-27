# IN22-Gen dataset eligibility assessment for RQ1 — v0.1

**Assessment status:** Provisional researcher assessment; not a dataset-admission decision  
**Dataset:** `ai4bharat/IN22-Gen`  
**Pinned revision:** `e042ab3d3063110b1a85efa0a59bdbf8553bb928`  
**Assessment date:** 2026-12-28  
**Research methodology:** Design Science Research Methodology (DSRM)  
**Admission state:** `PENDING_RESEARCHER_REVIEW`

## 1. Purpose and decision boundary

This assessment evaluates whether the acquired IN22-Gen test split can support bounded RQ1 diagnostic work on semantic-preservation measurement and evidence handling.

It does not admit the dataset for confirmatory H1 testing, establish independent ground truth, authorize a final benchmark partition, or claim that translation pairs are independently verified semantic labels.

The controlling SAP identifies Semantic Fidelity (SF) as the primary endpoint, H1 as the sole primary hypothesis, and B3 versus B1 as the primary comparison. The executable SAP remains incomplete: exact inferential settings, sample-size/precision rationale, missingness and exclusion rules, and authorization must be reconciled before confirmatory execution.

## 2. Dataset profile and acquisition evidence

The pinned acquisition contains one `test` split with 1,024 rows and 29 columns. It includes:

- English segment text (`eng_Latn`);
- 22 Indic-language segment columns;
- context, source, URL, domain, word-count and bucket metadata.

The reacquisition at the same pinned revision produced a decoded representation whose four files were byte-identical to the original local decoded representation. The original manifest did not retain a provider-snapshot inventory, so provider-snapshot reproducibility is not established.

All 1,024 rows have populated language values in the reported audit. The four Dravidian language columns include Tamil (`tam_Taml`), Telugu (`tel_Telu`), Kannada (`kan_Knda`) and Malayalam (`mal_Mlym`).

## 3. Provenance coverage and grouping constraints

The source metadata divides the 1,024 rows into two equally sized source strata:

| Source | Rows | URL coverage | Assessment |
|---|---:|---:|---|
| `wiki` | 512 | 512 URLs present | Candidate for URL-based source grouping, subject to canonical-identity checks |
| `web` | 512 | 0 URLs present | No row-level URL or source/document identifier available in the acquired fields |

The web-source records must not be described as malformed or discarded merely because URLs are absent. The provider documentation/audit context indicates that these records can originate from PDF and other non-crawlable material. However, the available metadata does not identify the underlying document. Consequently, document-level grouping and leakage control cannot be established for this stratum from the acquired fields alone.

### 3.1 Wikipedia URL grouping

The 512 Wikipedia rows contain 410 distinct raw URLs. The raw URL group-size profile is:

- 337 groups of size 1;
- 51 groups of size 2;
- 16 groups of size 3;
- 5 groups of size 4;
- 1 group of size 5.

This yields 73 repeated raw-URL groups covering 175 rows.

The deterministic offline URL normalizer produced 397 normalized Wikipedia groups covering 495 rows. Seventeen `en.wikivoyage.org` records are outside the normalizer's exact `en.wikipedia.org` scope. They remain part of the dataset and are not dropped by this assessment.

The normalizer is lexical only. It does not resolve redirects, page moves, aliases, or canonical Wikipedia page identity. A candidate typo/alias pair has been observed in the raw URL set (`Help:Maintainance_template_removal` and `Help:Maintenance_template_removal`). These must remain distinct pending redirect/canonical-page verification. Normalized keys are therefore provisional source-group keys, not proven document identities.

### 3.2 Context is not a source identifier

There are 885 unique non-empty context strings. Repeated-context diagnostics identified 128 multirow groups. No repeated-context group crossed the `source` field, but 22 crossed `domain`, and two contained multiple non-empty URLs.

The same context can therefore occur across multiple domains or URLs. Conversely, different contexts may refer to the same article URL. Context text/hash must not be used as the sole document identifier or as a substitute for URL-based source grouping.

### 3.3 Leakage implications

- For Wikipedia rows, raw URL grouping is a conservative initial grouping feature. Normalized URL grouping can be evaluated as a secondary sensitivity profile after alias/redirect review.
- For web rows, source-document leakage cannot be ruled out because document identifiers and URLs are absent.
- A random row-level split is not justified by the present evidence.
- No train/validation/test repartition is authorized by this assessment. The provider supplies only a `test` split; retain that designation as provider metadata rather than treating it as proof of independence.

## 4. Translation-reference suitability

The dataset supplies aligned English and Indic-language text segments. This supports controlled multilingual input construction and descriptive comparison of paired text. It does not, by itself, establish that each translation is:

- independently human-verified;
- a complete semantic-equivalence gold standard;
- free from translation, alignment, omission or duplication errors;
- an independent reference for the LENS detector or its semantic invariants.

The translated language columns must therefore be treated as provider-supplied parallel references, not automatically as independent ground truth for SF or H3.

For bounded RQ1 diagnostic work, a language pair may be selected under a predeclared protocol, and the researcher may assess a prespecified set of semantic invariants while blinded to detector outputs and condition results. Those sole-researcher assessments must be described as researcher reference assessments, not independent adjudication. Any later supervisor-led review remains a separate post-analysis stage and cannot retroactively convert the initial labels into independent ground truth.

## 5. Data-quality observations

The prior audit reported:

- zero exact duplicate full rows;
- 1,024 unique English segment strings;
- repeated context strings as described above;
- a repeated Tamil translation value at rows 302 and 325, where the English segments differ and the row-302 Tamil value appears inconsistent with the English segment at that row.

The Tamil anomaly is a data-quality flag requiring inspection against the source material and context. It must not be silently corrected, removed, or used as an adjudicated error label. Preserve original values and record any later exclusion or correction as a versioned, reason-coded decision.

The `num_words` field should be treated as provider metadata. A whitespace-token comparison is diagnostic only and must not be imposed as a validity rule without a provider-defined specification.

## 6. RQ1 eligibility matrix

| Intended use | Provisional status | Conditions / rationale |
|---|---|---|
| Acquisition and serialization reproducibility evidence | **Eligible** | Pinned revision and byte-identical decoded files documented; provider snapshot comparison unavailable for original acquisition |
| Descriptive corpus profiling | **Eligible** | Preserve provider split and source strata; report missing provenance explicitly |
| Controlled multilingual input examples | **Conditionally eligible** | Predeclare language pair, selection rules, source-group constraints and data-quality handling |
| Diagnostic semantic-invariant/reference assessment | **Conditionally eligible** | Sole-researcher reference assessments, frozen before unblinding; translations are not independent ground truth |
| Wikipedia source-grouped diagnostic analysis | **Conditionally eligible** | Use raw URL as initial grouping key; resolve alias/redirect questions or retain uncertainty; do not split rows across groups |
| Web-source document-level leakage-controlled evaluation | **Not established** | No source/document IDs or URLs in available web rows |
| Confirmatory H1 evaluation (B3 vs B1) | **Not eligible at present** | SAP executable freeze, eligible case definition, source-group handling, metric implementation verification, precision rationale and execution authorization remain incomplete |
| Confirmatory H3 detector validation | **Not eligible at present** | No eligible independent reference set established by this dataset profile |
| Claim of independent translation ground truth | **Not supported** | Translation provenance and independent validation are not established by the acquired fields |

## 7. Provisional recommendation

Treat IN22-Gen as a **candidate diagnostic corpus**, not as an admitted confirmatory benchmark.

A constrained RQ1 diagnostic protocol may use the dataset to examine whether the LENS implementation preserves predeclared semantic invariants across selected English–Indic examples. The protocol must:

1. identify the exact language pair(s), source stratum and inclusion/exclusion rules before analysis;
2. preserve the provider's original row IDs and raw values;
3. group Wikipedia rows by raw URL initially and keep uncertain aliases separate;
4. report web-source provenance limitations and avoid claims of document-level leakage control;
5. freeze researcher reference assessments before unblinding to detector outputs and condition results;
6. distinguish descriptive/diagnostic findings from H1 confirmatory inference;
7. preserve all exclusions, anomalies, amendments, scripts, manifests and report hashes.

No partition should be generated until the case unit, source-group policy and analysis purpose are frozen in a versioned protocol.

## 8. Outstanding work before any confirmatory use

1. Reconcile the exact eligible case unit and source-group policy with the approved proposal and SF metric specification.
2. Complete the executable SAP freeze: test family, alpha, randomization/bootstrap settings and seeds, missingness/UNKNOWN/NOT_APPLICABLE handling, exclusions, multiplicity, and sample-size/precision rationale.
3. Verify the SF implementation against the controlling metric specification with tests and a frozen version/hash.
4. Establish a prospective reference-assessment protocol, including sole-researcher blinding, pre-unblinding freeze, and limits on what the translation columns establish.
5. Resolve or explicitly retain uncertainty for Wikipedia aliases/redirects; document the 17 Wikivoyage records as outside the Wikipedia normalizer's scope.
6. Decide whether web-source rows are excluded from source-level leakage-sensitive evaluation or used only in analyses whose limitations are explicit.
7. Record separate authorization for confirmatory execution.

These are research-protocol and evidence requirements, not a blanket requirement for institutional review or multi-annotator adjudication before the sole-researcher diagnostic stage.

## 9. Admission decision

**Current status: `PENDING_RESEARCHER_REVIEW`.**

This document is a provisional eligibility assessment, not an approval to admit the dataset. It recommends bounded diagnostic use only after the diagnostic protocol is frozen. It does not authorize confirmatory H1/H3 testing, partition creation, or a change to the dataset manifest.

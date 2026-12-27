# IN22-Gen RQ1 diagnostic protocol v0.1

**Status:** Protocol v0.1 admitted for bounded RQ1 diagnostic assessment; not the confirmatory H1 protocol  
**Dataset:** `ai4bharat/IN22-Gen`  
**Pinned revision:** `e042ab3d3063110b1a85efa0a59bdbf8553bb928`  
**Provider split:** `test` (1,024 rows)  
**Methodology:** Design Science Research Methodology (DSRM)  
**Researcher role:** Sole researcher for the initial diagnostic stage  
**Dataset admission:** `ADMITTED_FOR_RQ1_DIAGNOSTIC_SOURCE_EVIDENCE_ONLY`

## 1. Purpose and scope

This protocol defines a bounded, descriptive RQ1 diagnostic exercise using selected English–Indic parallel segments from IN22-Gen. It is intended to examine the operational use of LENS semantic representations and invariant-level assessments, identify data and measurement issues, and improve the reproducibility of the RQ1 artifact.

This is not the confirmatory H1 experiment. It does not test the primary B3-versus-B1 contrast, estimate confirmatory treatment effects, establish H3 detector performance, or establish that provider translations are independent ground truth.

The work is situated within DSRM: the diagnostic exercise informs artifact demonstration and formative evaluation. It does not replace the approved DSRM methodology or convert software-contract evidence into empirical validation.

## 2. Controlling research decisions

The following decisions govern this protocol:

- Semantic Fidelity (SF) is the primary endpoint for the eventual H1 confirmatory analysis; H1's primary comparison is B3 versus B1.
- Semantic Loss (SL) is complementary/derived, not the primary endpoint.
- The current executable SAP is incomplete. Its missing inferential settings, precision rationale, missingness/exclusion rules and execution authorization are not supplied or inferred by this protocol.
- The RQ1 semantic representation and invariant registry are versioned contracts. The current contract describes entities, relations, attributes, constraints, events, temporal expressions, modality, polarity, quantities and units.
- Registry criticality is a governance/triage attribute. It is not a primary statistical weight.
- The prototype evaluator's treatment of UNKNOWN, NOT_APPLICABLE and INTRODUCED is an implementation convention; confirmatory treatment must follow the frozen SAP and metric specification.
- The semantic-invariant set operationalizes selected task-relevant structures. It is not a claim of complete semantic coverage or universal semantic equivalence.

## 3. Diagnostic unit and data identity

### 3.1 Source row

The source row is the immutable provider row identified by:

1. the pinned dataset revision;
2. provider split name (`test`);
3. original zero-based row index in the decoded split.

The row index is a locator within this exact pinned split, not a globally meaningful document or semantic-case identifier. Never renumber source rows after filtering.

### 3.2 Language-pair observation

A language-pair observation consists of the English segment and one selected Indic-language segment from the same provider row, with the original row index and all source metadata retained. It is a parallel-text observation, not an independently verified semantic-equivalence label.

The researcher selected four Indic language pairs for the initial diagnostic: English–Tamil (`tam_Taml`), English–Malayalam (`mal_Mlym`), English–Telugu (`tel_Telu`) and English–Kannada (`kan_Knda`). The decision and source-stratum scope are recorded in `docs/research/in22-gen-rq1-diagnostic-selection-decision-v0.1.md`. These four language-pair observations share the same source-row and source-group identities; they are not four independent source cases. Any subsequent change requires a versioned amendment made before reference assessment and before exposure to detector or condition results.

### 3.3 Source-group identity

Source grouping is a constraint on sampling and interpretation, not a substitute for source-case identity.

- For `wiki` rows, preserve the exact raw URL and use that raw URL as the initial conservative grouping key. Rows sharing the same raw URL must remain in the same diagnostic subset and must not be treated as independent source documents.
- Do not merge distinct raw URLs solely because lexical normalization makes them similar. The normalizer does not resolve redirects, page moves, aliases or canonical page identity.
- Keep the observed `Help:Maintainance_template_removal` and `Help:Maintenance_template_removal` URL pair distinct until canonical identity is independently verified and documented.
- The 17 `en.wikivoyage.org` records are outside the exact Wikipedia normalizer scope; they remain in the acquired corpus and are not classified as malformed or automatically excluded.
- For `web` rows, the acquired fields provide no URL or source/document identifier. Do not claim document-level grouping or leakage control for these rows. They may be used only in a separately labelled descriptive stratum if their use is explicitly recorded; they are not eligible for source-group leakage-sensitive sampling under this protocol.
- Context strings and context hashes are not source identifiers and must not be used as the sole grouping key.

No random row-level split or new train/validation/test partition is authorized.

## 4. Case selection and scope freeze

The selection decision record at `docs/research/in22-gen-rq1-diagnostic-selection-decision-v0.1.md` fixed the four target languages and Wikipedia source stratum before selection. The census selection was executed against the pinned local acquisition. The resulting inventory contains 512 source rows, 410 exact-raw-URL groups and 2,048 language-pair observations (512 per language pair), with zero rows excluded. Inventory SHA-256: `18c8cea7ad53a0fe8db25542c718403da5399c7a51490edbada3b6b4b9c992e5`. The inventory is metadata-only; it does not copy segment text or create partitions. Do not silently substitute a sample or alter the selected languages. The selection record contains:

- selected Indic language(s) and rationale;
- source stratum(s) (`wiki` only for source-group-aware diagnostics unless a separate descriptive web stratum is declared);
- intended number of source groups and observations;
- deterministic selection method and any seed;
- treatment of repeated raw-URL groups;
- treatment of missing, empty, malformed or anomalous text;
- exact script/version and input manifest hash.

The selection is a deterministic census, so no random seed is required. The selection script and versioned decision record define the selection algorithm; preserve their commit and input-manifest provenance with the inventory.

For the first source-group-aware diagnostic, use the Wikipedia stratum and retain all selected rows from each selected raw-URL group. Do not sample individual rows from a repeated group in a way that separates members of that group. Any web-source descriptive analysis must be reported separately and must not be combined with the source-group-aware subset.

## 5. Inclusion, exclusion and data-quality handling

### 5.1 Candidate inclusion

A candidate observation must:

- originate from the pinned revision and provider `test` split;
- contain non-empty English text and non-empty text for a language selected in the frozen selection record;
- retain its original row index and source metadata;
- satisfy the source-stratum and grouping rules in Section 3;
- be selected by the frozen selection procedure.

### 5.2 Exclusion and non-evaluable states

Do not silently delete or repair records. Any excluded or non-evaluable observation must remain traceable by original row index and have a reason code and explanatory note.

Distinguish at least:

- `EXCLUDED_PREDECLARED`: a frozen inclusion rule is not met;
- `NON_EVALUABLE_SOURCE`: source text or necessary context is unavailable for the intended assessment;
- `ASSESSMENT_UNKNOWN`: the researcher cannot determine the relevant semantic property from available evidence;
- `NOT_APPLICABLE`: the invariant does not apply to the source case under its declared applicability rule;
- `DATA_QUALITY_FLAG`: an anomaly is retained and disclosed, not automatically excluded.

These protocol labels are audit categories. For metric reporting under Metric Specification v0.2, `NOT_APPLICABLE` is represented as an internal diagnostic substate but included in the metric-level `UNKNOWN` count; neither state enters the PASS/FAIL denominator.

### 5.3 Known anomaly and metadata limitations

The previously reported repeated Tamil value at provider rows 302 and 325, where the English segments differ, must be retained unchanged and flagged if it enters the selected language-pair scope. Inspect source evidence where available; do not infer which translation is correct, silently repair either value, or treat the anomaly itself as a detector-positive label.

Treat `num_words` as provider metadata. Whitespace-token counts may be reported as a diagnostic check only; they are not an inclusion criterion without a provider-defined rule.

## 6. Sole-researcher reference assessment

The principal researcher performs the initial reference assessment. These are **sole-researcher source-assessed reference labels**, not independent annotations, independent adjudication or independent ground truth.

Before assessment:

1. freeze the selected source-row inventory and its digest;
2. freeze the selected language pair(s), invariant registry version and assessment instructions;
3. define the source evidence that may be consulted (the paired text and available dataset context/source metadata; any external source inspection must be logged with URL, access date and evidence reference);
4. define the allowed outcome states and reason codes;
5. establish a blinded assessment workspace that does not expose detector predictions, LENS condition outputs, SF/SL scores or treatment labels.

For each case and each applicable registered invariant, record:

- source row ID and source-group key;
- invariant ID and registry version;
- applicability decision and rationale;
- source evidence supporting the assessment;
- assessed semantic content or relation in concise, evidence-linked form;
- assessment state and reason for UNKNOWN/non-evaluable decisions;
- assessor identity as the principal researcher;
- assessment timestamp and record version.

Freeze and hash the complete reference-assessment ledger before unblinding to detector predictions or condition-level outputs. Preserve the original frozen ledger. Any later correction must be a versioned amendment with a reason, timestamp and prior-record reference; never overwrite the frozen assessment.

A second assessment by the same researcher, if later undertaken, is intra-rater repeatability evidence and must be labelled as such. It is not independent annotation.

The later supervisor-led review described in the approved research plan is a separate post-analysis stage. It is not a prerequisite for this initial diagnostic work and does not retroactively convert the initial labels into independent ground truth.

## 7. Invariant scope

Use only invariant definitions that exist in the frozen, versioned registry. Do not create ad hoc invariant IDs during assessment. If the registry does not represent a relevant phenomenon, record it as an uncovered observation and propose a versioned registry change separately.

The current semantic contract identifies the following representation areas as relevant candidates, subject to actual registry entries and applicability:

- entities and aliases;
- typed relations;
- attributes and typed values;
- constraints and operators;
- events and participants;
- temporal expressions, intervals and relations;
- modality and scope;
- polarity and scope;
- quantities, units, dimensions and comparators.

The research contract also identifies reconciliation phenomena such as omission, substitution, polarity reversal, relation change, temporal shift, unit conversion/error, modality change and contradiction. These are descriptive issue categories, not an instruction to create unregistered invariants or to assume that every category is present in every case.

## 8. Permitted diagnostic outputs

Subject to implementation and evidence integrity, the diagnostic report may include:

- selected language(s), source stratum, source-group and observation counts;
- inclusion, exclusion, non-evaluable and data-quality-flag counts with reasons;
- coverage of registered invariant categories;
- applicability and determinacy counts, including UNKNOWN and NOT_APPLICABLE states;
- invariant-level descriptive observations and evidence-linked examples;
- observed extraction/reconciliation failure modes;
- descriptive software execution failures and provenance completeness;
- descriptive SF/SL values only if the exact metric specification and implementation version are identified, implementation tests have been verified, and all unresolved status/denominator limitations are disclosed.

If the metric implementation is not verified against the controlling metric specification, do not publish aggregate SF/SL values as validated measurements. Report invariant-level observations and implementation limitations instead.

No p-values, confidence intervals, confirmatory effect estimates, H1 accept/reject decision, H3 sensitivity/specificity/precision/recall claims, or generalisation claims are permitted under this diagnostic protocol. Descriptive diagnostic observations must not be presented as confirmatory evidence.

## 9. Evidence and reproducibility package

Preserve, with version identifiers and SHA-256 digests where applicable:

- pinned dataset revision and acquisition manifests;
- original provider data unchanged;
- selection decision record and selected-row inventory;
- source-group mapping and grouping diagnostics;
- invariant registry and semantic schema versions;
- assessment instructions and frozen sole-researcher ledger;
- scripts, configuration, dependency/runtime details and command logs;
- raw outputs, derived outputs and report;
- exclusion, anomaly and amendment logs.

Do not commit gated/licensed dataset payloads, access tokens or credentials. Repository artifacts should contain only permitted metadata, scripts, schemas, hashes and appropriately licensed evidence.

## 10. Stop rules

Pause the affected analysis and record the reason if:

- the pinned dataset revision or source-row identity cannot be verified;
- the selection record is incomplete or changed after assessment begins;
- source-group rules cannot be applied as specified;
- a required invariant is absent from or ambiguous in the frozen registry;
- detector or condition outputs become visible before the reference ledger is frozen;
- raw data are altered or provenance is lost;
- the metric implementation's status/denominator behaviour is inconsistent with the controlling specification;
- a result would require treating provider translations as independent ground truth.

A stop rule does not authorize silent data repair or retrospective protocol changes. Resolve through a versioned amendment before resuming the affected activity.

## 11. Gates before confirmatory use

IN22-Gen cannot be promoted to a confirmatory H1 benchmark on the basis of this diagnostic protocol. Before any confirmatory H1 execution, separately complete and record:

1. final dataset admission and eligible-case definition;
2. source-group policy, including treatment of web rows and unresolved Wikipedia canonical identities;
3. exact approved proposal and metric-specification versions/hashes;
4. tested SF implementation and verified UNKNOWN, NOT_APPLICABLE, INTRODUCED, missingness and denominator handling;
5. executable SAP settings: test family, alpha, randomization/bootstrap procedures and seeds, multiplicity, exclusions and missingness;
6. sample-size/precision rationale;
7. matched B1/B3 case inventory and condition manifests;
8. explicit confirmatory execution authorization.

H3 additionally requires a separately justified eligible reference basis, including its authority, independence, population and validation procedure. IN22-Gen parallel translations and sole-researcher source-assessed labels do not, by themselves, satisfy that requirement.

## 12. Current decision

**Protocol status:** v0.1; admitted for bounded RQ1 diagnostic assessment under the recorded dataset admission decision.  
**Dataset admission:** `ADMITTED_FOR_RQ1_DIAGNOSTIC_SOURCE_EVIDENCE_ONLY`.  
**Selection status:** Executed census; 512 selected source rows, 410 raw-URL groups, 2,048 language-pair observations, zero exclusions. Inventory SHA-256: `18c8cea7ad53a0fe8db25542c718403da5399c7a51490edbada3b6b4b9c992e5`.  
**Confirmatory authorization:** Granted separately; confirmatory execution remains gated by the executable SAP and pre-execution controls.

This protocol permits the bounded RQ1 diagnostic assessment within the admitted scope. It does not create a confirmatory benchmark partition or authorize confirmatory H1/H3 testing. The separately granted confirmatory execution authorization remains subject to completion of the executable SAP and all pre-execution gates.

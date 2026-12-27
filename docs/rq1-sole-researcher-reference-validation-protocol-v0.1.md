# RQ1 sole-researcher reference validation — procedure and controls

**Status:** Proposed procedural protocol, not approved for empirical use.  
**Researcher:** Principal researcher is the sole assessor and reference-label decision-maker.  
**Scope:** H3 reference-label process, with reusable case-level source assessments for RQ1.

## 1. Meaning and limits of procedural blinding

The principal researcher conducts the initial assessment alone. This provides procedural separation from detector predictions, model/condition outcomes, metric outputs and hypothesis results; it does not itself establish independent ground truth for H3. Reports must call these outputs sole-researcher reference assessments and disclose the limitations of a single assessor. H3's independent-ground-truth requirement remains separate and must be satisfied through a ground-truth basis whose authority, independence and eligible population are defined in the approved protocol and frozen SAP. The proposal does not prescribe exactly two annotators or a third adjudicator.

## 2. Pre-assessment freeze

Before any case is assessed, freeze and hash:
- source-case and source-group inventory;
- positive semantic-loss boundary-case rules for H3;
- invariant registry and version;
- annotation codebook, comparators and applicability rules;
- allowed contextual source authorities;
- exclusions, UNKNOWN rules and correction policy;
- planned blind-assessment order and label-ledger schema;
- H3 eligible label population/strata under the SAP.

No label or decision rule may be retrospectively adjusted after detector outputs are revealed without a versioned protocol amendment and explicit deviation record.

## 3. Blinding and separation

1. Assign opaque case IDs unrelated to model, condition, prompt or outcome.
2. Prepare a reference-assessment view containing source record, transformed record and only protocol-permitted context.
3. Remove or mask detector predictions, automated labels, B1/B3 condition identity, model identifier, run status, metric values, failure/success summaries and hypothesis results wherever feasible.
4. Record any residual cue that may reveal condition or expected result.
5. Keep the label ledger in a separate file/store from detector inputs and outputs. The detector must not read the reference labels.
6. Assess and freeze the reference ledger before unblinding detector predictions.
7. Record unblinding timestamp, commit, join script/version, input digests, joined-data digest and any deviations.

## 4. Case-level assessment record

Each case/invariant record must include:
- case ID, source-group ID and invariant ID;
- source provider/authority, source record ID and immutable digest;
- transformed-record digest and transformation metadata;
- invariant definition, comparator and applicability rule versions;
- exactly one label: PASS, FAIL, UNKNOWN, NOT_APPLICABLE or INTRODUCED;
- source/target field paths or evidence spans supporting the decision;
- concise rationale and uncertainty/source-authority limitations;
- sole-assessor identifier and timestamp;
- codebook, inventory and registry digests;
- correction lineage, if applicable.

Use UNKNOWN whenever the permitted evidence does not support a defensible determination. Do not force a label to increase the positive-case count or improve apparent detector performance.

## 5. Label-source strata

### 5.1 Source-derived cases

Use the label-source identifier `SOLE_RESEARCHER_SOURCE_ASSESSED_REFERENCE_LABELS`. These labels represent the researcher's assessment of fidelity to the named source record and permitted context; they do not assert that the provider record is true in the wider world.

### 5.2 Controlled synthetic cases

Known transformation generators may supply `SYNTHETIC_ORACLE_LABELS` when their operator and expected semantic effect are deterministically specified. Preserve generator version, seed, operator, source/target digests, invariant definition and oracle manifest. Keep the oracle manifest unavailable to detector code until predictions are committed. Claims are limited to encoded operators and invariant behaviours.

### 5.3 Analysis separation and H3 eligibility

Do not pool source-derived sole-researcher labels with synthetic oracle labels as if they have identical authority. Source-derived sole-researcher labels are not, by themselves, independent ground truth and cannot alone satisfy H3. A deterministic synthetic oracle may serve as an independent reference only for the controlled cases and operators it defines, provided the oracle is generated independently of detector outputs, kept separate from detector inputs, frozen before unblinding and admitted by the SAP. It does not establish ground truth for real-world/source-derived cases. The frozen SAP must specify which independently grounded strata contribute to H3, why they are eligible, and how each stratum will be reported. If a stratum lacks an eligible independent reference basis, it must not be used for confirmatory H3. No confirmatory stratum or endpoint is selected by this document.

## 6. Repeatability and bias controls

Predeclare a repeat-assessment subset and washout interval. On repeat assessment, the researcher must not consult initial labels, rationales or detector outputs. Report exact agreement, transition table, unresolved/missing outcomes and deviations. This is intra-rater repeatability only; it is not independent validation.

The protocol cannot remove the researcher's prior knowledge or interpretive bias. Disclose domain familiarity and prior exposure; retain direct evidence, frozen decision rules, opaque IDs, conservative UNKNOWN handling, append-only corrections and prespecified sensitivity analysis. Do not claim inter-rater reliability.

## 7. Release and verification

Before joining detector output:
- validate all records against the frozen schema;
- verify source and target digests;
- check unique case/invariant IDs and inventory completeness;
- ensure no detector-derived fields have entered the ledger;
- freeze/hash the ledger and record the exact Git commit;
- record all UNKNOWN, NOT_APPLICABLE, INTRODUCED and missing cases.

After unblinding:
- join via stable case/invariant IDs only;
- preserve the pre-unblinding ledger unchanged;
- calculate H3 metrics from the SAP-defined eligible population;
- preserve raw predictions, join output, analysis code and denominators;
- report single-researcher limitations and all deviations.

## 8. Governance boundaries

This document does not authorize dataset acquisition, empirical annotation, pilot or confirmatory execution. Before H3 execution, reconcile the exact approved SAP and applicable institutional determination with this procedure. If the controlling authority requires independent external review, a sole-researcher-only process cannot waive that requirement; obtain a formal approved amendment or perform the required review.

## 9. Acceptance checklist

- [ ] Codebook, invariant registry and source-case inventory frozen and hashed.
- [ ] Positive boundary-case inclusion rules frozen before assessment.
- [ ] Blind reference view tested against leakage of detector/condition results.
- [ ] Append-only label ledger and evidence schema validated.
- [ ] Synthetic oracle manifest segregated from detector input.
- [ ] Source-derived and synthetic strata identified separately, with the H3 independent-ground-truth basis and eligibility explicitly documented.
- [ ] Repeat-assessment subset and washout interval specified.
- [ ] SAP states H3 eligible strata, metric, threshold, uncertainty and missingness.
- [ ] Applicable institutional determination and execution authorization recorded.

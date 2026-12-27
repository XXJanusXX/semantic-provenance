# Semantic Preservation Annotation Codebook v0.1 — PROVISIONAL

**Status:** Provisional instrument for sole-researcher review. It is not approved for empirical annotation. The principal researcher is the sole assessor and owns the reference-label decision. Assessment must be procedurally independent of detector predictions, model/condition outputs and hypothesis results through prespecified blinding and evidence controls. This is within-researcher procedural independence, not inter-rater independence or independent external replication. Freeze and version the final codebook, invariant registry, decision rules and case inventory before annotation begins.

## 1. Annotation unit

One annotation is one tuple:

`(case_id, invariant_id, source representation, transformed representation)`

Annotators assess whether the target representation preserves the task-relevant invariant defined in the invariant registry and case instructions. They must assess the invariant, not the fluency or plausibility of the generated text.

## 2. Label definitions

| Label | Operational definition | Minimum evidence |
|---|---|---|
| `PASS` | The target preserves the invariant under the registry's declared comparison rule and applicability context. | Source and target values, invariant ID and comparison rule. |
| `FAIL` | The target violates, omits or materially changes an applicable invariant. | Identifiable source requirement and target-side counterevidence or absence. |
| `UNKNOWN` | Available evidence is insufficient, ambiguous, internally inconsistent or outside the codebook's decision rules. | Description of the ambiguity or missing evidence. |
| `NOT_APPLICABLE` | The invariant does not apply to this case under the approved applicability rule. | Applicability rule and relevant case context. |
| `INTRODUCED` | The target asserts or adds task-relevant semantic information that is not supported by the source or approved context. | Target claim and evidence that it is unsupported by the source/context. |

### Distinguishing FAIL and INTRODUCED
Use `FAIL` when source information is lost, reversed, substituted or otherwise corrupted. Use `INTRODUCED` when unsupported information is added. If both occur, the annotation unit must be split into separate invariant assessments where the registry permits; otherwise mark the primary outcome and document the secondary observation in the rationale. Do not silently collapse the two categories.

### Distinguishing UNKNOWN and NOT_APPLICABLE
Use `UNKNOWN` when a decision is required but cannot be made from available evidence. Use `NOT_APPLICABLE` only when the approved applicability rule establishes that the invariant is outside the case's scope.

## 3. Sole-researcher independent validation procedure

The principal researcher performs the reference assessment independently of the detector being evaluated and independently of model/condition outcomes. "Independent" means independent in procedure, evidence access, decision sequence and outcome-blinding; it does not mean a second human annotator, inter-rater adjudication or independent external replication.

### 3.1 Separation and blinding

1. Freeze and hash the source-case inventory, invariant registry, codebook, applicability rules, decision rules and positive-boundary-case definitions before assessing cases.
2. Assign opaque case IDs. The researcher may inspect source records, permitted authoritative context and transformed records, but must not see detector predictions, automated labels, condition identity, B1/B3 comparison results, metric outputs or hypothesis results during reference assessment.
3. Where feasible, mask model names, condition labels, run IDs and other cues that reveal the experimental condition. Document any residual cues that cannot be masked.
4. Store reference decisions in a separate, access-controlled label ledger. The detector consumes cases and invariant specifications, not the label ledger.
5. Freeze and hash the completed label ledger before unblinding detector predictions or joining reference labels to detector outputs.
6. Preserve the unblinding event, join script/version, joined-dataset digest and any deviations.

## 4. Multi-reviewer workflow — not part of this study's current design

This study uses the principal researcher as the sole assessor. A second-annotator/inter-rater/third-adjudicator workflow is not a research requirement or a source of confirmatory labels in this design. Existing software capabilities for multiple annotators may remain as optional technical features, but must not be represented as a requirement or used to create a separate confirmatory label set unless a formally approved protocol amendment changes the design.

## 5. Reference-label authority

### 5.1 Controlled synthetic cases

1. Read the case instructions and the referenced invariant definition.
2. Inspect the source and transformed representations, including permitted context.
3. Apply the invariant's declared comparison rule; do not introduce an unregistered tolerance or interpretation.
4. Select exactly one label.
5. Record a concise rationale and evidence reference. Record source/target values where the annotation interface permits.
6. If uncertain, use `UNKNOWN`; do not guess.
7. Complete the assessment before any detector predictions, condition outcomes or hypothesis results are unblinded.

## 5.2 Source-derived and real-world cases

- Two distinct annotators label the same frozen case/invariant inventory independently.
- Annotators must not coordinate labels or inspect each other's work before submission.
- A third adjudicator resolves disagreements after both submissions are locked.
- The adjudicator records the selected label and a reasoned decision; no automatic majority rule is applied.
- Preserve both original votes, adjudicated label, annotator IDs, adjudicator ID, codebook version and case-inventory digest.

## 5.3 Optional external review

Calculate unweighted Cohen's kappa for the two independent annotators on the same non-empty item inventory. Report the number of items, observed agreement, expected agreement and kappa. If kappa is undefined because expected agreement equals one, report it as undefined rather than substituting a value.

The final protocol must additionally decide whether category-specific agreement, prevalence-sensitive statistics, confidence intervals or stratified analyses are required. No acceptability threshold is set in this provisional codebook.

## 6. Intra-rater consistency, exclusions and deviations

Do not delete difficult cases after seeing labels. Record any case that cannot be annotated, any protocol deviation, and the reason. Apply only predeclared exclusion rules. Preserve an immutable record of the original inventory and all adjudication changes.

## 7. Approval checklist

Before use, approve:
- invariant definitions and applicability rules;
- label definitions and edge-case examples;
- annotation unit and context available to annotators;
- sole-assessor role, domain familiarity and conflict/positionality statement;
- blinding and outcome-separation procedure;
- source-authority and UNKNOWN handling rules;
- append-only label-ledger and correction history;
- intra-rater repeatability subset/washout plan and reporting requirements;
- data protection, licensing and access arrangements.

**No empirical annotation or validation run is authorized by this document.** It remains provisional until reviewed, versioned and approved under the applicable research governance process. Any H3 use must follow the frozen SAP and predeclared label-population eligibility, blinding, and analysis procedures.

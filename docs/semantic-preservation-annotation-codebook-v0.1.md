# Semantic Preservation Annotation Codebook v0.1 — PROVISIONAL

**Status:** Provisional instrument for sole-researcher review. It is not approved for empirical annotation. The principal researcher is the sole assessor and owns the reference-label decision. Assessment must be procedurally independent of detector predictions, model/condition outputs and hypothesis results through prespecified blinding and evidence controls. This is within-researcher procedural independence, not inter-rater independence or independent external replication. Freeze and version the final codebook, invariant registry, decision rules and case inventory before annotation begins.

## 1. Annotation unit

One annotation is one tuple:

`(case_id, invariant_id, source representation, transformed representation)`

The principal researcher assesses whether the target representation preserves the task-relevant invariant defined in the invariant registry and case instructions. Assess the invariant, not the fluency or plausibility of generated text.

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

The principal researcher applies the frozen codebook to the named source and transformed evidence. The decision record identifies the source authority and its limits, cites the relevant evidence, states the rationale and records uncertainty. Use UNKNOWN when the permitted evidence cannot support a determinate decision. The resulting label is a researcher-assigned, source-supported reference label, not an independently adjudicated or inter-rater label.

## 5.3 Optional external audit

An optional external audit may inspect the frozen ledger and reproduce selected decisions as a robustness exercise. It does not replace the sole researcher's original assessment and is not required unless the controlling institutional determination or a formally approved protocol requires it. Do not calculate or report inter-rater agreement statistics in a single-assessor design. Intra-rater repeatability is reported separately in Section 6.

## 6. Intra-rater consistency, exclusions and deviations

Do not delete difficult cases after seeing labels. Record any case that cannot be annotated, any protocol deviation, and the reason. Apply only predeclared exclusion rules. Preserve an immutable record of the original inventory and all reference-label corrections.

## 7. Approval checklist

Before use, approve:
- invariant definitions and applicability rules;
- label definitions and edge-case examples;
- annotation unit and context available to the sole researcher;
- sole-assessor role, domain familiarity and conflict/positionality statement;
- blinding and outcome-separation procedure;
- source-authority and UNKNOWN handling rules;
- append-only label-ledger and correction history;
- intra-rater repeatability subset/washout plan and reporting requirements;
- data protection, licensing and access arrangements.

**No empirical annotation or validation run is authorized by this document.** It remains provisional until reviewed, versioned and approved under the applicable research governance process. Any H3 use must follow the frozen SAP and predeclared label-population eligibility, blinding, and analysis procedures.

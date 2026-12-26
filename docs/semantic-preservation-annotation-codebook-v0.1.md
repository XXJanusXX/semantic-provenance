# Semantic Preservation Annotation Codebook v0.1 — PROVISIONAL

**Status:** Provisional instrument for expert review. It is not approved for empirical annotation. The final codebook must be versioned and frozen before annotators receive benchmark cases.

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

## 3. Annotation procedure

1. Read the case instructions and the referenced invariant definition.
2. Inspect the source and transformed representations, including permitted context.
3. Apply the invariant's declared comparison rule; do not introduce an unregistered tolerance or interpretation.
4. Select exactly one label.
5. Record a concise rationale and evidence reference. Record source/target values where the annotation interface permits.
6. If uncertain, use `UNKNOWN`; do not guess.
7. Submit independently without seeing the other annotator's labels.

## 4. Independence and adjudication

- Two distinct annotators label the same frozen case/invariant inventory independently.
- Annotators must not coordinate labels or inspect each other's work before submission.
- A third adjudicator resolves disagreements after both submissions are locked.
- The adjudicator records the selected label and a reasoned decision; no automatic majority rule is applied.
- Preserve both original votes, adjudicated label, annotator IDs, adjudicator ID, codebook version and case-inventory digest.

## 5. Agreement and reporting

Calculate unweighted Cohen's kappa for the two independent annotators on the same non-empty item inventory. Report the number of items, observed agreement, expected agreement and kappa. If kappa is undefined because expected agreement equals one, report it as undefined rather than substituting a value.

The final protocol must additionally decide whether category-specific agreement, prevalence-sensitive statistics, confidence intervals or stratified analyses are required. No acceptability threshold is set in this provisional codebook.

## 6. Exclusions and deviations

Do not delete difficult cases after seeing labels. Record any case that cannot be annotated, any protocol deviation, and the reason. Apply only predeclared exclusion rules. Preserve an immutable record of the original inventory and all adjudication changes.

## 7. Approval checklist

Before use, approve:
- invariant definitions and applicability rules;
- label definitions and edge-case examples;
- annotation unit and context available to annotators;
- annotator qualification and conflict-of-interest rules;
- blinding and independence procedures;
- adjudication and disagreement handling;
- agreement statistics and reporting requirements;
- data protection, licensing and access arrangements.

**No empirical annotation is authorized by this document.** It remains a draft until reviewed, versioned and approved under the applicable research governance process.

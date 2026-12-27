# Semantic Preservation Annotation Codebook v0.1 — PROVISIONAL

**Status:** Provisional instrument for investigator review. It is not approved for empirical annotation. Freeze and version the final codebook, invariant registry, decision rules and case inventory before annotation begins.

## 1. Annotation unit

One annotation is one tuple:

`(case_id, invariant_id, source representation, transformed representation)`

The designated researcher assesses whether the transformed representation preserves the task-relevant invariant defined in the invariant registry and case instructions. Assess the invariant, not the fluency or plausibility of generated text.

## 2. Label definitions

| Label | Operational definition | Minimum evidence |
|---|---|---|
| `PASS` | The target preserves the invariant under the registry's declared comparison rule and applicability context. | Source and target values, invariant ID and comparison rule. |
| `FAIL` | The target violates, omits or materially changes an applicable invariant. | Identifiable source requirement and target-side counterevidence or absence. |
| `UNKNOWN` | Available evidence is insufficient, ambiguous, internally inconsistent or outside the codebook's decision rules. | Description of the ambiguity or missing evidence. |
| `NOT_APPLICABLE` | The invariant does not apply to this case under the approved applicability rule. | Applicability rule and relevant case context. |
| `INTRODUCED` | The target asserts or adds task-relevant semantic information that is not supported by the source or approved context. | Target claim and evidence that it is unsupported by the source/context. |

### Distinguishing FAIL and INTRODUCED

Use `FAIL` when source information is lost, reversed, substituted or otherwise corrupted. Use `INTRODUCED` when unsupported information is added. If both occur, split the annotation into separate invariant assessments where the registry permits; otherwise record the primary outcome and document the secondary observation. Do not silently collapse the two categories.

### Distinguishing UNKNOWN and NOT_APPLICABLE

Use `UNKNOWN` when a decision is required but cannot be made from available evidence. Use `NOT_APPLICABLE` only when the approved applicability rule establishes that the invariant is outside the case's scope.

## 3. Researcher-led annotation procedure

1. Confirm that the codebook, invariant registry, decision rules and case inventory are frozen and versioned.
2. Read the case instructions and referenced invariant definition.
3. Inspect the source and transformed representations, including only permitted context.
4. Apply the invariant's declared comparison rule; do not introduce an unregistered tolerance or interpretation.
5. Assign exactly one label and record a concise rationale, evidence reference/span, applicability decision and any uncertainty.
6. Keep detector outputs, automated predictions and condition-level results concealed until the reference-label inventory is frozen.
7. If uncertain, use `UNKNOWN`; do not guess or force a decision.
8. Preserve timestamps, codebook version, inventory digest and an append-only record of any later correction.

## 4. Reference-label authority

### 4.1 Controlled synthetic cases

Where a case is created by a known transformation operator with a specified source record and expected semantic effect, derive the expected label deterministically from the generator/operator specification. Preserve the generator version, seed, operator identifier, source and target digests, invariant definition and expected outcome. The oracle labels must be kept separate from detector inputs and outputs until predictions are committed.

Synthetic oracle labels are authoritative only for the controlled transformation and invariant behavior encoded by that generator. They do not establish performance on all natural-language or real-world cases.

### 4.2 Source-derived and real-world cases

The principal researcher applies the frozen codebook to source and transformed evidence and records the evidence path, rationale, contextual basis and uncertainty. These labels must be described as **researcher-assigned, source-supported reference labels**. They must not be called independently adjudicated ground truth or independent human ground truth.

Provider source records are not automatically truth about the underlying world. The source authority and the narrower claim being evaluated must be stated for each benchmark layer.

### 4.3 Optional external review

A second annotator, third-party adjudicator or independent expert may be used as an optional robustness check where justified and feasible. None is a mandatory prerequisite under this provisional single-researcher design unless the approved proposal, institutional determination or a subsequently approved protocol expressly requires it. If optional review is used, preserve the original researcher label and the reviewer's separate assessment; do not overwrite either silently.

## 5. Intra-rater consistency and reporting

Predefine a subset of the frozen inventory for repeat assessment after a documented washout interval. The researcher must not consult the original labels, detector outputs or prior rationales during repeat assessment. Report:
- subset selection rule, size and washout interval;
- exact label agreement;
- a label-transition/confusion table;
- missing, changed and unresolved assessments;
- any rationale for excluding a repeat item.

This is a repeatability check, not independent validation. Cohen's kappa and other agreement statistics are not mandatory. Include them only if the design supports the statistic and the frozen SAP justifies its use. Do not claim inter-rater reliability when there is only one annotator.

## 6. Exclusions, uncertainty and deviations

Do not delete difficult cases after seeing outcomes. Record any case that cannot be assessed, every protocol deviation and its reason. Apply only predeclared exclusion rules. Retain `UNKNOWN` where evidence does not support a determinate label. Preserve the original inventory and all label revisions in an auditable history.

## 7. Approval checklist

Before use, approve:
- invariant definitions, applicability rules and edge-case examples;
- label definitions and annotation unit;
- source/context available to the researcher;
- synthetic oracle derivation and separation from detector outputs;
- researcher annotation, blinding and record-preservation procedure;
- repeat-assessment subset and washout procedure;
- optional external review, if selected, and how it will be reported;
- data protection, licensing and access arrangements.

**No empirical annotation is authorized by this document.** It remains provisional until reviewed, versioned and approved under the applicable research governance process.

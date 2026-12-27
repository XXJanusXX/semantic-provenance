# RQ1 WP5 — independent validation readiness contracts

**Status:** research-readiness software and protocol scaffolding v0.1.0. This increment does not create ground truth or authorize human annotation, data processing, pilot work or confirmatory execution.

## 1. Annotation codebook

Each annotation is made at the `(case_id, invariant_id)` level and uses one controlled label:

| Label | Operational interpretation |
|---|---|
| PRESERVED | The task-relevant invariant is retained under the approved comparator and tolerance. |
| OMISSION | A source-supported invariant is absent from the transformed representation. |
| SUBSTITUTION | A source element is replaced by a materially different element. |
| POLARITY_REVERSAL | Affirmation/negation or polarity changes. |
| RELATION_CHANGE | A semantic relation or its argument structure changes. |
| TEMPORAL_SHIFT | Time, ordering, interval or temporal relation changes materially. |
| MODALITY_CHANGE | Possibility, necessity, permission, prohibition, intention or assertion changes. |
| QUANTITY_UNIT_ERROR | Quantity, comparator, unit or dimension is lost or changed incorrectly. |
| CONTRADICTION | The transformed content conflicts with source-supported content. |
| INTRODUCED | The target contains a task-relevant assertion without a corresponding source basis. |
| INDETERMINATE | Available evidence does not support a defensible determination. |
| NOT_APPLICABLE | The invariant is not applicable under the approved contextual rule. |

Annotators must record a rationale and evidence references. The codebook is a draft operational vocabulary; category precedence, edge cases, unit-conversion rules, severity and adjudication procedures require independent subject-matter review and protocol approval before use.

## 2. Independent annotation controls

- Use pseudonymous annotator identifiers; retain identity mapping separately under appropriate access control.
- At least two independent annotations are represented per `(case_id, invariant_id)` by the readiness validator.
- Annotators should be blinded to model/adapter output and treatment condition where practicable; this validator cannot establish blinding.
- Adjudication must be a separately recorded decision with rationale and evidence references.
- Candidate extraction, detector output and confidence scores must not be used as ground truth.
- Inter-annotator agreement, adjudication rules and treatment of unresolved disagreements must be specified in the approved protocol/SAP.

The code checks duplicate submissions and annotator counts only. It cannot prove independence, competence, blinding or unbiased adjudication.

## 3. Partition and leakage controls

The partition manifest records development, validation and held-out case IDs together with source-group IDs. Both case IDs and source groups must be disjoint across partitions. Grouping by source is intended to prevent near-duplicate or related source material from crossing partitions.

The validator checks structural disjointness. It does not establish that the source-group taxonomy is complete, that all duplicates have been found, or that held-out material has remained unseen. A prospective holdout requires a documented freeze, access controls, a contamination audit and an authorized release procedure.

## 4. RQ1 hypothesis alignment

- H1: B3 versus B1 semantic-fidelity comparison using the endpoint and estimand approved in the controlling SAP.
- H2: B3 versus B1 reconciliation-failure comparison.
- H3: invariant detector evaluation against independent adjudicated ground truth on prespecified positive semantic-loss boundary cases.

The present contracts do not define sample size, statistical test, endpoint denominator, threshold, acceptance criterion or hypothesis decision. They must not be inferred from these code defaults.

## 5. DSRM and governance dependencies

Before any human annotation or empirical evaluation, reconcile the controlling proposal and SAP; resolve the SF/SL primary-endpoint conflict; obtain applicable institutional, ethics, privacy, licensing and data-access clearances; approve the annotation protocol; define independent adjudication; freeze eligibility and partition rules; and record explicit authorization at the applicable DSRM gates.

No pilot or confirmatory execution is authorized by this increment. Synthetic tests are software-contract checks, not evidence for H1–H4.

# H3 Ground-Truth and SAP Reconciliation v0.1 — DRAFT

**Status:** Reconciliation record for proposal/SAP alignment. Not a frozen SAP amendment and not authorization to acquire data, annotate cases, run a pilot or execute confirmatory experiments.

## 1. Controlling proposal requirement

The reviewed DBA proposal defines H3 as a secondary hypothesis: the semantic-invariant mechanism achieves a prespecified level of detection performance on positive semantic-loss boundary cases. Appendix E specifies the confirmatory comparison as detector versus independent ground truth on prespecified positive semantic-loss cases.

The proposal does not prescribe:
- exactly two human annotators;
- a third adjudicator;
- an external human reviewer as a universal H3 prerequisite; or
- inter-rater agreement statistics as a mandatory H3 method.

Accordingly, the principal researcher may establish the independent reference ground truth as the sole assessor, provided independence from detector outputs and outcome leakage is operationally enforced and the reference decisions are grounded in frozen evidence and prespecified rules.

## 2. Operational meaning of independent ground truth

For this study, independence is procedural and evidentiary, not a requirement for a second person. The sole researcher establishes reference decisions without access to detector predictions, condition identity, model outputs, metric values or hypothesis results. The case inventory, invariant registry, codebook, positive-case rules and source/oracle authority are frozen before assessment. The separate reference ledger is frozen and hashed before detector outputs are unblinded or joined.

This design does not claim inter-rater reliability, independent-person replication or freedom from single-assessor bias. Intra-rater repeat assessment is a repeatability safeguard only.

## 3. Eligible reference strata

### 3.1 Source-derived cases

The principal researcher may establish source-derived reference labels against a named source record and permitted authoritative context. These labels support the bounded construct of fidelity to that source/context; they do not assert that provider metadata is universally true or complete.

A source-derived case is eligible for confirmatory H3 only when:
- the source authority is identified and suitable for the specific invariant;
- the evidence needed to decide the invariant is available and preserved;
- the codebook and decision rules are frozen before assessment;
- the sole researcher is blinded to detector and condition outcomes; and
- the SAP explicitly admits the case stratum and defines its analysis.

### 3.2 Controlled synthetic cases

A deterministic oracle may establish expected outcomes for controlled cases whose transformation operators and semantic effects are explicitly defined. Preserve generator/operator version, seed, source/target digests, invariant definitions and oracle manifest. Freeze the oracle independently of detector outputs and keep it unavailable to detector execution until predictions are committed.

Synthetic oracle claims are bounded to the encoded operators and cases. They do not establish ground truth for real-world cases.

### 3.3 Stratum separation

Keep source-derived and synthetic strata separately identified and report their results separately unless the frozen SAP justifies a combined estimand. Do not pool strata merely to increase sample size or apparent performance. Cases with insufficient evidence remain UNKNOWN and are handled under predeclared rules.

## 4. SAP reconciliation status

The available SAP material identifies H3/RQ3 diagnostic measures as detection rate, sensitivity, specificity, precision, recall, F1 and false-positive/false-negative rates where class structure permits. It also requires the benchmark, ground truth, metrics, unit of analysis, replication rule, primary contrasts, statistical comparison family, uncertainty procedure and experimental conditions to be frozen before confirmatory execution.

The reviewed proposal and available SAP material do not, by themselves, supply a complete frozen H3 specification. The following items therefore remain to be explicitly reconciled and frozen; no values are invented in this record:

1. positive semantic-loss boundary-case taxonomy and case-inclusion rules;
2. eligible H3 population, sampling frame and source-group structure;
3. admission of source-derived and/or synthetic strata, with authority rationale;
4. reference-label definitions, applicability and UNKNOWN/missing-outcome treatment;
5. detector decision rule and prespecified performance threshold;
6. primary H3 metric and any secondary diagnostic metrics;
7. unit of analysis and treatment of multiple invariants/cases clustered within a source record;
8. confidence interval or other uncertainty procedure;
9. sample-size/precision rationale for the target performance criterion;
10. multiplicity and sensitivity-analysis treatment, where applicable;
11. held-out partition and leakage controls; and
12. exact versions/hashes of the codebook, invariant registry, detector and benchmark.

The available SAP wording is diagnostic and does not justify selecting a target threshold, population, sample size or inferential test after observing results.

## 5. Historical evidence boundary

Historical SCI-10 results, including prior detector/ground-truth agreement, remain historical bounded diagnostic evidence. They do not automatically establish the prospective H3 population, held-out performance, independent ground-truth eligibility or confirmatory support. Any historical benchmark used in H3 must be admitted prospectively under the frozen H3 protocol without retrospective relabelling or hold-out designation.

## 6. Governance and execution boundary

This reconciliation does not authorize:
- dataset acquisition or access acceptance;
- empirical annotation or reference-label production;
- pilot or confirmatory execution;
- changes to the approved proposal's RQs, objectives or hypotheses; or
- claims of institutional or supervisory approval not evidenced in the project record.

Any institutional or supervisory determination is conditional on the applicable rules and actual data use. It must not be presumed solely because a dataset is multilingual or publicly licensed. Dataset licence, access terms, privacy/data-management requirements and execution authorization remain separate controls.

## 7. Closure criteria

H3 may be considered protocol-ready only when the approved proposal and controlled SAP are reconciled to this sole-researcher reference process; all items in Section 4 are frozen; source/oracle authority and eligibility are justified; and the benchmark, detector and evidence manifests are versioned and hash-pinned.

H3 may be considered empirically evaluated only after authorized execution, complete case-level accounting, frozen-SAP analysis and reproducible evidence review. Passing CI or completing this document is not empirical validation.

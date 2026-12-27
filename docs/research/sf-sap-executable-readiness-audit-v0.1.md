# Executable SF and SAP Readiness Audit v0.1

**Audit date:** 2026-12-28  
**Repository:** `XXJanusXX/semantic-provenance`  
**Branch:** `research/in22-gen-mac-acquisition-20261227`  
**Scope:** Metric conformance and pre-execution readiness; no experiment execution.

## 1. Controlling measurement definition

The supplied LENS Metric Specification v0.2 defines case-level semantic loss as:

`SL_i = F_i / (P_i + F_i)`

when `P_i + F_i > 0`, and `SL_i = NA` otherwise. Dataset-level SL is the arithmetic mean of defined case-level SL values; `SF = 1 - SL`. PASS and FAIL are the determinately evaluated invariant outcomes. UNKNOWN is excluded from numerator and denominator and reported separately. Primary weighting is equal across applicable, determinately evaluated invariants; criticality is not a primary statistical weight. This aligns with the approved SF-primary SAP orientation.

The existing `evaluate_invariants` implementation computes `PASS / (PASS + FAIL)` for SF and `FAIL / (PASS + FAIL)` for SL, returning `None` when the denominator is zero. It counts UNKNOWN, NOT_APPLICABLE and INTRODUCED separately. On this arithmetic definition, the implementation is consistent with the metric ratio.

## 2. Executable conformance coverage added

`tests/test_sf_metric_conformance.py` adds tests for:

- equal-weight PASS/FAIL aggregation across REQUIRED and OPTIONAL invariants;
- exclusion of UNKNOWN, NOT_APPLICABLE and INTRODUCED from the determinate ratio;
- undefined SF/SL when no PASS/FAIL outcomes exist;
- the identity `SF + SL = 1` when the determinate denominator is non-zero;
- criticality being diagnostic rather than a primary metric weight.

These are software conformance tests. They do not constitute empirical validation, independent ground truth, or a completed confirmatory SAP.

## 3. Unresolved semantic-status conflict

The status mapping has now been resolved by `docs/research/metric-status-mapping-decision-v0.1.md`.

- The semantic layer retains `NOT_APPLICABLE` as a typed internal state.
- The metric layer includes it in the metric-level UNKNOWN count and preserves it as a diagnostic subcount, as required by Metric Specification v0.2.
- Strict UNKNOWN and NOT_APPLICABLE remain separately inspectable; neither enters the PASS/FAIL denominator.

The implementation now exposes `metric_unknown = unknown + not_applicable`. This resolves the reporting conflict without changing the arithmetic SF/SL ratio. The decision is recorded in the versioned mapping record and executable tests. CI run #1194 completed successfully on commit `5a5c6df300d3918a6e36aed3d72a974804a7a43f`; compilation, Ruff lint, pytest with coverage, and JSON-schema validation passed.

## 4. Confirmatory SAP parameters still not frozen

The current SAP records the primary endpoint, estimand direction, pairing unit and metric orientation, but does not yet freeze the following executable parameters:

1. Exact inferential test family and test statistic.
2. Alpha level.
3. Complete sign-flip enumeration versus Monte Carlo procedure; if Monte Carlo, assignment count and seed.
4. Bootstrap resample count, seed, interval type and confidence level.
5. Multiplicity policy for H2–H4 and any secondary outcomes.
6. Sample-size and precision rationale, including treatment of a small number of independent source groups.
7. Exact rules for missing pairs, failed runs, UNKNOWN, NOT_APPLICABLE, introduced information, exclusions and zero-determinate cases.
8. The population over which dataset-level case means are computed, including the four language-pair views sharing source-row/source-group identities.
9. Exact approved proposal and metric-specification version identifiers and SHA-256 digests.
10. Versioned SAP approval/hash and independent code-to-specification verification record.

No values are inferred from historical SCI-12 settings. No alpha, seed, resampling count, confidence level or multiplicity rule is invented here.

## 5. Design and independence constraints

- H1 remains the sole primary hypothesis: B3 versus B1 on case-level SF.
- The paired unit is the frozen source case; invariants are not independent inferential observations.
- The 2,048 language-pair observations arise from 512 provider rows and 410 exact-raw-URL groups. They must not be treated as 2,048 independent cases.
- Four language-pair views share source-row and group identities. The analysis must define the estimand across languages without pseudo-replication, including whether language is a repeated measure or a stratification factor.
- The 410 raw-URL groups are a conservative grouping proxy, not verified canonical documents or proof of statistical independence.
- H3 remains blocked from confirmatory claims until a separately eligible independent reference basis is justified. Sole-researcher labels and provider translations do not satisfy this requirement by themselves.

## 6. Execution gate

The principal researcher has granted `confirmatory_execution_authorized: true`. This is permission to proceed once the pre-execution conditions are met; it is not a waiver of those conditions.

**Current readiness:** `BLOCKED_PENDING_EXECUTABLE_SAP_PARAMETERS_AND_PRE-EXECUTION_GATES`. The status mapping convention is resolved and CI conformance checks pass; statistical parameters and other pre-execution gates remain open.

No confirmatory B1/B3 run or inferential test should start until the missing SAP parameters, status convention, matched case inventory, source-group/language analysis structure, condition manifests, metric verification and applicable governance controls are versioned and frozen.

## 7. Audit conclusion

The existing arithmetic SF/SL evaluator is provisionally consistent with Metric Specification v0.2 for determinately evaluated PASS/FAIL invariants and equal weighting. The new tests make that limited conformance executable. The status convention is resolved by the versioned mapping decision. Full confirmatory execution readiness remains blocked by the executable statistical parameters and other pre-execution controls.

This audit preserves the authorization decision while keeping the execution gate fail-closed.

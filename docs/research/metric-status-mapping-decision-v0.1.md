# Metric Status Mapping Decision v0.1

**Decision date:** 2026-12-28  
**Authority:** Principal-researcher implementation decision recorded under the approved Metric Specification v0.2  
**Applies to:** RQ1 evaluator and metric reporting  
**Status:** Adopted as an implementation clarification; no change to the SF/SL arithmetic.

## Decision

Metric Specification v0.2 is controlling for metric reporting. It requires non-applicable invariants to be represented in the metric record as UNKNOWN with the diagnostic reason `not applicable`. Missing observations are also UNKNOWN, but their reason must distinguish missing evidence from non-applicability.

The RQ1 semantic representation may retain `NOT_APPLICABLE` as an internal typed state because it preserves useful applicability information. At the metric-reporting boundary:

- `UNKNOWN` remains UNKNOWN;
- `NOT_APPLICABLE` contributes to the metric-level UNKNOWN count and retains a separate diagnostic subcount;
- neither UNKNOWN nor NOT_APPLICABLE enters the PASS/FAIL denominator;
- neither state is converted to PASS or FAIL;
- `INTRODUCED` remains separately counted and excluded from the preservation/loss ratio under the current implementation contract.

The evaluator therefore exposes both `unknown` (strict UNKNOWN observations) and `not_applicable` (diagnostic subcount), plus `metric_unknown = unknown + not_applicable` for conformance with Metric Specification v0.2.

## Rationale

This preserves the source specification's operational definition while retaining richer internal provenance. It avoids conflating why an invariant could not enter the determinate metric: the diagnostic subcount distinguishes genuine missing/uncertain evidence from a field that does not apply.

The decision does not change the primary SF formula, equal-weight rule, case-level aggregation, or statistical estimand. It does not resolve the remaining inferential SAP parameters.

## Verification

Executable coverage is in `tests/test_sf_metric_conformance.py` and `tests/test_core.py`. These tests verify the metric-level UNKNOWN mapping and that UNKNOWN/non-applicable outcomes do not enter the PASS/FAIL ratio. CI execution is pending at the time of this record.

## Non-claims

This decision does not establish construct validity, empirical metric validity, independent ground truth, confirmatory readiness or H1 support.

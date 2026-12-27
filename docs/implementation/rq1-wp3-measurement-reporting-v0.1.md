# RQ1 WP3 — case-level measurement reporting contract

**Status:** prototype engineering contract v0.1.0; not an approved SAP amendment.

## Purpose

WP3 adds a case-level serialization layer that preserves invariant status counts, the determinate denominator and undefined metric values. It makes the current evaluator's software outputs auditable without deciding the confirmatory estimand.

## Measurement accounting

For each case, the record retains counts for PASS, FAIL, UNKNOWN, NOT_APPLICABLE and INTRODUCED. The prototype determinate denominator is PASS + FAIL. Prototype semantic fidelity and loss are computed from those determinate outcomes; when the denominator is zero, both values are null/undefined rather than zero.

The serializer validates that counts reconcile to the total, that the evaluator's applicable count is consistent with its existing prototype convention, and that reported ratios agree with counts. Values are not rounded during calculation.

## Explicit limitations

- The field names deliberately say `prototype_semantic_fidelity` and `prototype_semantic_loss`.
- This does not resolve the SF-versus-SL primary endpoint conflict in the dissertation materials.
- It does not establish whether UNKNOWN or INTRODUCED belongs in any confirmatory endpoint denominator.
- It does not implement inferential tests, condition comparisons, sample-size logic or hypothesis decisions.
- It does not pool cases; independent unit and aggregation strategy remain governed by the approved protocol/SAP.
- Synthetic tests establish software accounting only, not empirical validity or support for H1-H4.

## Acceptance boundary

CI success can establish that the measurement contract behaves as implemented. Independent review and reconciliation with the controlling proposal, approved SAP and annotation protocol remain prerequisites before research freeze or confirmatory use.

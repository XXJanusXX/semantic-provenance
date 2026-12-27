# LENS execution authorization boundary

Status: engineering safeguard; not an approval, SAP freeze, protocol amendment, or execution authorization.

## Current executable boundary

- `benchmark_contract.run_benchmark()` is a development/validation-fixture runner only. It rejects any case assigned to `HELD_OUT` before invoking the evaluator.
- No authorized held-out/confirmatory execution runner is provided by this change.
- `sap_contract.freeze_sap_plan()` freezes and hashes the declared SAP payload. Its `approval_reference` is a traceability pointer; this function does not authenticate the referenced decision or the authority of its issuer.
- `verify_frozen_sap_plan()` verifies payload integrity and declared freeze fields only.
- `replication_preflight.verify_replication_inputs()` checks manifest integrity, source-register consistency, environment lock and container pinning. Its successful result is a reproducibility preflight, not a research authorization.

## Requirements before an authorized runner can be implemented

A separately approved, versioned authorization contract must define, at minimum:

1. the controlling protocol/proposal version and G1–G5 gate decisions;
2. the approving institutional/protocol authority, decision identifier, date, scope and expiry/revocation semantics;
3. the frozen SAP digest and resolved H1 estimand/endpoint;
4. the admitted dataset revision, access terms, ethics determination and dataset-manifest digest;
5. the B0–B4 condition-manifest digests and execution scope;
6. the code revision, environment/container digests, benchmark split and exact case inventory;
7. the identity and verification mechanism for the authorizing decision, including trusted issuer/key or an institutionally controlled verification service;
8. explicit researcher authorization for the particular execution.

A non-empty string, self-asserted JSON field, manifest digest, successful CI run, or synthetic test fixture is not proof of institutional approval. The verifier must fail closed for missing, invalid, expired, revoked, mismatched or out-of-scope attestations.

## Current research stops

- H1 remains unresolved between Semantic Fidelity (SF) and Semantic Loss (SL); no endpoint is selected by this engineering patch.
- IN22 remains unadmitted until the institutional ethics/access determination and dataset-admission process are completed.
- B0–B4 are not all end-to-end executable; B5 remains optional/deferred.
- No held-out or confirmatory experiment is authorized by this document or by a passing CI workflow.

## Interpretation

This boundary intentionally prevents the generic benchmark runner from being used to bypass the research protocol. Development and validation fixtures can support engineering verification, but cannot be relabelled as confirmatory observations or used to claim support for H1–H4.

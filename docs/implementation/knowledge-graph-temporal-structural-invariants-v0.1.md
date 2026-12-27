# KGE-14 — Temporal and structural invariant checks v0.1

## Scope

KGE-14 composes the existing graph-revision verifier and bitemporal assertion
ledger verifier into a deterministic engineering diagnostic report. It checks
revision content-address integrity, graph node and edge structure, duplicate
identifiers, edge endpoint closure, optional parent-revision inventory closure,
and the existing temporal ledger's event digest, timestamp, and backward-only
supersession checks. When a caller explicitly supplies an assertion-to-locator
inventory, it also runs the existing assertion digest and locator-closure
validator.

Findings are stable records with invariant identifier, diagnostic code,
location, and explanation. They are sorted deterministically and do not mutate
the revision, temporal ledger, assertions, or locators.

## Deliberate boundaries

This module does not introduce or modify the frozen research invariant
registry, semantic schema, RQs, hypotheses, SAP, metrics, experimental
conditions, ground truth, authorization manifests, or evidence-admission rules.
It does not infer scientific invariants, assign semantic truth, determine
evidence quality or sufficiency, establish independent review, or authorize
research execution.

Parent closure is checked only when a caller supplies an explicit inventory.
Assertion locator closure is checked only when the caller supplies a mapping;
missing supplied locator inventories are reported as structural omissions.
Neither check establishes that a cited source supports a claim.

The module reuses existing digest and temporal verification contracts. It adds
no cryptographic implementation, trust store, evidence mutation, ingestion, or
tombstoning behavior. This is engineering validation, not a confirmatory
experiment or scientific result.

## Validation

Synthetic tests cover valid graph/ledger composition, duplicate node and edge
identifiers, unresolved endpoints, revision tampering, explicit parent closure,
temporal event digest errors, optional assertion-locator closure, deterministic
finding order, and input type validation.

# Research workstream architecture and integration policy

## Branch ownership

- `research/rq1-semantic-preservation`: semantic representation, extraction adapters, invariant registry, reconciliation and semantic-preservation metrics.
- `research/rq2-cryptographic-provenance`: canonicalization, content addressing, signatures, key identity/trust lifecycle, provenance graph and verification.
- `research/rq3-reproducible-evaluation`: datasets, benchmark contracts, independent ground truth, deterministic runners, manifests, statistical reporting and replication.

## Shared contracts

RQ1 owns the semantic representation and invariant registry contracts. RQ2 consumes their stable serialized forms and must not redefine semantic meaning. RQ3 consumes the semantic and provenance contracts and records their exact versions in benchmark manifests.

Cross-cutting interfaces should be introduced in the earliest owning workstream and documented as dependencies. Avoid copying implementations across branches.

## Pull-request topology

The default research integration sequence is dependency-stacked where shared contracts are required:

1. RQ1 owns and proposes the semantic representation and invariant contracts.
2. RQ2 consumes the reviewed RQ1 contract version for canonicalization, signing and provenance verification.
3. RQ3 consumes the reviewed RQ1/RQ2 contracts for benchmark manifests, runners and statistical reporting.

A PR may target `main` only when it is intentionally self-contained and its diff does not depend on unmerged work. Otherwise it must target the appropriate dependency branch. A PR targeting `main` must not be treated as integrated merely because it is open, CI-passing or mergeable. Before merging any dependent PR, retarget/rebase it to the approved integrated base and verify the diff contains only its intended incremental changes.

The 2026-12-27 implementation increments include both main-based WP PRs and dependency-stacked execution-readiness PRs. This is a mixed topology, not evidence that either all-main or all-stacked is universally correct. Each PR's base, dependency chain and diff scope must be recorded in the dissertation completion register.

No workstream PR is automatically merged. Passing CI is necessary engineering evidence, not approval or scientific validation.

## Main branch policy

`main` is the authoritative integrated implementation. No direct research implementation commits are made to `main`. Only reviewed, validated and explicitly approved PRs are integrated.

## Validation minimum

Each workstream PR must include:

- scope and research-objective mapping;
- implementation summary and versioned contracts;
- unit, integration and negative tests;
- CI result and coverage report;
- limitations and threat/validity considerations;
- dependency and compatibility notes;
- explicit separation of software evidence from empirical evidence.

## Evidence provenance

Use immutable commit SHAs, PR numbers, workflow run URLs, schema versions, dependency lock information where available, and benchmark/configuration hashes. Do not describe a branch as empirically validated merely because CI passes.

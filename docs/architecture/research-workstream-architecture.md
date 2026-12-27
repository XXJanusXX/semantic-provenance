# Research workstream architecture and integration policy

## Branch ownership

- `research/rq1-semantic-preservation`: semantic representation, extraction adapters, invariant registry, reconciliation and semantic-preservation metrics.
- `research/rq2-cryptographic-provenance`: canonicalization, content addressing, signatures, key identity/trust lifecycle, provenance graph and verification.
- `research/rq3-reproducible-evaluation`: datasets, benchmark contracts, synthetic oracle and researcher-assigned reference labels, deterministic runners, manifests, statistical reporting and replication.

## Shared contracts

RQ1 owns the semantic representation and invariant registry contracts. RQ2 consumes their stable serialized forms and must not redefine semantic meaning. RQ3 consumes the semantic and provenance contracts and records their exact versions in benchmark manifests.

Cross-cutting interfaces should be introduced in the earliest owning workstream and documented as dependencies. Avoid copying implementations across branches.

## Pull-request topology

The integration sequence is intentionally stacked:

1. RQ1 implementation PR targets the existing v0.2 extraction baseline branch while PRs #1 and #2 remain open.
2. RQ2 implementation PR targets the RQ1 branch while RQ1 is unmerged.
3. RQ3 implementation PR targets the RQ2 branch while its dependencies remain unmerged.

After each dependency PR is approved and merged, retarget the next PR to the newly integrated base. Before merging, verify the PR diff contains only the intended incremental workstream changes.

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

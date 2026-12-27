# KGE-12 — Incremental knowledge-graph build v0.1

## Scope

KGE-12 adds an explicit-delta builder over the existing immutable graph revision
contract. A caller supplies additions, updates, and removals for graph nodes and
edges. The builder validates the base revision, checks identifier uniqueness and
operation preconditions, applies the delta to a copy of the graph payload, sorts
the resulting node and edge inventories, and emits a content-addressed child
revision whose sole parent is the supplied base revision.

The implementation reuses `knowledge_graph_revisions.build_graph_revision`
and `verify_graph_revision`; it adds no digest, signature, or trust-store
implementation. Identical base, delta, author, and timestamp inputs produce
identical revision digests.

## Immutable-evidence boundary

A removal operation only removes an identifier from the newly derived graph
projection. It does not delete, rewrite, retract, supersede, or tombstone source
documents, provenance records, semantic assertions, evidence locators, or prior
graph revisions. The base revision remains unchanged and addressable. Callers
must not interpret projection removal as evidence invalidation or a scientific
judgment.

All delta operations are explicit. The builder does not crawl repositories,
infer changes, resolve entities, adjudicate conflicts, inspect source evidence,
or determine authorization, completeness, truth, evidence sufficiency, or
admission. The resulting graph is a deterministic engineering artifact.

## Validation

Synthetic tests cover deterministic rebuilds, parent linkage, additions,
updates, projection-only removals, preserved graph-level fields, duplicate and
unknown identifiers, conflicting operations, invalid parent revisions, and
source snapshot immutability. These are engineering tests, not E0–E8
experiments, independent review, or confirmatory scientific evidence.

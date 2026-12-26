# KGE-11 — Deterministic repository intelligence v0.1

## Scope

KGE-11 adds a deterministic inventory and query layer over explicitly supplied
repository artifact metadata. Each artifact carries a normalized relative path,
content digest, byte size, declared artifact type, and explicit dependency paths.
The index is tied to a caller-supplied repository identifier and revision.

The builder sorts artifacts by path, rejects duplicate paths, normalizes
dependency ordering by contract, and creates a stable index digest using the
existing `semantic_provenance.sha256_digest` implementation. Verification
checks ordering, digest integrity, and closure of declared dependency paths.
Queries filter by literal path prefix and declared type; summaries report
counts and total indexed bytes.

## Deliberate boundaries

This version does not crawl GitHub, read a working tree, execute code, parse
language syntax, infer dependencies, inspect source contents, determine
ownership, classify research evidence, or decide scientific relevance.
Metadata must be supplied by a caller and is not independently verified against
a remote repository. The index is a deterministic engineering inventory, not
a claim that the inventory is complete.

A declared dependency is only a caller-supplied relation. It does not establish
semantic dependency, evidence lineage, source support, authorization, or
evidence admission. No files or immutable evidence are modified or deleted.

## Validation

Synthetic fixtures cover order independence, digest verification, duplicate
path rejection, normalized path constraints, dependency closure, deterministic
queries, summaries, and tamper detection. These tests are engineering tests
only; they do not execute E0–E8 or modify frozen LENS research protocols.

# KGE-08 — Semantic graph diff audit and validation v0.1

## Audit outcome

The authoritative workstream already contains a semantic graph revision and diff
implementation in `knowledge_graph_revisions.py`. This increment does not
create a duplicate diff engine. It audits, strengthens and documents the
existing capability.

## Existing implementation

- Graph snapshots are content-addressed using the repository's RFC 8785/JCS
  canonicalization and SHA-256 adapter.
- Revision envelopes bind graph ID, graph schema version, parent revision
  digests, timestamp, author and graph digest.
- Verification recomputes graph/revision digests and rejects malformed or
  tampered revisions.
- `diff_graph_revisions` requires valid revisions with the same graph ID.
- Nodes are compared by `node_id` or `id`.
- Edges are compared by explicit `edge_id`, or by a deterministic digest of
  the source/target/relation triple when no edge ID exists.
- Added, removed and changed node/edge identities are reported separately.
  Remaining graph fields and graph schema version changes are reported
  independently.
- Optional revision signatures reuse the existing LENS provenance record and
  Ed25519 interfaces; there is no independent cryptographic or trust store.

## Added engineering validation

The test suite is extended to cover:
- fallback edge identity when `edge_id` is absent;
- changed edge attributes under a stable fallback identity;
- graph-level field additions and removals;
- non-mutation of source revision payloads during diff.

The CI lint invocation is also corrected to include
`knowledge_graph_query.py`, which was registered for compilation and coverage
but omitted from the lint file list.

## Interpretation boundary

The diff is deterministic and identity-based. It does not infer ontology
equivalence, semantic entailment, temporal truth, scientific significance,
evidence sufficiency, human adjudication, research authorization or evidence
admission. A structural change report is an engineering observation, not a
scientific result.

Tests use synthetic graph fixtures. No production evidence is ingested and no
confirmatory experiment is run. No frozen RQs, hypotheses, SAP, metrics,
conditions, ground truth, authorization manifests or evidence-admission rules
are changed.

## Review status

This is a stacked, unmerged engineering PR. Merge remains subject to review
and explicit authorization.

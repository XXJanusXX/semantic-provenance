# Knowledge graph revisions and semantic diff v0.1

## Status and scope

This is an engineering implementation increment on `feat/knowledge-graph-revisions-v0.1`, based on the current LENS 24-hour execution branch. It adds a graph revision envelope, integrity verification, node/edge-aware semantic diff and optional signature integration.

It does not modify research questions, hypotheses, metrics, the Statistical Analysis Plan, experimental conditions, benchmark cases, ground truth, evidence-admission policy or execution authorization.

## Contract integration

The implementation reuses:
- `canonicalization.py` for RFC 8785/JCS canonical bytes and SHA-256 graph/revision digests;
- `semantic_provenance.py` for the existing provenance record and its established digest contract;
- `semantic_provenance_crypto.py` for Ed25519 signing and verification.

It does not introduce a new cryptographic algorithm, canonicalization implementation or trust store.

## Revision envelope

A `GraphRevision` contains:
- revision schema version;
- graph identifier and graph schema version;
- sorted parent revision digest identifiers;
- timezone-aware, UTC-normalized creation timestamp;
- author/actor label;
- canonical graph payload;
- JCS SHA-256 graph digest;
- JCS SHA-256 revision digest, also used as the revision identifier.

Parent revision identifiers are SHA-256 digests. A revision can have multiple parents to represent a merge of interpretation histories. Parent ordering is normalized to make the envelope deterministic.

The graph payload is detached and canonicalized at construction. The dataclass is frozen, but Python nested dictionaries are not deeply immutable; consumers must treat payloads as immutable and call verification before use, export, diff or signing.

## Verification

`verify_graph_revision` recomputes graph and revision digests, checks identifier binding, timestamp normalization, parent identifiers and payload validity. It reports errors and does not repair or mutate a revision.

JCS is explicitly used for graph and revision digests. This does not silently change the legacy provenance-record digest profile.

## Semantic diff

`diff_graph_revisions` first verifies both revisions and requires matching graph IDs. It compares:
- nodes by `node_id` or `id`;
- edges by explicit `edge_id`, or otherwise by the stable source/target/relation triple;
- remaining graph-level fields separately.

It returns deterministic sorted added, removed and changed node/edge identifiers plus changed graph-level field names. A graph schema-version change is explicitly reported as `@graph_schema_version`. Duplicate node/edge identities fail closed. A changed edge retaining its identity is reported as changed rather than remove/add.

This is a structural semantic diff over the declared graph representation. It does not infer conceptual equivalence, ontology entailment or scientific significance.

## Signature integration

`sign_graph_revision` creates an existing LENS `ProvenanceRecord` whose output commits to the complete graph revision envelope, then signs that record through the existing Ed25519 API.

`verify_signed_graph_revision` checks:
1. graph and revision digests;
2. binding between the graph revision and provenance record (record ID, activity, parent input digest, revision output digest, timestamp, author and graph metadata);
3. Ed25519 signature validity;
4. trusted-key status when `require_trusted=True` (the default).

A cryptographically valid but untrusted signature is not accepted by default. Passing `require_trusted=False` is an explicit caller policy and must not be confused with trusted verification. A valid signature establishes integrity/authorship under the supplied key-trust assumptions; it does not establish semantic correctness, source truth, evidence sufficiency or research authorization.

Private-key storage remains caller-owned. Do not persist private keys in source control, graph payloads or benchmark artifacts.

## Validation

The new test module covers deterministic JCS revision construction, parent normalization and validation, tamper detection, node/edge diff classification, invalid revisions, duplicate identities, trusted signature verification, valid-but-untrusted status and tamper rejection.

Tests use synthetic graph fixtures and generated ephemeral keys only. They are software-engineering tests, not confirmatory experiments or empirical research results.

## Limitations and next gates

- This increment does not yet provide a durable graph revision store, branch/reference compare-and-swap, append-only operation log or remote synchronization.
- The graph payload is a JSON-compatible object; schema validation remains the responsibility of the caller.
- Parent existence and DAG acyclicity across a stored revision collection require a repository/store-level validator.
- Semantic diff is identity-based; ontology-aware equivalence and temporal assertion diff remain future work.
- The new module is based on the current execution branch and must be integrated through the established stacked workstream review process. It is not a direct-main change.

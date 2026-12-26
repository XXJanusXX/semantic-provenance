# Semantic Provenance Core v0.1.0

## Scope

The initial executable prototype implements three bounded capabilities aligned to the repository's research objectives:

1. Semantic invariant reconciliation and observation-bounded semantic fidelity/loss.
2. Deterministic JSON canonicalization, SHA-256 content identification and hash-linked transformation records.
3. Unit-testable contracts and machine-readable schemas intended to support later benchmark/evidence integration.

## Package layout

- `semantic_provenance.invariants`: invariant definitions, observations and an evaluator.
- `semantic_provenance.canonical`: repository-defined canonical JSON profile and SHA-256 helper.
- `semantic_provenance.provenance`: content-addressed transformation records and chain verification.
- `schemas/semantic-provenance-record.schema.json`: external record validation contract.
- `tests/`: synthetic software tests only.

## Semantic evaluation semantics

Every declared invariant receives exactly one reconciled observation. Missing observations become UNKNOWN. NOT_APPLICABLE is kept separate. The initial semantic-fidelity and semantic-loss ratios use determinate PASS/FAIL observations only:

- SF = PASS / (PASS + FAIL)
- SL = FAIL / (PASS + FAIL)

The report must always be interpreted with PASS, FAIL, UNKNOWN, NOT_APPLICABLE and total counts. When no determinate outcomes exist, SF and SL are undefined (`None`), not zero. Optional invariants are not automatically removed from the report; applicability is represented by an explicit NOT_APPLICABLE status.

This is an implementation convention for the prototype, not a final confirmatory estimand or a claim that scalar ratios fully represent semantic meaning. The controlled protocol/SAP governs confirmatory definitions.

## Canonicalization profile

The prototype accepts JSON-compatible values; strings and object keys are Unicode NFC-normalized, keys are sorted, and compact UTF-8 JSON is emitted. Non-finite floating-point values, unsupported Python types, non-string keys and Unicode-normalization key collisions are rejected.

**Important:** this is a constrained, repository-defined canonical JSON profile. It is not represented as a complete RFC 8785/JCS implementation. A future interoperability claim requires conformance tests against the selected standard and implementation.

## Provenance model

Each record binds schema version, record ID, activity, agent, canonical input/output SHA-256 digests, predecessor record digest, UTC timestamp and metadata. A record digest covers the entire canonical record payload excluding its own digest.

The verifier detects duplicate IDs, payload changes and broken predecessor links. Hash chaining provides integrity/continuity evidence only. It does not authenticate an agent, protect a key, prove source truth or establish semantic correctness. Digital-signature authenticity remains a separate implementation item.

## Test and claim boundary

All tests use synthetic in-memory examples. They do not invoke models, consume a confirmatory benchmark, access semantic oracle labels, perform a pilot or produce research findings. Passing tests establishes only the tested software behavior.

# Semantic Provenance Core v0.1.0

## Implemented scope

The initial executable prototype aligns with the three research objectives:

1. Semantic invariant reconciliation and observation-bounded semantic fidelity/loss.
2. Deterministic JSON canonicalization, SHA-256 content identification and hash-linked transformation records.
3. Software contracts and synthetic tests that form a foundation for reproducible evaluation.

## Package API

The `semantic_provenance.py` module currently provides:
- invariant definitions and observations;
- explicit PASS, FAIL, UNKNOWN and NOT_APPLICABLE states;
- semantic fidelity = PASS / (PASS + FAIL);
- semantic loss = FAIL / (PASS + FAIL);
- constrained canonical JSON and SHA-256;
- hash-linked provenance record construction and chain verification.

Missing observations are UNKNOWN; they are never silently treated as PASS or FAIL. When there are no determinate observations, the metric values are undefined (`None`). Counts must always be reported with the ratios. These ratios are prototype conventions, not frozen confirmatory estimands.

## Canonicalization limitation

The JSON profile sorts keys, normalizes strings and keys to Unicode NFC, emits compact UTF-8 JSON, and rejects unsupported values, non-finite numbers, non-string keys and normalization collisions. It is a constrained repository-defined profile, not a complete RFC 8785/JCS implementation.

## Provenance limitation

Records bind canonical input/output digests, activity, agent, UTC timestamp, metadata and a predecessor digest. Chain verification detects content tampering, duplicate IDs and broken links. Hash chaining does not authenticate agents, bind signing keys, prove source truth or establish semantic correctness. Digital signatures remain a separate implementation item.

## Evidence boundary

Tests use synthetic in-memory data only. No model inference, pilot execution, confirmatory benchmark, oracle access, confirmatory analysis or scientific result is produced by this package.


## Runtime and serialization contracts

Invariant definitions and observations reject invalid identifiers, unsupported status values and malformed contract fields rather than silently coercing them. Provenance records expose a JSON-compatible dictionary representation. The test suite validates generated records against the published Draft 2020-12 schema, including the timestamp format.


## Deterministic structured invariant comparisons

The prototype supports three explicit comparators:

- `EXACT`: equality under the constrained canonical JSON profile.
- `SET_EQUAL`: order-independent equality for JSON arrays, with duplicate members ignored.
- `NUMERIC_TOLERANCE`: numeric equality within a declared finite, non-negative absolute tolerance.

Unavailable source or target values produce `UNKNOWN`. Invalid numeric types produce `FAIL`. These operators compare already-structured values; they do not extract semantic representations from natural-language text, infer paraphrase equivalence, or establish reference-label authority. The prototype comparator consumes structured values; reference labels must be established separately under the approved annotation protocol. Comparator selection and tolerance values must be specified before evaluation and must not be tuned against held-out outcomes.

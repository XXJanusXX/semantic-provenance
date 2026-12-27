# RQ2 cryptographic provenance increment v0.1.0

## Purpose

This increment adds an end-to-end Ed25519 signature primitive for the existing hash-linked provenance record. It establishes the distinction between cryptographic signature validity and trust in the identity represented by a key.

## Implemented contract

The `semantic_provenance_crypto.py` module provides:

- Ed25519 keypair generation in PEM format for tests and controlled development.
- Signature creation over the provenance record digest.
- A versioned signature envelope containing record ID, record digest, algorithm, caller-managed key ID, public-key fingerprint and Base64 signature.
- Verification of record digest integrity, envelope-to-record binding, public-key fingerprint and Ed25519 signature.
- Optional key pinset verification mapping a key ID to an expected public-key fingerprint.
- Three explicit outcomes: `VALID_TRUSTED`, `VALID_UNTRUSTED` and `INVALID`.

A valid signature without a matching trust pin is reported as `VALID_UNTRUSTED`. The library does not infer an agent's real-world identity from a key ID. A trusted pinset is an external trust assertion supplied by the caller.

## Security properties and limitations

- The signature protects the record digest, which commits to the canonicalized provenance payload.
- The verifier recomputes the record digest before verifying the signature.
- A trusted key ID cannot be rebound to a different fingerprint when that ID is present in the supplied pinset.
- Ed25519 is the only supported algorithm in this increment; algorithm negotiation and downgrade handling are not implemented.
- Private-key generation is provided, but secure storage, HSM/KMS integration, access control, rotation, revocation, compromise recovery and organizational identity proofing are not.
- There is no trusted timestamping service or non-repudiation guarantee beyond the cryptographic evidence and external governance assumptions.
- The included helper emits an unencrypted PKCS#8 private-key PEM for development/testing. Production callers must use an appropriate secure key-management system and must not persist private keys in source control or benchmark artifacts.
- Hashes and signatures establish integrity/authorship under key trust assumptions; they do not establish that source data is true or that semantic transformations are correct.

## Validation

Synthetic tests cover valid trusted signatures, valid-but-untrusted signatures, wrong public keys, tampered records, key-ID fingerprint substitution and schema validation. These tests demonstrate software behavior only; they do not constitute a security certification or empirical evaluation.

## M2 canonicalization and trust lifecycle increment

The validation-sequence branch adds `canonicalization.py` with explicit RFC 8785/JCS canonical-byte and SHA-256 functions using the `rfc8785` package. The original constrained `canonical_bytes` profile remains unchanged to avoid silently changing historical record digests; callers must opt into JCS and a future versioned provenance-record contract must state which canonicalization profile is used. Cross-language fixtures are stored in `tests/vectors/jcs-vectors.json` and should be consumed by independent implementations.

`trust_store.py` adds deterministic, caller-managed key records with ACTIVE, RETIRED, REVOKED and COMPROMISED states, rotation, expiry and pinset generation. Only active, non-expired keys are returned for current verification. This is an in-memory policy primitive, not a persistent trust service, KMS/HSM, trusted timestamp mechanism or historical revocation adjudicator. A production deployment still needs durable authenticated storage, access control, audited administration and a defined policy for signatures created before key retirement or compromise.

## Remaining RQ2 work

- RFC 8785/JCS canonicalization and cross-language test vectors.
- Formal trust-store interface and key lifecycle (rotation, revocation, expiry and compromise handling).
- Multi-stage provenance DAG with branch/merge semantics and graph verification.
- Signed evidence bundles and external evidence references.
- Replay, substitution, reordering, key-compromise and malformed-envelope security tests.
- Independent implementation interoperability and performance evaluation.


## M3 provenance graph and evidence bundle increment

The validation-sequence branch adds a provenance DAG model supporting roots, forks and merge nodes. Graph edges are accepted only when committed by the signed record payload: the legacy `previous_record_digest` is retained for a single predecessor, while additional merge parents must be listed in `metadata.parent_digests` before the record is signed. The graph validator checks unique record IDs/digests, parent completeness and acyclicity. Signed evidence bundles bind the graph inventory, records, signature envelopes and public-key material into a bundle digest; verification checks each record signature and confirms graph edges match the signed payload.

The bundle digest is an integrity checksum, not a separate signature by itself. Authenticity comes from the included record signatures and trust-pin policy. Public keys are included for portability, but trust still depends on an external trusted pinset. No trusted timestamp, durable evidence repository, KMS/HSM or organizational identity proofing is supplied.

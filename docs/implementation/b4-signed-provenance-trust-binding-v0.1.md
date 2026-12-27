# B4 Signed Provenance and Trust-Lifecycle Binding v0.1

## Purpose

This increment composes the existing provenance-chain verifier, Ed25519
signature implementation, and caller-managed trust store. It signs every record
in a synthetic B4 provenance chain and verifies the signatures against the
active, non-expired key pinset at an explicit verification time.

## Bound evidence

The output includes:
- the original provenance records and one Ed25519 signature envelope per record;
- the chain digest and record count;
- cryptographic signature verification status;
- the trust-store digest and a digest-addressed key-lifecycle evidence reference;
- lifecycle state for each key (active, retired, revoked, or compromised), its
  fingerprint, creation/expiry metadata, replacement relation and reason;
- content-addressed artifact references for the chain, signatures and lifecycle.

The verification time is caller-supplied and timezone-aware. This avoids silently
using wall-clock time in reproducibility tests.

## Identity and trust boundary

A valid signature proves that the record digest was signed by the private key
matching the supplied public key. A matching active trust-store pin verifies
the caller-managed key ID/fingerprint association. Neither establishes that the
key belongs to a named person or institution. Accordingly, the output reports
signature_status=VERIFIED and signer_identity_status=UNAUTHENTICATED.

Private key material is never serialized into the result. Key custody and
identity proof remain external responsibilities. No KMS, HSM, identity provider,
trusted timestamp authority, second cryptographic implementation, or second
trust store is introduced.

## Boundaries

- Synthetic B4 fixtures only; tests use generated ephemeral Ed25519 keys.
- No production evidence is signed or ingested.
- No evidence admission, empirical B4 run, pilot, or confirmatory experiment.
- No RQ, hypothesis, SAP, metric, condition definition, ground truth,
  authorization, or evidence-admission rule is changed.
- A content-addressed locator does not prove durable artifact retention,
  accessibility, licensing, or independent inspection.
- A trusted key pin is not independent human identity authentication.

## Validation

The helper re-verifies the provenance chain, signature coverage, Ed25519
signatures, active key pinset, trust-store digest, chain/signature/lifecycle
artifact digests, and verification-time binding. It reuses the existing
semantic_provenance_crypto and trust_store interfaces.

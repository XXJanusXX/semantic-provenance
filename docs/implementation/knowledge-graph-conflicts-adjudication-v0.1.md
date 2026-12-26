# Conflict and adjudication ledger v0.1 (KGE-06)

## Purpose

KGE-06 records sets of competing semantic assertions and an append-only history
of review dispositions. It preserves disagreement as first-class graph metadata.
It does not select a scientifically true assertion automatically and never
rewrites, deletes, or suppresses the assertions or their evidence.

## Conflict-set contract

A conflict set contains:
- At least two distinct content-addressed assertion identifiers.
- A bounded classification: direct contradiction, incompatible values,
  temporal overlap, unresolved identity, source disagreement, or other.
- A rationale, explicit evidence-locator identifiers, and normalized UTC time.
- A deterministic SHA-256 content address using the repository's existing
  `sha256_digest` primitive.

Verification checks the digest and assertion/evidence closure against
caller-supplied inventories. The module does not infer conflicts from graph
structure or evaluate the quality or sufficiency of referenced evidence.

## Adjudication-event contract

Each event is scoped to one conflict set and records:
- A disposition: retain both, accept one, reject one, defer, escalate, or
  withdraw a prior decision.
- Actor/reviewer identifier, rationale, normalized UTC recorded time, and
  explicit evidence-locator identifiers.
- The prior event identifier, when extending an existing decision history.
- A deterministic SHA-256 event identifier and digest.

Events form a single append-only chain per conflict set. The first event has no
predecessor; subsequent events must reference the latest event for that conflict
and have strictly increasing recorded timestamps. A withdrawal is a new event,
not deletion or mutation of the prior disposition.

## Governance and non-goals

- Competing assertions coexist; no automatic assertion resolution occurs.
- Accept/reject/retain/defer/escalate/withdraw are recorded review dispositions,
  not claims of scientific truth.
- No graph rewrite, assertion mutation, evidence deletion, truth adjudication,
  evidence-sufficiency assessment, authorization, or research evidence admission.
- No independent human review is implied by the presence of an actor identifier.
- The module reuses the existing digest primitive and introduces no crypto or
  trust-store implementation.
- Synthetic fixtures and tests are engineering validation only. They are not
  confirmatory experiments, human adjudication, or independent evidence review.

## Validation coverage

Tests cover deterministic content addresses, competing assertion preservation,
assertion/evidence closure, digest tampering, duplicate IDs, unknown conflict
references, append-only decisions and withdrawal, prior-event ordering,
chronology, and rejection of unresolved evidence references.

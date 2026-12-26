# Reversible entity resolution v0.1 (KGE-05)

## Purpose
KGE-05 represents possible correspondence between two entity identifiers as an
evidence-referenced proposal and append-only review history. It does not merge
entities, rewrite graph edges, adjudicate scientific truth, or admit evidence.

## Contract
- A mapping proposal records two distinct entity IDs, method and version,
  optional bounded confidence, rationale, evidence references, and UTC timestamp.
- The proposal is content-addressed using the repository's existing SHA-256
  digest primitive. Verification checks endpoint existence and evidence-reference
  closure against caller-supplied inventories.
- Decision events distinguish candidate, accepted, rejected, superseded, and
  revoked dispositions. Events are append-only and link to a prior event.
- Acceptance is a recorded review disposition only. It is not an automatic
  identity merge or an assertion of scientific truth.
- Revocation and supersession preserve earlier events; no event is deleted.

## Boundaries
The module does not perform entity discovery, similarity scoring, automatic
resolution, graph rewriting, evidence-quality assessment, authorization checks,
independent human review, or research evidence admission. Confidence is metadata,
not a calibrated probability unless separately established. Synthetic tests are
engineering validation only and are not confirmatory experiments.

## Validation
The tests cover deterministic IDs, endpoint/evidence closure, tamper detection,
decision history, rejection, revocation, duplicate candidate prevention, and
invalid confidence. CI status must be assessed on the PR head; no test pass is
claimed solely from source inspection.

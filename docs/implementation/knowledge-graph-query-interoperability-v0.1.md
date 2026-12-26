# KGE-07 — Bounded graph query and interoperability adapter v0.1

## Status

Implementation proposal on a stacked, unmerged branch. This document describes
an engineering adapter only. CI results and independent review determine whether
the implementation gate is satisfied.

## Scope

KGE-07 introduces a deterministic, deliberately bounded bridge from the
repository's existing LENS JSON-LD export profile to RDF-like triples and
basic exact/wildcard triple-pattern matching.

- `jsonld_to_triples` expands the namespace prefixes already declared by the
  export context, maps `@type` to `rdf:type`, and represents JSON-LD
  `@id` references as IRI objects and `@value` objects as literals.
- `RDFTriple` provides immutable, sortable statements.
- `TriplePattern` supports exact subject, predicate, object, and object-kind
  filters; `None` means wildcard.
- `query_triples` returns sorted, deduplicated matches, the source JSON-LD
  digest, total match count, and explicit truncation status.
- The adapter does not mutate the source document and reuses the existing
  JSON-LD digest primitive.

## Deliberate limitations

This is not a general JSON-LD processor, RDF parser, RDF dataset implementation,
SPARQL parser/engine, conjunctive graph-pattern join evaluator, entailment
engine, OWL reasoner, SHACL validator, or external conformance certification.
Nested JSON literal objects are rejected. Query patterns are evaluated
independently and their union is returned; callers must not interpret this as
SPARQL join semantics or as a completeness guarantee beyond the documented
bounded operation.

The KGE-04 constraint validator remains the bounded structural validator.
KGE-02 remains the PROV-O/JSON-LD export adapter. No new graph store, crypto
primitive, signature format, trust store, or evidence lifecycle is introduced.

## Validation boundary

Tests use synthetic JSON-LD fixtures only. They cover deterministic flattening,
namespace expansion, literal/IRI distinction, exact and wildcard matching,
deduplication, truncation, malformed input rejection, and non-mutation.
These are engineering tests, not scientific experiments, evidence sufficiency
assessments, human adjudication, research authorization, or evidence admission.

## Safeguards

No frozen RQs, hypotheses, SAP, metrics, experimental conditions, ground truth,
authorization manifests, evidence-admission criteria, or prior research
evidence are changed. No production evidence is ingested and no confirmatory
experiment is run. The PR remains open and unmerged pending review and
explicit merge authorization.

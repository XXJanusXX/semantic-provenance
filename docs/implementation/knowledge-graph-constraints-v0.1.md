# Bounded ontology and constraint profile v0.1

## Scope

KGE-04 introduces a deterministic, versioned graph-structure validator. A profile declares node types, required/allowed properties, predicate domain and range, outgoing-edge cardinality, and whether a predicate requires explicit evidence-locator references.

This is a deliberately bounded validation subset. It is **not** a SHACL implementation, RDF validator, ontology reasoner, or semantic truth engine.

## Graph contract

The validator accepts a JSON-compatible graph object with `nodes` and `edges` arrays. Nodes carry `node_id`, `node_type`, and optional `properties`. Edges carry `edge_id`, `source`, `target`, and `predicate`; evidence-constrained edges carry `evidence_locator_ids`.

Cardinality is evaluated per source node and predicate. Domain/range checks compare declared node types. Evidence checks establish only that locator references are present and resolve against the caller-supplied locator inventory.

## Determinism and immutability

- Profile errors and graph violations are returned in stable sorted order.
- Duplicate identifiers, unresolved endpoints, unknown types/predicates, domain/range violations, property constraints and min/max cardinality are reported explicitly.
- The validator does not mutate the graph or profile.
- Validation output is a structural report, not an evidence-admission decision.

## Safeguards and conformance boundary

A conforming graph is not thereby true, scientifically adequate, independently reviewed, authorized, or admitted to any dataset or experiment. Extraction state and adjudication state remain separate. No automatic inference, adjudication, identity merge, provenance rewrite, or evidence admission is performed.

The implementation supports only the explicit profile rules above. It does not claim full SHACL semantics, RDF entailment, OWL reasoning, SPARQL, or external standards certification. Tests use synthetic engineering fixtures only; they are not LENS confirmatory experiments.

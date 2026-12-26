# Knowledge graph visualisation increment v0.1

## Scope

This increment adds graph projections and publication-oriented SVG output for the existing semantic-provenance research contracts. It does not change research questions, objectives, hypotheses, experimental conditions, metrics, or existing semantic/provenance schemas.

## Implemented projections

- **KG01 — Semantic representation graph:** projects the existing semantic representation collections (entities, relations, attributes, constraints, events, temporal, modality, polarity and quantities) into typed nodes and edges.
- **KG03 — Transformation provenance graph:** projects supplied provenance records, content digests and previous-record links into a directed lineage graph.
- **KG04 — Research evidence traceability graph:** projects explicitly supplied research-question, hypothesis, metric, benchmark-case, execution and evidence references. It does not infer missing evidence.

## Output

The Python API exports deterministic JSON graph data and dependency-free SVG renderings. No graph database, ontology reasoner, RDF serialization, or semantic inference engine is introduced.

## Use

Call the appropriate builder with dictionaries conforming to the existing repository contracts, then call `export_graph(graph, "artifacts/knowledge-graphs")`.

## Evidence boundary and limitations

- Graphs are projections of supplied records, not independent ground truth.
- The renderer is a simple review/publication starting point; dense graphs may require a dedicated layout engine.
- Builders reject duplicate semantic item IDs, duplicate provenance/evidence record IDs, duplicate provenance record digests, and unresolved semantic relation/attribute references.
- Provenance predecessor edges are drawn only when the previous digest resolves to a record included in the supplied collection; an external predecessor is not inferred or fabricated.
- These checks validate projection inputs only; they do not replace the repository's full schema, provenance, or research-evidence admission controls.
- The evidence graph only draws explicitly supplied links; it does not establish hypothesis support.
- SVG generation and unit tests demonstrate software behaviour, not empirical research findings.


## Input validation hardening

The graph builders validate required record identifiers and collection shapes before projection. Repeated graph references are accepted only when their node definitions are identical; conflicting definitions fail closed. Unit tests cover duplicate identifiers, conflicting node definitions and unresolved semantic references. Full source-schema validation remains the responsibility of the calling workflow.

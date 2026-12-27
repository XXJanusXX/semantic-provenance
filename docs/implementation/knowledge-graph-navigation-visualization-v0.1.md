# KGE-13 — Research navigation and visualization v0.1

## Scope

KGE-13 provides a deterministic, read-only node-link projection over a verified
knowledge-graph revision. It supports bounded neighborhood traversal
(outgoing, incoming, or bidirectional), deterministic shortest-path navigation,
and a stable circular coordinate layout suitable for downstream visualization
clients. Node and edge attributes are copied into view records; graph revision
payloads are not modified.

The view identifies the exact graph and revision digest from which it was
derived. Traversal order, node ordering, edge ordering, and coordinates are
deterministic for identical revision and view parameters. A caller-supplied
limit bounds rendered node count and is reported through a truncation flag.

## Deliberate boundaries

This is a navigation and presentation projection, not a general graph
visualization application, ontology reasoner, semantic search engine, or
scientific inference layer. Shortest paths and neighborhood reachability are
topological operations only; they do not imply evidential support, causal
relationships, claim truth, or scientific relevance. Circular coordinates are
layout hints, not a force-directed or semantically meaningful embedding.

The module validates graph revision integrity and edge endpoint closure for
navigation. It does not retrieve source documents, alter assertions, mutate
evidence, infer missing edges, adjudicate conflicts, or decide evidence
sufficiency, authorization, independent review, or admission.

## Validation

Synthetic tests cover deterministic full views and coordinates, directed and
bidirectional neighborhood behavior, bounded views, deterministic shortest
paths, malformed endpoints, unknown identifiers, read-only behavior, and
compatibility with child revisions. These are engineering tests only; they do
not execute E0–E8 or establish scientific findings.

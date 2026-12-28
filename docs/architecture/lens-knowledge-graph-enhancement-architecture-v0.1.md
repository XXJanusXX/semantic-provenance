# LENS knowledge graph enhancement architecture v0.1

**Status:** Proposed architecture; engineering design only  
**Target repository:** XXJanusXX/semantic-provenance  
**Baseline:** main  
**Implementation branch:** architecture/lens-knowledge-graph-enhancement-v0.1

## 1. Purpose

Define a governed evolution path for existing LENS knowledge-graph projections (KG01, KG03 and KG04) into a reproducible, temporally aware, interoperable and cryptographically verifiable research knowledge system.

This is an architecture proposal. It does not claim that proposed capabilities have been implemented, validated or demonstrated empirically. It does not modify the research protocol.

## 2. Design principles

1. **Evidence immutability:** frozen source materials, datasets, ground truth, manifests, execution outputs and admitted research evidence are immutable. Corrections are additive records; no graph operation may rewrite or prune evidence.
2. **Interpretation versionability:** ontology mappings, entity-resolution decisions, extracted assertions and graph projections may evolve through explicit, reviewable revisions.
3. **Provenance at assertion level:** every extracted or derived assertion retains source locators and a derivation trail. A graph edge without an evidence basis is not research evidence.
4. **Explicit epistemic status:** distinguish EXTRACTED, INFERRED, AMBIGUOUS and HUMAN_ADJUDICATED. These labels describe origin/review state, not truth or admissibility.
5. **Deterministic core:** canonicalization, identifiers, validation, graph diffs and integrity checks should be deterministic and testable without an LLM.
6. **Fail closed:** unresolved references, invalid schemas, conflicting identities, invalid signatures and incompatible versions must be surfaced, not silently repaired.
7. **Separation of concerns:** knowledge-graph engineering is not a change to RQs, hypotheses, metrics, experimental conditions, SAP, benchmark ground truth or authorization.
8. **Standards without overclaiming:** RDF/PROV-O/SHACL/SPARQL adapters should claim conformance only to exact supported and tested profiles.

## 3. Existing baseline

The existing graph increment provides:
- **KG01:** semantic representation projection.
- **KG03:** transformation provenance projection.
- **KG04:** explicit research-evidence traceability projection.
- deterministic JSON and SVG export and input-level validation.

The graph module is a projection/visualization layer. It is not currently a full ontology reasoner or a source of independent ground truth. Existing semantic-provenance and cryptographic modules remain the authoritative integrity mechanisms; graph integration must call or adapt those contracts rather than create a competing trust model.

The graph increment is currently on feat/knowledge-graph-visualization-v0.1, not on main. Its integration remains subject to the repository PR and review policy.

## 4. Target architecture

### 4.1 Immutable evidence and source layer

Contains source documents, datasets, benchmark cases, frozen ground-truth records, execution manifests, raw outputs, signatures and authorization records.

Requirements:
- content-address source artifacts using existing canonicalization and digest contracts;
- retain original bytes and source metadata;
- record stable source locators (document, page/section, file path, line/range, dataset row or artifact URI);
- prohibit destructive update, pruning, silent replacement and graph-driven tombstoning;
- represent corrections or superseding interpretations as new linked records.

### 4.2 Deterministic extraction and normalization layer

Responsibilities:
- parse repository code and structured documents deterministically where possible;
- use optional model-assisted extraction only behind explicit adapter interfaces;
- normalize identifiers and metadata without losing original values;
- emit source locators, extractor identity/version, configuration digest and extraction timestamp;
- record extraction status and ambiguity;
- support incremental rebuilds keyed by content and extractor/configuration versions.

An unchanged source plus unchanged deterministic extractor/configuration should produce the same normalized extraction payload. Model-assisted outputs must not be represented as deterministic unless repeatability has been demonstrated.

### 4.3 Governed semantic graph layer

Retain KG01, KG03 and KG04. Introduce these consolidated capabilities:

| Capability ID | Capability | Scope |
|---|---|---|
| KGE-01 | Evidence-bearing assertions | Attach source/evidence references, locator, extraction method and epistemic status to assertions and edges. |
| KGE-02 | Provenance interoperability | Map supported activities, agents, entities and derivations to a documented PROV-O profile. |
| KGE-03 | Temporal assertion model | Represent valid time and recorded time separately; preserve corrections and supersession history. |
| KGE-04 | Ontology and constraint profile | Version classes, properties, domains/ranges and supported constraints; validate with a documented SHACL subset/profile. |
| KGE-05 | Reversible entity resolution | Preserve source identities; represent candidate matches, adjudications, merge/split decisions and their history. |
| KGE-06 | Conflict and adjudication ledger | Record conflicting assertions, decision, rationale, actor, timestamp and referenced evidence without overwriting source claims. |
| KGE-07 | Query and interoperability adapters | Provide documented graph query API and optional RDF serialization/SPARQL over the supported profile. |
| KGE-08 | Semantic graph diff | Compare graph revisions at node, edge, assertion, evidence-link and ontology-version levels. |
| KGE-09 | Citation and answerability checks | Verify that a response/assertion has resolvable supporting evidence; do not infer scientific sufficiency. |
| KGE-10 | Research execution explainability | Link execution, configuration, software version, inputs, outputs and evidence artifacts. |
| KGE-11 | Deterministic repository intelligence | Extract code/document structure with source locations and explicit extracted/inferred/ambiguous status. |
| KGE-12 | Incremental graph build | Rebuild affected graph partitions; invalidate cache on source, extractor, schema or configuration changes. |
| KGE-13 | Research navigation and visualization | Add graph traversal, neighborhood, lineage, temporal views and impact analysis. |
| KGE-14 | Temporal and structural invariant checks | Engineering validation of graph invariants; no new confirmatory outcome without protocol authorization. |

### 4.4 Knowledge versioning and integrity layer

Use a commit-oriented graph history inspired by content-addressed version-control systems, while reusing LENS cryptographic primitives.

A graph revision should include:
- canonical graph payload and schema/profile version;
- content digest and parent revision identifier(s);
- operation/change records;
- author/actor identity and timestamp;
- source and configuration references;
- optional digital signature and trust status;
- immutable reference to the evidence set used to construct the revision.

Required operations:
- create revision;
- compare revisions;
- inspect change/operation history;
- create a reversible interpretation correction;
- verify object digest and revision lineage;
- verify signature against an explicitly configured trust policy;
- protect branch/reference updates against lost updates.

Digest validity proves byte-level integrity under the selected canonicalization profile. A valid signature establishes that a trusted key signed the covered payload. Neither establishes semantic correctness, scientific truth, authorization or evidence sufficiency.

Do not import a second cryptographic implementation or create an independent trust store. Reuse repository canonicalization, provenance and signature contracts after compatibility review.

### 4.5 Research intelligence layer

Provide graph traversal and lineage exploration; temporal queries using valid-time and recorded-time dimensions; hybrid retrieval combining lexical, vector and graph signals where separately evaluated; evidence citation and answerability checks; semantic impact analysis across graph revisions; and optional MCP/API access with read-only defaults.

Retrieval relevance, graph centrality, model confidence and answerability are navigation aids. They are not evidence-admission rules or hypothesis tests.

## 5. External design references and adoption boundaries

| Reference repository | Reusable design ideas | Explicit non-adoption / caution |
|---|---|---|
| TrustGraph | RDF/PROV-O interoperability, ontology profiles, SHACL-style validation, source-to-assertion explainability | Do not assume its internal ontology configuration is full OWL compliance; do not adopt its whole orchestration platform. |
| Utopia | Bitemporal facts, correction history, reversible resolution, conflict and decision ledger | Do not treat a product roadmap or implementation claims as validated LENS capabilities. |
| SelfGraph | Evidence-bearing relations, temporal queries, schema/cardinality checks, reversible identity mapping, citation checks | Do not use automatic contradiction resolution to rewrite immutable evidence. |
| Graphify | Deterministic AST/repository extraction, source attribution, incremental rebuilds, graph traversal and navigation | Extraction labels/confidence are not calibrated probabilities, scientific truth or evidence admissibility. |
| mnem | Content-addressed graph revisions, operation history, semantic diff, signed snapshots and versioned knowledge | Do not add a duplicate crypto substrate; reconcile its format/version and use LENS cryptographic contracts. |

These repositories are architectural references, not mandatory runtime dependencies. Prefer small, replaceable adapters over importing entire platforms.

## 6. Consolidated implementation sequence

### Phase A — Integrity and versioning foundation

1. Inventory current semantic, provenance and cryptographic contracts and their owning branches.
2. Define graph revision envelope and canonical serialization profile.
3. Implement deterministic graph digest and revision verification using existing LENS primitives.
4. Implement graph diff and append-only change/operation records.
5. Add negative tests for tampering, parent mismatch, duplicate IDs, invalid references and concurrent reference updates.
6. Define signed snapshot integration only after the existing signature/trust contract is reconciled.

### Phase B — Semantic governance

1. Define evidence-bearing assertion and locator model.
2. Define temporal assertion fields and correction/supersession semantics.
3. Define ontology profile and validation contract.
4. Add reversible entity-resolution and adjudication records.
5. Add conflict reporting without destructive automatic resolution.
6. Add PROV-O/RDF mappings with explicit conformance tests.

### Phase C — Research intelligence

1. Add query API and deterministic traversal.
2. Add citation resolution and answerability checks.
3. Add deterministic repository/document extraction adapters.
4. Add incremental graph rebuild and cache invalidation.
5. Add graph navigation and visualization enhancements.
6. Add optional MCP interface with read-only-by-default access controls.

### Phase D — Engineering evaluation

1. Test determinism, integrity, temporal semantics, reversibility and traceability using synthetic fixtures.
2. Test serialization round trips and standards-profile conformance.
3. Test performance and incremental rebuild behaviour on declared engineering datasets.
4. Record limitations, threat model and failure modes.
5. Keep all new measurements classified as engineering evidence unless the research protocol is formally reviewed and authorizes a research use.

## 7. Non-goals and protected research controls

This architecture does not revise RQ1, RQ2 or RQ3; revise H1–H4 or their status; add, remove or redefine metrics; alter experimental conditions, benchmark cases, ground truth or SAP; authorize E0–E8 or any confirmatory experiment; claim empirical support, generalisability or scientific novelty; or admit evidence merely because it appears in a graph or has a valid digest/signature.

Any proposed change to a protected research control requires the established authorization, review and reconciliation process before implementation or execution.

## 8. Acceptance criteria for this architecture increment

The architecture increment is acceptable when:
- existing KG01/KG03/KG04 contracts are explicitly preserved;
- all proposed capabilities have a single consolidated identifier and owner/phase;
- immutable evidence and mutable interpretation are separated;
- provenance and cryptographic trust are reused rather than duplicated;
- extraction origin and epistemic status remain explicit;
- temporal, entity-resolution and conflict changes are reversible and auditable;
- standards claims are bounded by tested profiles;
- engineering validation is explicitly separated from empirical research evidence;
- no protected research protocol artifact is modified.

## 9. Initial engineering backlog

| Work item | Deliverable | Gate |
|---|---|---|
| KGE-A1 | Contract inventory and dependency map | Read-only audit |
| KGE-A2 | Graph revision envelope specification | Architecture review |
| KGE-A3 | Canonical graph digest adapter | Unit and negative tests |
| KGE-A4 | Revision lineage and semantic diff | Unit/property tests |
| KGE-B1 | Evidence-bearing assertion schema | Schema review |
| KGE-B2 | Bitemporal assertion schema | Temporal semantics review |
| KGE-B3 | Ontology/constraint profile | Profile conformance tests |
| KGE-B4 | Reversible identity and adjudication ledger | Audit/reversibility tests |
| KGE-C1 | Query, citation and answerability API | Contract and security tests |
| KGE-C2 | Deterministic extraction and incremental build | Determinism/cache tests |
| KGE-C3 | Navigation/MCP adapter | Access-control tests |

No work item in this backlog is itself authorization to run confirmatory experiments.

## 10. Decision record

This increment selects a **modular, standards-aware, content-addressed graph architecture** with an immutable evidence boundary and versionable interpretation layer. It deliberately avoids mandatory adoption of TrustGraph, Utopia, SelfGraph, Graphify or mnem as dependencies.

The first implementation gate is a read-only contract inventory across current RQ workstream branches. Contract changes and cross-branch integration follow only after ownership and compatibility are documented.

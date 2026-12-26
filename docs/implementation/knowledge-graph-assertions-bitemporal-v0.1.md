# Evidence-bearing assertions and bitemporal lifecycle v0.1

## Scope

This increment implements the first runtime contracts for KGE-01 (evidence-bearing assertions) and KGE-03 (bitemporal assertion lifecycle). It is additive and graph-layer only. It does not change research questions, hypotheses, experimental conditions, the statistical analysis plan, benchmark cases, ground truth, evidence-admission criteria, or authorization manifests.

## Assertion contract

knowledge_graph_assertions.py introduces:

- EvidenceLocator: stable locator ID, source ID, locator type, URI, optional fragment, and optional SHA-256 digest of the referenced content.
- SemanticAssertion: subject–predicate–object claim, one or more explicit evidence locator IDs, extraction state, adjudication state, extractor identity/version, qualifiers, timestamp, and content-addressed assertion ID.
- verify_semantic_assertion: checks content-address integrity and that referenced locators resolve exactly against the supplied locator inventory.

Extraction and adjudication are deliberately separate dimensions. A complete extraction can remain unreviewed or contested. The model does not interpret extraction completeness, an accepted adjudication state, or a content digest as proof that a claim is true or that evidence is sufficient or admissible.

## Bitemporal lifecycle

TemporalAssertionEvent stores valid time (valid_time_start and optional end boundary), transaction/recorded time (recorded_at), lifecycle type, optional prior assertion ID for correction/supersession/retraction, rationale and content-addressed event ID.

Corrections append a new assertion and event. The earlier assertion/event is retained. The ledger rejects duplicate assertion introductions and forward/unknown supersession references. It does not rewrite valid-time history, infer a winning claim, or automatically resolve conflicts.

## API sketch

```python
from knowledge_graph_assertions import (
    EvidenceLocator, ExtractionState, AdjudicationState,
    TemporalEventType, build_semantic_assertion,
    build_temporal_assertion_event, append_temporal_event,
)

locator = EvidenceLocator(
    locator_id="loc-001",
    source_id="SRC-001",
    locator_type="document-fragment",
    uri="https://example.org/source",
    fragment="section-3",
)
assertion = build_semantic_assertion(
    subject={"entity_id": "E-1"},
    predicate="has_status",
    object="reported",
    evidence_locators=[locator],
    extraction_state=ExtractionState.COMPLETE,
    adjudication_state=AdjudicationState.UNREVIEWED,
    created_at="2026-12-27T00:00:00Z",
)
event = build_temporal_assertion_event(
    event_type=TemporalEventType.ASSERTED,
    assertion=assertion,
    valid_time_start="2026-01-01T00:00:00Z",
    valid_time_end=None,
    recorded_at="2026-12-27T00:00:00Z",
    rationale="Initial graph assertion.",
)
ledger = append_temporal_event([], event)
```

## Validation boundaries

The tests use synthetic fixtures only. They validate software invariants: required evidence links, identifier integrity, extraction/adjudication separation, UTC timestamp normalization, valid-time interval ordering, append-only correction, and rejection of unknown/forward supersession references.

They do not constitute a research experiment, human adjudication, independent evidence review, or authorization to populate a dissertation benchmark. Production source locators must be reconciled with the existing research source register and source-specific access/copyright constraints before use.

## Deferred

- PROV-O export and RDF/SPARQL adapters (KGE-02/KGE-07).
- Versioned ontology/constraint profiles (KGE-04).
- Human adjudication workflow and conflict resolution policy (KGE-05/KGE-06).
- Integration with existing signed provenance bundles and trust-store policy for event attestations.
- Dataset/benchmark integration, which remains gated by the frozen SAP and evidence-admission protocol.

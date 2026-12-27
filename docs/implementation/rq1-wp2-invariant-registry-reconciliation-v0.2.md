# RQ1 WP2 — invariant registry and reconciliation contract

**Status:** implementation proposal / engineering contract v0.2.0; not a frozen research protocol.

## Scope

WP2 adds a governed vocabulary for invariant applicability and case-level reconciliation. It does not change the approved Statistical Analysis Plan (SAP), H1–H4 estimands, sample-size assumptions, dataset eligibility, or experimental authorization.

## Registry controls

- Registry version and semantic-schema version are recorded separately.
- Invariant identifiers are stable within a registry version; duplicate identifiers are rejected by semantic validation.
- Comparator choice is explicit. Numeric tolerance is finite, non-negative and prohibited for non-numeric comparators.
- Contextual applicability requires a documented rationale. An unresolved contextual decision remains UNKNOWN rather than being silently treated as not applicable.
- Failure-mode tags are controlled vocabulary metadata; they do not themselves determine the observed reconciliation label.
- REQUIRED and OPTIONAL retain their existing diagnostic meaning. This increment does not redefine the SAP endpoint denominator or weighting.

## Reconciliation vocabulary

| Category | Operational meaning |
|---|---|
| PRESERVED | Evidence supports preservation of the invariant. |
| OMISSION | A source-supported semantic element is absent in the target. |
| SUBSTITUTION | A semantic element is replaced by a non-equivalent element. |
| POLARITY_REVERSAL | Positive/negative polarity or negation is reversed. |
| RELATION_CHANGE | A relation, role, direction or argument binding changes. |
| TEMPORAL_SHIFT | Time, interval, ordering or temporal relation changes materially. |
| MODALITY_CHANGE | Certainty, possibility, obligation or other modality changes. |
| QUANTITY_UNIT_ERROR | Quantity, magnitude, unit or dimension is altered incorrectly. |
| CONTRADICTION | Target content conflicts with source-supported content. |
| INTRODUCED | Target contains a task-relevant element not supported by the source. |
| INDETERMINATE | Available evidence cannot resolve preservation or loss. |
| NOT_APPLICABLE | The invariant does not apply under its declared rule. |

Labels are assigned from documented adjudication/evidence. This module does not infer these categories from arbitrary natural-language input. A finding records case ID, invariant ID, category, rationale and evidence references.

## Applicability

- ALWAYS: evaluate the invariant for every eligible case.
- WHEN_PRESENT: applicable only when the source contains the declared semantic element.
- CONTEXTUAL: requires a case-level adjudication. If the context decision is absent, the result is UNKNOWN; a decision requires a rationale.

## Evidence and limitations

Synthetic unit tests validate data contracts only. They do not establish inter-annotator agreement, detector accuracy, population performance, or support for H1, H2 or H3. The registry catalogue remains a candidate until reviewed against the approved proposal, annotation codebook and SAP. No pilot or confirmatory execution is authorized by this PR.

## Acceptance boundary

WP2 is ready for independent technical/research-method review when schema validation, duplicate-ID checks, applicability semantics and evidence-bearing finding contracts pass CI. It is not complete for confirmatory research until the controlling protocol and independent annotation/adjudication arrangements are approved.

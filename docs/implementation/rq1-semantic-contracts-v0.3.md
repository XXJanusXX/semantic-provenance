# RQ1 semantic contract increment v0.3.0

## Purpose

This increment establishes the first shared semantic data contract for the three-workstream research architecture. RQ1 owns the semantic representation and invariant contract; RQ2 will consume its versioned records for canonicalization and provenance; RQ3 will use the same contracts in benchmark cases and evaluation manifests.

## Semantic representation

`schemas/semantic-representation.schema.json` defines a versioned JSON representation with explicit collections for:

- entities and aliases;
- typed relations and their subject/object references;
- attributes and typed values;
- constraints and operators;
- events and participants;
- temporal expressions, intervals and relations;
- modality and scope;
- polarity and scope;
- quantities, units, dimensions and comparators.

The schema is intentionally model-neutral. It does not prescribe an LLM, ontology, extraction algorithm or language-specific parser. It is a structured representation contract, not a guarantee that every meaning in arbitrary text can be captured. Referential integrity (for example, ensuring every relation endpoint refers to an existing entity) requires semantic validation beyond JSON Schema and remains a follow-on task.

## Invariant registry

`schemas/invariant-registry.schema.json` defines registry-level metadata: stable invariant identifiers, semantic paths, categories, criticality, comparator, applicability and explicit numeric tolerance when the numeric-tolerance comparator is selected.

The registry is versioned separately from the semantic representation. Changes to invariant meaning or comparison semantics must increment the registry version and be documented; silent reinterpretation of an existing invariant identifier is not permitted.

## Extraction adapter contract

`SemanticExtractor` is a Python protocol for pluggable extraction adapters. The reference `StructuredRecordExtractor` implements deterministic declared-path extraction. It reports COMPLETE, PARTIAL or FAILED and identifies its adapter and version.

This contract allows future ontology- or model-mediated adapters without embedding those dependencies in the core. Adapter output is not independent ground truth. Confidence values, where supplied by future adapters, must not be interpreted as calibrated probabilities without separate validation.

## Evaluator safeguards

- Observation status must be an `InvariantStatus` enum value; untyped strings are rejected.
- Required and optional invariants are both included in the unweighted prototype fidelity/loss ratio, preserving the existing metric definition.
- Required-invariant failures are separately exposed as `critical_failed`; this is a diagnostic count, not a new confirmatory endpoint.
- A target-only declared field is `INTRODUCED`, not `NOT_APPLICABLE`. Introduced information is counted separately and is not folded into the preservation/loss ratio.
- A field absent from both source and target may be represented internally as `NOT_APPLICABLE` to preserve the applicability reason. At the metric-reporting layer, `NOT_APPLICABLE` is included in the Metric Specification v0.2 `UNKNOWN` count and retained as a separate diagnostic subcount; it is never treated as PASS or FAIL.
- Missing observations remain `UNKNOWN`. The metric-level UNKNOWN total is `UNKNOWN + NOT_APPLICABLE`; the evaluator exposes both the underlying UNKNOWN count and the non-applicable diagnostic count.
- The evaluator does not infer semantic equivalence from natural language.

The existing fidelity and loss ratios remain prototype software conventions. Confirmatory estimands and treatment of introduced/unknown outcomes are governed by the frozen Statistical Analysis Plan, not by these implementation defaults.

## Compatibility and validation

The existing v0.1 provenance-record schema remains unchanged. New schemas are additive and versioned. The CI workflow now targets `main`, `feat/**`, `fix/**` and `research/**` branches, compiles both modules, runs Ruff and pytest with coverage, and validates every repository JSON schema against Draft 2020-12.

## Remaining RQ1 work

- Cross-record referential-integrity validator for entity/relation/event references.
- Typed semantic path syntax and safe traversal for arrays and escaped property names.
- Semantic reconciliation taxonomy (omission, substitution, polarity reversal, relation change, temporal shift, unit conversion/error, modality change and contradiction).
- Contextual applicability evaluation and critical-failure policy, governed by explicit registry rules.
- Independent evaluation of extraction adapters against adjudicated ground truth.
- Model/language-specific extraction adapters only after the interface and benchmark protocols are stable.

## Evidence boundary

The tests in this increment validate schemas and software contracts using synthetic examples. They do not constitute a benchmark, independent annotation, pilot, confirmatory experiment or evidence supporting H1-H4.

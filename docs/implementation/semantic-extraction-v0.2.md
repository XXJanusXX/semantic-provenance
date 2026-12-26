# Semantic extraction and invariant detection v0.2.0

## Scope

This increment adds a deterministic, schema-declared semantic-field extraction
baseline for structured JSON-like records. A researcher declares the semantic
paths that must be preserved; the detector extracts those values from source
and target records and emits the existing PASS, FAIL and NOT_APPLICABLE
observations consumed by the v0.1 evaluator.

## Contract

- Paths use the restricted `$` / `$.object.property` notation.
- Explicit JSON `null` is distinct from an absent property.
- A source-present field missing from the target is FAIL.
- A source-present field with a changed structured value is FAIL.
- An unchanged source-present field is PASS.
- A field absent from the source is NOT_APPLICABLE, including when a target
  adds that field; additions are not preservation evidence.
- Unsupported values fail closed through the canonical JSON profile.

## Research boundary

This is a deterministic structured-record baseline, not a natural-language
semantic parser, ontology reasoner, LLM evaluator or multilingual detector.
It does not infer entities, polarity, quantities or temporal expressions from
free text. Its outputs are software-level observations over declared fields,
not independent ground truth or confirmatory experimental evidence.

The baseline provides a transparent comparator for later ontology-mediated
and model-mediated extraction. Those extensions must retain explicit
UNKNOWN/error handling, versioned extraction contracts and independent
ground-truth evaluation. H1 remains the sole primary hypothesis; H2-H4 remain
secondary. The research questions and hypothesis mapping are unchanged.

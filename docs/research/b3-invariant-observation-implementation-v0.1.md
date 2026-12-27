# B3 invariant observation implementation note v0.1

## Scope

This increment adds diagnostic invariant-observation generation to the synthetic B3 model-development pipeline. It consumes the caller-supplied invariant registry already structurally validated by `invariant_registry.py`; it does not create, approve or select a study registry.

## Execution sequence

1. Validate the synthetic fixture and source semantic record.
2. Validate the supplied registry against the supplied Draft 2020-12 schema and bind its constrained canonical digest.
3. Execute the configured model transformation and strictly validate the target record.
4. Resolve each declared semantic path independently against source and target using `semantic_paths.resolve_semantic_path`.
5. Apply the registry comparator: EXACT, SET_EQUAL or NUMERIC_TOLERANCE.
6. Apply applicability rules: ALWAYS, WHEN_PRESENT or CONTEXTUAL.
7. Emit typed observations and an `EvaluationReport`, bound to registry, source and target digests.

## Observation rules

- A path present in both records is compared using its declared comparator.
- A source-only path is FAIL (omission).
- A target-only path is INTRODUCED, including under WHEN_PRESENT.
- A path absent from both records is NOT_APPLICABLE.
- CONTEXTUAL applicability without an explicit caller decision is UNKNOWN.
- Missing observations remain UNKNOWN through the existing evaluator.
- Boolean values are not numeric values for NUMERIC_TOLERANCE.
- Non-finite values and non-canonical JSON records fail closed before evidence digests are emitted.
- Invalid paths, unsupported comparators, invalid registry definitions and registry-digest mismatches fail closed.

## Evidence and metric boundary

The output includes per-invariant values, status, rationale and evidence reference; registry ID/version/digest; semantic schema version; source/target digests; aggregate diagnostic counts; and the existing prototype fidelity/loss ratios. REQUIRED failures remain separately visible through `critical_failed`.

These ratios and observations are software diagnostics only. Their interpretation as research estimands, handling of UNKNOWN/INTRODUCED outcomes, and any confirmatory analysis remain governed by an approved and frozen SAP. The current SAP endpoint conflict remains unresolved.

## Explicit exclusions

- No study registry is approved by this implementation or its tests.
- No natural-language semantic equivalence is inferred.
- No external dataset, held-out record, independent ground truth or participant data is accessed.
- No pilot or confirmatory experiment is executed.
- No signer, operator, model server or institutional authority is authenticated by a digest.
- No research execution authorization is created.

All tests use synthetic records and registries labelled TEST-ONLY-NOT-APPROVED. This is engineering validation under the development boundary, not empirical evidence for H1-H4.

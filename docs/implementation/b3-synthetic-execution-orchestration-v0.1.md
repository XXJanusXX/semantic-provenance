# B3 Synthetic Execution Evidence Orchestration v0.1

## Purpose

This module composes the existing B3 model pipeline with the existing Ollama
execution-evidence binder and the v0.2 condition execution evidence schema. It
produces one schema-validated, completed synthetic development envelope for a
registered SyntheticBoundaryCase.

## Evidence binding

The caller supplies semantic contract and invariant registry objects, execution
and comparison identifiers, source revision, dataset/environment/configuration
digests, and timezone-aware start/completion timestamps. Timestamps are supplied
rather than generated internally.

The envelope binds B3 condition, case and pair identifiers; runner and adapter
versions; model identity and generation settings; task/system/source, request,
response and output digests; model artifact references; semantic-contract and
invariant-registry digests; and semantic source/target plus serialized pipeline
result artifacts.

Content-addressed locators do not prove that artifact bytes are durably retained,
accessible, licensed, or independently inspected.

## Explicit boundaries

- Only unchanged repository-generated synthetic fixtures are accepted.
- Tests use a fake transport; no live Ollama endpoint or external data acquisition.
- The invariant registry is structurally validated. Invariant truth is not
  evaluated by this orchestrator.
- Semantic validation and reconciliation outputs are engineering artifacts,
  not adjudicated ground truth or scientific conclusions.
- Every envelope is confirmatory=false. The underlying pipeline reports
  execution_authorized=false and invariant_evaluation_performed=false.
- COMPLETED means this synthetic software path completed; it does not mean an
  empirical B3 condition or authorized research run completed.
- No RQ, hypothesis, SAP, metric, condition definition, ground truth,
  authorization, or evidence-admission rule is changed.
- No evidence is admitted, and no pilot or confirmatory experiment is executed.

## Validation

The envelope is checked against the caller-supplied v0.2 JSON Schema using
Draft 2020-12 and a format checker. Existing SHA-256, B3 pipeline, Ollama
adapter, and B1 evidence binder interfaces are reused. No new cryptographic
implementation, key store, or trust store is introduced.

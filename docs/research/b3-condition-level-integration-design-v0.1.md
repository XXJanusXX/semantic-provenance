# B3 Condition-Level Integration Design v0.1

**Status:** Engineering design only; not an approved protocol amendment, SAP freeze, dataset admission, pilot authorization or confirmatory authorization.  
**Branch:** `research/correctness-hardening-and-research-readiness-20261226`

## 1. Purpose and boundary

B3 is defined as the Ollama-mediated transformation with LENS semantic-contract validation and reconciliation. The existing `B3SyntheticDevelopmentOrchestrator` validates pre-existing synthetic source/target records. It does not invoke Ollama, generate a target representation, or construct a complete B3 execution manifest. This document specifies the integration boundary required before such a runner can be implemented.

Any future runner in this branch must remain a development-only synthetic harness until all separate institutional and research gates are satisfied. It must reject source records not drawn from the registered synthetic fixture set, must not load benchmark datasets or held-out partitions, and must emit `confirmatory=false` with an explicit synthetic evidence scope.

## 2. Authoritative technical contracts

The current RQ1 contract increment v0.3.0 defines:
- A model-neutral semantic representation with explicit entity, relation, attribute, constraint, event, temporal, modality, polarity and quantity collections.
- A separately versioned invariant registry with stable IDs, semantic paths, category, criticality, comparator, applicability and explicit tolerance for numeric-tolerance comparators.
- `SemanticExtractor` as the future adapter protocol; the structured reference extractor is deterministic declared-path extraction.
- Contextual applicability without an explicit decision must remain UNKNOWN.
- Adapter output is not independent ground truth.
- Prototype fidelity/loss ratios are software conventions; confirmatory estimands remain governed by the frozen SAP.

The current implementation provides `validate_semantic_record`, `evaluate_applicability`, `reconcile_semantic_records`, `OllamaChatAdapter`, `build_model_condition_fields` and `validate_condition_manifest`. These components are not yet a complete condition runner.

## 3. Required execution sequence for a future synthetic B3 harness

1. **Fixture admission:** accept only an unchanged `SyntheticBoundaryCase` from `generate_synthetic_boundary_cases()`. Preserve the registered source and case identity.
2. **Model identity:** resolve the exact locally installed Ollama model tag using the identity probe. Reject ambiguous, missing or mismatched model identity. Do not pull models or silently fall back to aliases.
3. **Matched task controls:** use the same base task instruction, source input, model digest, seed, temperature, top-p and output limit for B1/B3 paired synthetic checks. B3's LENS intervention must be recorded separately from the base task instruction. Never label a control-parity test as an outcome comparison.
4. **Transformation:** invoke the adapter once with a non-streaming request and capture request, response and output digests. Reject returned model mismatch and incomplete generation.
5. **Structured output boundary:** parse the model output as the declared semantic representation. Reject malformed JSON, unknown schema versions, extra undeclared fields where prohibited, invalid collection types and duplicate IDs. Do not repair, normalize or infer missing semantic content silently.
6. **Semantic validation:** run cross-record reference validation on the source and transformed records. A validation failure must be preserved as a failed execution with structured error evidence, not discarded.
7. **Invariant evaluation:** load a versioned registry only after its exact artifact and digest are supplied. Validate it against the registry schema; reject duplicate invariant IDs, invalid semantic paths, missing comparator/tolerance configuration and unsupported applicability rules. Do not invent a registry or treat the synthetic fixture labels as invariant authority.
8. **Applicability and comparison:** evaluate each invariant using the registry's applicability rule. CONTEXTUAL with no explicit context remains UNKNOWN. Apply only declared comparators and tolerances. Keep REQUIRED failures separately visible; do not derive a new confirmatory endpoint from software defaults.
9. **Reconciliation:** produce structured changes from the validated source and target records. Record that reconciliation is a diagnostic classification over structured records, not proof of natural-language equivalence or semantic truth.
10. **Manifest binding:** combine common execution fields, B1/B3 model identity and call fields, and exact B3 contract/registry digests and software versions. Run `validate_condition_manifest`. The helper `build_model_condition_fields` supplies only model-specific fields; it is not a complete manifest builder.
11. **Evidence output:** emit source, target, instruction, model, request, response, output, semantic-contract, invariant-registry and environment digests; validation reports; invariant-level observations; reconciliation; timestamps; execution status; evidence scope and `confirmatory=false`.
12. **Fail-closed completion:** do not emit a successful B3 result if any required step fails. Preserve failure evidence and do not retry with changed model, parameters or prompt under the same execution ID.

## 4. Explicit non-goals

This design does not:
- choose or amend the primary H1 endpoint (SF versus SL remains unresolved);
- resolve the historical SAP v0.1 SL-primary versus proposal SF mapping discrepancy;
- freeze the SAP or define inferential statistics;
- admit IN22 or any other source dataset;
- create independent ground truth or annotation/adjudication records;
- access held-out data, recruit participants, run a pilot or execute confirmatory experiments;
- authenticate an operator, model server, signer or external timestamp;
- establish ontology authority or implement B2;
- change B0 semantics or activate B5/DLT.

## 5. Preconditions for implementation beyond the existing fixture harness

| Required item | Current disposition | Fail-closed behavior |
|---|---|---|
| Semantic representation schema/version | Defined in RQ1 v0.3.0; verify exact branch artifact | Reject unsupported schema |
| Invariant registry artifact and digest | Schema defined; approved registry instance/authority not established in this integration | Do not invent registry; stop before invariant scoring |
| Semantic contract digest | Must bind exact approved semantic contract bytes | Missing digest blocks manifest completion |
| Contextual applicability decisions | No universal defaults permitted | Preserve UNKNOWN |
| B3 intervention specification | Must define the exact LENS system instruction and its relation to the base task prompt | Do not synthesize intervention wording |
| Ollama identity and call evidence | B1 adapter/identity plumbing implemented | Reject model mismatch or incomplete generation |
| H1 endpoint / SAP | SF versus SL conflict unresolved; SAP not frozen | No confirmatory endpoint computation |
| Research authorization | Independent gate evidence outstanding | Synthetic development only |

## 6. Evidence classification

A passing synthetic B3 integration test would establish only that the implementation executes the declared software path on registered fixtures and records its controls. It would not establish semantic fidelity on real-world language, treatment effects, H1-H4 support, external validity, independent reproduction or research authorization.

## 7. Acceptance criteria for a later implementation PR

- Unit tests for malformed model output, model mismatch, missing/invalid registry, duplicate invariant IDs, invalid semantic paths, UNKNOWN contextual applicability, missing required observations, and manifest digest mismatch.
- Positive tests for every registered synthetic fixture and each explicitly supported comparator.
- Negative tests proving no unregistered case, external dataset, held-out partition or confirmatory flag can enter the harness.
- Matched B1/B3 controls verified without claiming outcome evidence.
- Reproducible evidence bundle with immutable source revision and exact artifact digests.
- CI compilation, lint, complete test suite, schema validation and research source-register validation pass on the exact PR head.
- Human technical review before merge; research gate decisions remain separately evidenced.

**Decision:** Proceed with the above software boundary only. Until the missing preconditions are resolved by the appropriate authority, the existing B3 harness remains fixture-only and E0 remains PARTIAL.

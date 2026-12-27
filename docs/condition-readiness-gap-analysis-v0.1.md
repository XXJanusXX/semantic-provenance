# B0–B4 Condition Readiness Gap Analysis v0.1 — DRAFT

**Assessment date:** 2026-12-27  
**Baseline:** `research/correctness-hardening-and-research-readiness-20261226`  
**Related execution matrix:** `docs/execution-readiness-matrix-v0.1.md`  
**Status:** Engineering audit only. No protocol amendment, SAP decision, dataset admission, condition authorization or experiment execution.

## 1. Scope and method

This audit inspects the existing condition contract, manifest helpers, B1/B3 and B3/B4 matched-pair validators, B3 development pipeline, B4 synthetic provenance helper and associated tests. It identifies the difference between:

1. **Contract presence** — a field or validator exists.
2. **Engineering completeness** — the implementation binds and verifies the required execution artifacts.
3. **Condition executability** — a complete condition runner can execute the approved intervention and preserve complete run evidence.
4. **Research readiness** — protocol, dataset, ground truth, SAP and applicable authorization requirements are satisfied.

These levels must not be conflated. This document does not change any frozen definition or select a new scientific endpoint.

## 2. Consolidated findings

| Condition | Existing implementation | Specific gap | Readiness |
|---|---|---|---|
| B0 — Direct transformation | Common manifest validation; test confirms no deterministic assumption | No B0 adapter/runner or explicit operational capture contract. Common manifest does not bind a direct-transform implementation identity, instruction/prompt digest, request/response/output digests, completion/failure details or timing. Do not infer that B0 is deterministic or equate it with B1. | BLOCKED — operational design and runner |
| B1 — Ollama direct baseline | Ollama adapter, model identity probe and B1/B3 model-field helper; matched-pair validator | The helper returns model identity and request/response/output digests, but the condition validator does not require or validate those evidence fields. No evidence in this repository audit that the local runtime/model artifact has been verified in the target execution environment. | PARTIAL — adapter exists; evidence binding and runtime verification incomplete |
| B2 — Semantic/ontological mediation | Manifest validator requires ontology ID/version, mapping-rules digest and adapter ID/version | No ontology source/authority register, license/version pin, mapping-rule artifact, adapter implementation, or condition runner was found in the inspected baseline. The manifest fields are declarations, not proof that the named ontology or adapter was used. | BLOCKED — ontology/adapter design and implementation |
| B3 — Ollama + LENS semantic validation | Model pipeline, structured-output parser, semantic validation/reconciliation, invariant-registry validation, model-field helper | Existing B3 pipeline is a synthetic development pipeline. It does not produce a complete common condition manifest or complete execution evidence package. The separate B3 synthetic harness validates pre-existing source/target fixtures but is not a model runner. No end-to-end condition orchestrator binds all artifacts and preserves all failure states. | PARTIAL — synthetic model pipeline exists; complete runner/evidence package absent |
| B4 — B3 + conventional provenance/integrity | Provenance primitives, trust-store integrity, synthetic hash-chain helper and B4 manifest-field helper | Current B4 helper explicitly reports `signer_identity_authenticated=false`. Condition contract requires trust-store digest but does not require signature envelope, signer/key identity binding, signature verification result, key lifecycle/revocation evidence, provenance chain digest/count, or authenticated attestation. Hash-chain integrity is not signer authentication. | PARTIAL — synthetic integrity only; authenticated provenance path absent |

## 3. Cross-condition contract gaps

### 3.1 Common execution evidence

The common contract currently requires execution ID, case ID, source revision, dataset-manifest digest, environment digest, configuration digest, start timestamp, status and confirmatory flag. It does not, by itself, require:

- a finish timestamp or elapsed duration;
- explicit adapter/runner identity and version;
- exact condition configuration artifact and its digest beyond a generic configuration digest;
- request, response, transformed-output and normalized-output digests where applicable;
- structured failure code/category and preserved partial evidence for failed runs;
- retry count and retry lineage, including whether parameters changed;
- a complete artifact inventory or references to durable evidence objects;
- explicit distinction between NOT_RUN, failed-before-call, failed-during-call and failed-after-output states.

These are candidate engineering requirements for a future versioned manifest extension. Do not add them to the frozen contract without versioning and review.

### 3.2 Matched-pair control

The current B1/B3 and B3/B4 validators compare case, pair ID, source revision, dataset digest, environment, model identity, task/source digests, generation parameters and relevant LENS versions. This is a useful structural control, but:

- equality of declared fields does not prove the underlying artifacts match those declarations;
- the validators do not independently resolve or inspect the referenced source, model, environment or configuration artifacts;
- model request/response/output digest fields are not mandatory in the condition contract;
- task-instruction digest equality does not prove the B3 intervention is isolated to the intended LENS system context;
- the validators do not establish randomization, run-order controls, repeated-run policy or absence of cross-case contamination.

The manifest validator should remain a structural check. Artifact resolution and protocol-level controls require separate evidence.

### 3.3 Status and completion semantics

The contract accepts COMPLETED, FAILED and NOT_RUN, but does not currently require a status-specific evidence shape. A future version should define which fields are mandatory for each state, while preserving all failures and preventing failed/incomplete cases from silently disappearing from denominators.

## 4. Condition-specific acceptance criteria

### B0
- Investigator-approved operational definition consistent with the proposal's “direct transformation” condition.
- Versioned adapter/runner and configuration identity.
- Explicit capture of all inputs, outputs, failures, retries and execution parameters required by the protocol.
- No assumption of determinism unless separately established.
- Matched source/case linkage to relevant comparator conditions where the approved design requires it.

### B1
- Exact Ollama runtime and model artifact identity resolved in the execution environment.
- Model tag, immutable model digest, runtime version and generation parameters captured.
- Request, response and output digests bound to the common manifest.
- Failures and model mismatches retained as failed executions; no silent fallback or alias substitution.
- B1/B3 matched controls verified against the actual referenced artifacts, not only matching strings.

### B2
- Named ontology source and authority, version/revision and applicable license/access terms.
- Immutable ontology artifact or retrievable authoritative reference and digest.
- Versioned mapping rules with digest, directionality, coverage and unsupported-term behavior.
- Versioned adapter with deterministic parsing/normalization rules where claimed.
- Provenance for mappings and unresolved concepts; no silent inference or ontology substitution.
- B2's role remains diagnostic/supporting unless the approved proposal says otherwise.

### B3
- End-to-end runner sequence from synthetic fixture admission (during engineering) through model identity, transformation, structured-output parsing, semantic validation, invariant-registry validation, applicability, reconciliation and manifest/evidence generation.
- Exact semantic schema, invariant registry and validator/reconciliation versions bound by digest.
- Contextual applicability remains UNKNOWN without explicit context; no invented registry or labels.
- Every failure state is preserved with structured evidence.
- Synthetic-only guard remains fail-closed; no production/held-out dataset path in a development harness.
- Later empirical runner requires separate protocol and authorization controls.

### B4
- Exact B3 intervention and inputs preserved in matched comparison.
- Canonicalization profile and digest algorithm bound to the exact implementation/version.
- Provenance records linked to input/output digests and prior-record lineage.
- Signature envelope binds signer/key identity, record digest, algorithm and key version.
- Trust root and key lifecycle/revocation policy independently governed and verifiable.
- Signature verification result and key identity evidence retained per record.
- Explicit distinction between chain integrity, signature validity, signer authentication and independent attestation.
- Current synthetic hash-chain helper must not be represented as satisfying these criteria.

## 5. H3 evidence-manifest limitation

The H3 validator requires detector version, positive-case-set digest, ground-truth digest, annotator-set digest, adjudication-record digest and a boolean asserting ground truth independence. This is a useful minimum structural check. It does not verify that:

- the referenced ground-truth package actually exists and matches its digest;
- the annotator set contains distinct qualified annotators;
- the adjudicator is independent of the original annotators;
- original votes and disagreements are retained;
- the positive-case inventory was frozen before detector evaluation;
- detector outputs are bound to the same case inventory;
- labels were blinded from detector outputs;
- the codebook and invariant applicability version are pinned.

These are evidence-package and process-verification requirements, not grounds to invent new annotation rules in this engineering audit.

## 6. Recommended implementation sequence

| Order | Engineering increment | Acceptance evidence | Guardrail |
|---|---|---|---|
| 1 | Specify a versioned common run-evidence envelope for status-specific artifacts | Schema tests for COMPLETED/FAILED/NOT_RUN and digest/reference closure | Do not mutate v0.1 in place; version and review the extension |
| 2 | Add a B0 adapter/runner design and synthetic-only contract tests | Explicit transformation identity and complete failure/output capture on synthetic fixtures | Do not redefine B0 or claim deterministic behavior |
| 3 | Strengthen B1 manifest evidence binding | Require and verify model/runtime/request/response/output evidence in a new manifest version | No live dataset or confirmatory run |
| 4 | Complete B3 synthetic end-to-end orchestration | Model call through validation/reconciliation with complete synthetic evidence package | Fixture allowlist, no held-out or production data |
| 5 | Implement B2 only after ontology authority and scope are selected | Pinned ontology/mapping artifacts, adapter tests and unresolved-mapping accounting | Do not select an ontology by convenience or silently alter research scope |
| 6 | Design B4 signed provenance envelope and trust lifecycle | Synthetic signature verification, key identity binding, revocation and tamper-negative tests | Reuse the existing cryptographic/trust interfaces; no second trust store |
| 7 | Complete H3 evidence-package verifier | Digest closure and process-evidence references for inventory, votes, adjudication and detector output | Does not certify annotator competence or scientific truth |

## 7. Explicit non-blockers and boundaries

- Engineering work on synthetic fixtures, schemas, adapters, documentation and tests may continue without dataset admission.
- B5 remains optional/deferred and is not required to complete the B0–B4 core path.
- Institutional review is conditional on actual applicable requirements, not a blanket prerequisite for engineering.
- A named ontology field is not proof of ontology authority or use.
- A trust-store digest or hash-chain digest is not signer authentication.
- A valid condition manifest is not proof that a run occurred, that the intervention was delivered, or that an outcome is scientifically valid.
- Synthetic tests do not establish empirical support for H1–H4.
- No source dataset acquisition, independent annotation, held-out access, pilot or confirmatory execution is performed or authorized by this audit.

## 8. Conclusion

The current contract provides a useful structural skeleton for B0–B5 and matched comparisons. The largest condition-engineering gaps are the absence of a B0 runner, the absence of a B2 ontology/adapter implementation, incomplete evidence binding in B1 manifests, incomplete end-to-end B3 orchestration, and the lack of authenticated signer identity in B4. Cross-condition run-state evidence is also incomplete. These should be addressed as versioned engineering increments while the separate protocol, dataset, annotation, SAP and authorization decisions progress through the approved DSRM process.

# B3 structured-output and invariant-registry implementation note v0.1

**Status:** Engineering implementation evidence only  
**Research status:** No pilot or confirmatory execution  
**Protocol status:** No amendment, SAP freeze, or authorization decision

## Implemented components

| B3 design step | Implementation | Verification | Boundary |
|---|---|---|---|
| Strict structured-output parsing | `b3_structured_output.py` | `tests/test_b3_structured_output.py` | One JSON object; no repair or coercion |
| Semantic schema validation | Caller-supplied Draft 2020-12 schema | Schema-positive and schema-negative parser tests | Caller must identify and supply exact schema artifact |
| Semantic cross-reference validation | `semantic_validation.validate_semantic_record` | Dangling-reference rejection test | Structural consistency, not semantic truth |
| Registry schema and path validation | `invariant_registry.py` | `tests/test_invariant_registry.py` | Registry structure only; no approval of invariant meaning |
| Registry identity | Constrained canonical JSON SHA-256 digest | Deterministic digest test | Integrity identity, not institutional approval or trusted attestation |

## Deliberate design constraints

1. The parser does not extract JSON from surrounding prose, strip Markdown fences, repair malformed output, or silently coerce values.
2. The semantic schema is injected by the caller. The implementation does not select a schema by mutable filename or infer a schema version.
3. The registry validator accepts a caller-supplied schema and registry. It checks Draft 2020-12 schema validity, registry conformance, duplicate invariant identifiers, semantic-path syntax, and finite non-negative numeric tolerances.
4. A valid registry digest identifies the supplied parsed registry under the repository's constrained canonical JSON profile. It does not establish that the registry is approved, complete, scientifically justified, or independently reviewed.
5. A valid semantic record establishes conformance to the supplied structural contract and cross-record reference checks. It does not establish extraction accuracy, equivalence to source text, or correctness against independent ground truth.
6. These components do not perform an Ollama request, define the B3 intervention prompt, select an approved invariant-registry instance, evaluate contextual applicability, create a condition manifest, or authorize research execution.

## Remaining B3 integration prerequisites

- Approve and identify the exact semantic contract and invariant-registry artifacts, including immutable revisions and digests.
- Resolve and document the exact B3 intervention wording through the appropriate protocol process.
- Specify contextual applicability decisions and evidence requirements.
- Integrate the existing Ollama adapter with strict parsing, semantic validation, invariant evaluation, reconciliation, and condition-manifest validation in one synthetic-only end-to-end runner.
- Preserve matched B1/B3 controls and record the intervention separately from the common task instruction.
- Retain the unresolved H1 SF-versus-SL endpoint conflict as a blocker to confirmatory execution.

## Authorization boundary

This note records software implementation and test design only. It does not admit datasets, create ground truth, authorize annotators or participants, access held-out data, run a pilot, or authorize confirmatory experiments. CI success is software verification, not research authorization.

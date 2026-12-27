# RQ1 Semantic Validation and Reconciliation Contract Boundaries

**Status:** Engineering contract documentation  
**Applies to:** Semantic representation schema v0.1.0 and the RQ1 implementation chain  
**Evidence class:** Software-contract documentation; not empirical validation

## 1. Validation layers

LENS uses complementary validation layers. They must not be treated as interchangeable.

| Layer | Responsibility | What it does not establish |
|---|---|---|
| JSON Schema | Structural shape, required fields, primitive types, enumerations, local constraints and declared schema version | Cross-collection uniqueness, all referential integrity, cryptographic authenticity or semantic correctness |
| `validate_semantic_record()` | Record-wide semantic identifier uniqueness, cross-record references and source-span ordering | Validity of every field not explicitly covered by its checks; natural-language equivalence |
| `reconcile_semantic_records()` | Deterministic comparison of identified structured items and classification of observable changes | Arbitrary paraphrase equivalence, complete contradiction detection or human ground truth |
| Governance contracts | Explicit applicability decisions and evidence-bearing findings | Resolution/authenticity of evidence references unless a provenance integration verifies them |

The JSON Schema is therefore a structural gate, not a replacement for semantic validation. Callers should run schema validation and semantic cross-record validation as separate, explicit steps.

## 2. Semantic representation schema

The v0.1.0 representation requires a record identifier and all nine semantic collections: entities, relations, attributes, constraints, events, temporal, modality, polarity and quantities. Collection arrays may be empty. The schema constrains item structure and local value domains.

The schema does not, by itself, enforce uniqueness of identifiers across all nine collections. It also does not resolve references such as relation endpoints, attribute owners, event participants, temporal references, polarity references or modality references. Those checks belong to the semantic validator.

The schema constrains source-span endpoints to non-negative integers. The semantic validator additionally rejects a start position greater than its end position. A schema-valid record can therefore still fail semantic validation.

## 3. Provenance record schema versus cryptographic verification

The semantic provenance record schema checks digest strings against a 64-character lowercase hexadecimal pattern and checks the timestamp format. These are shape and format checks only.

A schema-valid digest string is not proof that the digest was computed from the claimed payload. Signature verification, canonical serialization, chain-link verification, trust lifecycle checks and evidence-bundle integrity require their dedicated cryptographic/provenance verification paths. Do not report JSON Schema success as cryptographic verification.

## 4. Identifier and reference integrity

The semantic validator applies one record-wide identifier namespace across all nine semantic collections. Duplicate declarations are errors, including duplicates that occur in different collections. References are checked against their expected target collections.

The reconciliation engine independently indexes source and target collections and rejects cross-collection duplicate identifiers before comparison. This defensive check prevents callers from bypassing the validator and obtaining a misleading reconciliation result.

## 5. Applicability decisions

- `ALWAYS` resolves to `APPLICABLE`.
- `WHEN_PRESENT` resolves from the canonical semantic-path resolver: a present path is `APPLICABLE`; an absent path is `NOT_APPLICABLE`.
- `CONTEXTUAL` remains `UNKNOWN` until a boolean decision and a non-empty adjudication rationale are both supplied.

The governance `decide_applicability()` function is the shared decision contract. The semantic validator's `evaluate_applicability()` remains the compatibility-facing entry point and returns the same shared status enum. A contextual boolean without rationale must not be treated as adjudicated.

## 6. Reconciliation and governance taxonomies

The deterministic reconciliation engine emits `SemanticChangeType` classifications. The governance layer uses `FindingCategory` for evidence-bearing findings. The explicit `finding_category_for_change()` bridge maps every current reconciliation classification to a governance category, including a distinct category for valid unit conversion and one for unit error.

This mapping is an interoperability contract, not a claim that automated classifications are ground truth. Human adjudication and evidence provenance remain necessary where the research protocol requires them.

## 7. Evidence reference limitation

A `ReconciliationFinding` requires non-empty evidence reference strings. This validates presence and basic type only. It does not resolve references, establish immutability, authenticate an origin, or verify that the referenced material supports the finding. Those guarantees must be supplied by the connected provenance/evidence verification layer and recorded in the experiment evidence.

## 8. Research and reporting boundary

Passing compilation, lint, unit tests, schema validation or semantic contract tests establishes only the corresponding engineering verification claims. It does not establish semantic-preservation performance, confirm any research hypothesis, authorize prospective experiments, or replace the approved statistical analysis plan, dataset eligibility controls, annotation/adjudication protocol, B0–B4 manifests or independent replication.

RQ1 empirical claims require the approved protocol, eligible licensed data, adjudicated ground truth, authorized execution, preserved run evidence and the specified statistical analysis. Historical diagnostic results must remain separately identified from prospective confirmatory evidence.


## 9. RQ1 engineering review snapshot

The stacked RQ1 implementation chain through the membership-constraint extension has exact-head CI evidence for compilation, lint, unit tests, JSON Schema validation and research source-register validation. The latest implementation workflow (#928) reported 306 passing tests and 89% aggregate coverage. This is a software verification result for that tested commit, not an empirical RQ1 result.

| Contract area | Engineering status | Remaining boundary |
|---|---|---|
| Canonical semantic paths and extraction | Implemented and regression-tested | Parser/resolver correctness does not prove extraction completeness or natural-language semantic equivalence |
| Record structure and cross-record integrity | Schema and validator are complementary; record-wide IDs and typed references are checked | Callers must execute both validation layers |
| Reconciliation | Deterministic identified-item comparison and global duplicate-ID guard | Structural comparison only; no general paraphrase or entailment engine |
| Quantity comparison | Built-in conversion table and Decimal-based comparison | Supported units/dimensions are finite; unlisted units remain unverified |
| Constraint contradiction taxonomy | Inverse EQ/NE, LT/GTE, LTE/GT and IN/NOT_IN operators are recognized | CUSTOM and operators without explicit inverse pairs are not inferred |
| Applicability | Shared status type and decision function; contextual booleans require rationale | Rationale text is not itself proof of adjudicator identity or source evidence |
| Finding taxonomy | Explicit mapping from reconciliation change types to governance categories | Evidence reference strings still require external resolution and provenance verification |
| Registry integrity | Supplied-schema validation, path syntax, unique invariant IDs and digest | Registry meaning, endpoint suitability and contextual adjudication require protocol review |
| Provenance record | Schema validates digest formats and metadata shape | Digest recomputation, signature, chain and trust verification require cryptographic verification paths |

## 10. RQ1 closure criteria

RQ1 engineering implementation should not be marked complete solely because CI is green. Before an integration candidate is accepted:

1. An independent reviewer should inspect the complete stacked diff, public API compatibility and test coverage.
2. The approved RQ1 invariant registry and semantic endpoint definitions must be reconciled with the frozen research protocol and SAP.
3. The mapping from automated reconciliation outputs to adjudicated findings must be verified, including evidence-reference resolution.
4. Negative and adversarial coverage must include malformed semantic records, dangling references, duplicate IDs, unsupported units, ambiguous applicability, unsupported/custom constraints and evidence-integrity failures.
5. The exact final integration candidate must pass CI after the complete stack is assembled and reviewed.

Prospective empirical closure remains a separate release decision. It requires licensed eligible data, a frozen annotation/adjudication protocol, ground truth, approved SAP and execution authorization, complete B0–B4 manifests as applicable, security regression coverage for Issue #245, preserved run evidence and an independent replication. Historical diagnostic evidence must not be relabelled as prospective confirmatory validation.

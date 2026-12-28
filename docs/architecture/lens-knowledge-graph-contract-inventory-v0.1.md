# LENS knowledge graph contract inventory v0.1

**Status:** Read-only engineering audit  
**Audit date:** 2026-12-27  
**Repository:** XXJanusXX/semantic-provenance  
**Scope:** Current RQ workstream branch contracts relevant to KGE architecture  
**Method:** Read-only inspection of branch files; no research artifact or code modified by this audit.

## 1. Executive result

The knowledge-graph enhancement should integrate with three existing workstream contract families rather than duplicate them:

- RQ1 owns structured semantic representation and extraction interfaces.
- RQ2 owns canonicalization, hash-linked provenance and Ed25519 signature envelopes.
- RQ3 owns benchmark/dataset contracts and explicit ground-truth separation.

The architecture can be layered over these contracts, but the inspected branches are not yet a single integrated mainline. Cross-branch dependency and packaging differences must be reconciled before graph runtime code imports these modules as one deployable package.

## 2. Read-only branch inventory

| Workstream branch | Inspected files | Observed responsibility | Integration note |
|---|---|---|---|
| research/rq1-semantic-preservation | semantic_provenance.py, semantic_extraction.py, pyproject.toml | Invariant model, semantic evaluation, constrained canonical bytes/digest primitives, structured-field extraction protocol and reference adapter | Semantic representation/extraction contract owner. Packaging declares semantic_provenance and semantic_extraction. |
| research/rq2-cryptographic-provenance | semantic_provenance.py, semantic_extraction.py, semantic_provenance_crypto.py, pyproject.toml | Shared semantic core plus Ed25519 signing/verification and trust status | Reuses the semantic core and adds cryptographic provenance. Packaging includes cryptography and semantic_provenance_crypto. |
| research/rq3-reproducible-evaluation | semantic_provenance.py, semantic_extraction.py, semantic_provenance_crypto.py, benchmark_contract.py, pyproject.toml | Shared semantic and crypto modules plus benchmark cases, dataset manifests and ground-truth labels | Evaluation contract owner. Benchmark contracts explicitly state they do not authorize execution or perform confirmatory statistical analysis. |

## 3. Exact file identity observations

The following inspected blob identifiers were identical across the corresponding workstream branches at audit time:

| File | Blob SHA | Branches |
|---|---|---|
| semantic_provenance.py | 8a2b92c8359828820869ab23a95352ed3c868136 | RQ1, RQ2, RQ3 |
| semantic_extraction.py | aa220a194fc1d41039cc11541ff8bad08db89aa8 | RQ1, RQ2, RQ3 |
| semantic_provenance_crypto.py | c0cc02d363854a2abba8ef9bd58976fc2437ba84 | RQ2, RQ3 |

This is evidence of identical file contents for the inspected paths, not proof that the branches are mergeable or that their complete trees are identical.

## 4. Contract findings relevant to KGE

### RQ1 — semantic representation and extraction

- The extraction module explicitly distinguishes structured-record path extraction from free-text/model inference.
- Extraction results carry adapter identity/version, status, extracted fields and errors.
- The extractor protocol allows future ontology-backed or model-backed adapters without requiring them in the deterministic reference implementation.
- Existing semantic fields and invariants are owned by RQ1; graph projection should consume stable serialized records rather than redefine semantic meaning.

### RQ2 — cryptographic provenance

- The inspected crypto module uses Ed25519 and defines signature status values VALID_TRUSTED, VALID_UNTRUSTED and INVALID.
- The module documentation states that key-to-agent identity trust is external.
- A valid signature is not proof of semantic correctness or research authorization.
- Graph revision signing must reuse this module after contract compatibility review; do not add a separate key store or signature scheme.

### RQ3 — benchmark and ground truth

- BenchmarkCase includes condition, split, source/transformed records, ground-truth labels and metadata.
- Ground-truth labels require an adjudication reference.
- Benchmark contracts explicitly disclaim confirmatory statistical analysis and experiment authorization.
- KG04 may project references to these objects but must not change their status, infer missing labels or make a graph link equivalent to admitted evidence.

## 5. Packaging and integration risk

The inspected pyproject files differ by workstream:
- RQ1 lists semantic_provenance and semantic_extraction as top-level modules and declares no runtime dependency.
- RQ2 adds cryptography and semantic_provenance_crypto.
- RQ3 additionally packages benchmark_contract.

This is an expected stacked-workstream concern, not an instruction to modify packaging now. A graph feature branch must be based on the correct integrated dependency point or use a narrowly specified adapter boundary. Avoid copying modules between branches.

## 6. Recommended ownership for KGE

| KGE capability | Contract owner / dependency | Safe implementation boundary |
|---|---|---|
| KGE-01 Evidence-bearing assertions | RQ3 evidence references + RQ1 semantic records | Add graph-side reference/locator envelope; do not alter ground truth. |
| KGE-02 PROV-O mapping | RQ2 provenance records | Mapping adapter only; preserve source record and digest. |
| KGE-03 Bitemporal assertions | New graph interpretation contract | Additive graph-layer metadata; no mutation of frozen source records. |
| KGE-04 Ontology/constraints | RQ1 semantic schema and invariant registry | Versioned optional profile; no silent reinterpretation of existing fields. |
| KGE-05 Entity resolution | New graph interpretation contract | Reversible candidate/adjudication records; preserve original IDs. |
| KGE-06 Conflict ledger | RQ1/RQ3 assertions and adjudication references | Append-only decisions; no destructive auto-resolution. |
| KGE-07 Query/RDF/SPARQL | Graph adapter | Read-only projection of declared graph profile. |
| KGE-08 Semantic graph diff | Graph revision contract | Compare interpretation revisions; source evidence remains immutable. |
| KGE-09 Citation/answerability | RQ3 evidence references | Check resolution and traceability only, not scientific sufficiency. |
| KGE-10 Execution explainability | RQ2 provenance + RQ3 manifests | Link exact execution/configuration/artifact identifiers. |
| KGE-11/12 Extraction and incremental build | RQ1 extraction protocol | Deterministic adapter and content/configuration-keyed cache. |
| KGE-13/14 Navigation and temporal checks | Graph-layer contracts | Engineering-only visualization and invariant checks. |

## 7. Gates before implementation

1. Reconcile the stacked PR/base topology and confirm the exact merge-base for each workstream.
2. Confirm the authoritative semantic schema and invariant-registry versions to be consumed.
3. Confirm the canonicalization and provenance record API on the intended integrated RQ2 base.
4. Confirm the benchmark manifest/evidence reference fields on the intended RQ3 base.
5. Implement graph revision and evidence-reference adapters on a feature branch without modifying protected research artifacts.
6. Run unit and negative tests on synthetic fixtures only. Any experiment execution requires separate authorization.

## 8. Audit limitations

This inventory is based on the named files and branches inspected. It is not a full-tree audit, CI run, PR mergeability check, security review or empirical evaluation. Branch heads may change after the audit. Re-run the inventory against immutable commit SHAs before implementation begins.

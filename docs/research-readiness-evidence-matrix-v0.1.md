# Research readiness and evidence matrix v0.2 — DRAFT

**Status:** Project-control artifact aligned to the investigator-designated approved LENS DBA proposal. It tracks engineering, dataset, citation, annotation, statistical, authorization and replication evidence. Proposal approval is not dataset admission, SAP approval, institutional ethics determination, or permission to execute a pilot or confirmatory experiment.

**As-of date:** 2026-12-27  
**Research repository:** `XXJanusXX/semantic-provenance`  
**Integration candidate:** PR #11, `research/correctness-hardening-and-research-readiness-20261226` (final sprint additions CI-verified; draft pending promotion to human review). Run #446: 181 tests passed, 89% aggregate coverage, Ruff/compilation/schema/source-register checks passed. PR #12, `feat/knowledge-graph-visualization-v0.1`, is ready for human review and depends on PR #11 integration.

## 1. Status vocabulary

- **COMPLETE — engineering:** an implementation or document exists and has been inspected. This does not imply scientific or institutional approval.
- **DRAFT:** an artifact exists but requires review, decision or approval.
- **PENDING:** required evidence does not yet exist.
- **BLOCKED:** work must not proceed until a named prerequisite is satisfied.
- **NOT STARTED:** no execution evidence exists.

## 2. Research-question traceability

The approved proposal is the controlling research-scope reference. It establishes three RQs, four hypotheses (H1 primary; H2–H4 secondary), B0–B5 conditions, and a principal Dravidian-language evaluation emphasis subject to data quality, licensed resources and annotation feasibility. OpenAlex scholarly metadata is supplementary and cannot alone operationalize the approved language/enterprise transformation scope. See `docs/dissertation-traceability-matrix-v0.1.md` for the full chapter, experiment and gate crosswalk.

| Research question | Required research evidence | Software / document trace | Current status | Closure criterion |
|---|---|---|---|---|
| RQ1 — Semantic preservation | Operational semantic representation, invariant definitions, evaluation rules, sole-researcher initial assessments plus separately established H3 independent-ground-truth validation | `schemas/semantic-representation.schema.json`; `schemas/invariant-registry.schema.json`; `semantic_validation.py`; `semantic_reconciliation.py`; `ollama_adapter.py`; `condition_contract.py`; `docs/implementation/rq1-semantic-contracts-v0.3.md` | Engineering contracts implemented; empirical validity pending | Approved invariant registry and codebook; benchmark with separately established H3 independent-ground-truth basis; approved endpoint and analysis |
| RQ2 — Cryptographic provenance and integrity | Canonicalization, digest/signature verification, provenance continuity and threat-model evidence | `canonicalization.py`; `semantic_provenance_crypto.py`; `trust_store.py`; `provenance_graph.py`; `condition_contract.py`; `docs/implementation/rq2-cryptographic-provenance-v0.1.md` | Core primitives implemented; production trust and empirical evaluation pending | Versioned canonicalization profile; documented trust assumptions; interoperability/security evidence; approved provenance endpoint |
| RQ3 — Reproducible evaluation | Reconstructable dataset, frozen benchmark/protocol/SAP, deterministic run artifacts and independent rerun | `benchmark_contract.py`; `in22_adapter.py`; `condition_contract.py`; `ollama_adapter.py`; `sap_contract.py`; `replication_preflight.py`; `docs/benchmark-design-scientific-metadata-v0.1.md`; `replication/README.md` | Contracts, conditional IN22 normalization/leakage adapter, Ollama transport adapter and B0–B5 matched-manifest validation implemented; local runtime and empirical package pending | Admitted dataset, frozen protocol/SAP, complete environment evidence and independent rerun |

## 3. Hypothesis-to-evidence matrix

| Hypothesis | Role | Required outcome evidence | Current implementation support | Remaining decision / evidence |
|---|---|---|---|---|
| H1 — Explicit semantic governance improves semantic fidelity versus direct transformation baseline | Primary | Predeclared semantic-fidelity endpoint, comparison population, effect estimate and uncertainty | Semantic representation, invariant evaluation and deterministic benchmark runner | Final operational definition, estimand, scale, analysis population, missingness, test and sample-size rationale in approved SAP; no outcome data |
| H2 — Explicit semantic governance reduces reconciliation failure rate | Secondary | Predeclared failure definition, denominator and between-condition comparison | Reconciliation taxonomy and run accounting | Freeze failure definition, denominator, estimand and analysis method; no outcome data |
| H3 — Invariant detection achieves prespecified performance on positive semantic-loss boundary cases | Secondary | Frozen positive-case inventory, sole-researcher initial source-evidence assessment blinded to detector/condition outcomes, independently established H3 ground-truth basis for the eligible population, selected performance measure and uncertainty | Synthetic boundary generator, provisional sole-researcher codebook and reconciliation outputs | Frozen sole-researcher initial-assessment/blinding and label-ledger protocol; separate H3 independent-ground-truth source, authority, eligibility and validation; metric/threshold, confidence interval and sample-size rationale; no empirical evaluation |
| H4 — Cryptographic provenance improves provenance continuity versus condition without those mechanisms | Secondary | Predeclared provenance continuity/verification endpoint and comparison | Canonicalization, signing, trust checks, graph and bundle verification | Operational definition, comparison condition, estimand and analysis method; no empirical comparison |

RQ3 remains methodological and has no separate confirmatory hypothesis. The matrix intentionally does not select tests, thresholds, sample size, effect sizes, alpha allocation or missing-data handling.

## 4. Dataset admission and source-citation gate

| Gate ID | Required evidence | Existing artifact | Status | Must be true before acquisition/admission |
|---|---|---|---|---|
| D-01 | Candidate source and scope identified | Approved LENS DBA proposal; `docs/dataset-eligibility-register-v0.1.md` | DRAFT | IN22-Gen/IN22-Conv identified as primary Dravidian-language candidate (four major Dravidian configurations); update institutional review/access terms and formally admit; enterprise-style synthetic/anonymized scenarios remain a separate supporting layer; OpenAlex supplementary only |
| D-02 | Dated source/licence review | OpenAlex desk review; IN22 dataset cards accessed 2026-12-27 | PARTIAL — source-level only | Re-verify OpenAlex terms; review exact IN22 revision, CC-BY-4.0 conditions and Hugging Face access gate immediately before acquisition |
| D-03 | Scope excludes uncleared full text/abstracts/PDFs | Dataset register; benchmark design; acquisition utility | COMPLETE — design constraint | Verify actual response contains no excluded content |
| D-04 | Institutional privacy/ethics assessment | `docs/ethics-privacy-data-management-assessment-v0.1.md` | PENDING — current screening excludes IN22 | Obtain written institutional determination covering IN22 access conditions, language data processing, storage, annotation and publication |
| D-05 | Storage, retention, access, backup and redistribution decisions | Not yet recorded | PENDING | Approve research workspace and handling plan |
| D-06 | Frozen acquisition query and sampling rationale | Acquisition utility and workflow note | DRAFT | Approve filter, fields, date range, seed and feasibility-sample rationale |
| D-07 | Acquisition record and raw response digest | No acquired records | NOT STARTED | Acquire only after authorization; preserve raw bytes and manifest |
| D-08 | Sample quality and duplicate/missingness inspection | No sample | BLOCKED | Inspect acquired candidate after D-04/D-05 authorization |
| D-09 | Benchmark inclusion/exclusion and leakage policy | Benchmark design draft | DRAFT | Freeze work-level partitioning, deduplication and exclusions |
| D-10 | Independent access/reconstruction | Not tested | PENDING | Demonstrate lawful independent access to the same version |
| C-01 | Central source register and citation schema | `research/source-register.json`; `schemas/research-source-register.schema.json` | COMPLETE — initial candidate register | Add every source actually used; validate citation and metadata against authoritative records |
| C-02 | Record-level source ID and provider identifier | `BenchmarkCase.metadata.source_reference`; `benchmark_contract.py` | COMPLETE — fail-closed construction | Every benchmark case resolves to a registered source and non-empty record ID |
| C-03 | Dataset manifest binds source IDs, record IDs, citations and source-register digest | `benchmark_contract.py`; `schemas/dataset-manifest.schema.json` | COMPLETE — engineering contract | Rebuild/verify against the exact source-register document; no unregistered or non-admitted sources |
| C-04 | Dissertation in-text/reference-list reconciliation | Dissertation citation audit not started | NOT STARTED | Reconcile all cited claims, data, methods, tables and figures against APA 7 references |
| C-05 | Citation/source-register CI validation | JSON schemas; benchmark tests; replication preflight tests; CI | COMPLETE — engineering validation | Re-run CI after changes; validate real admitted source records before dataset release |

**Current dataset decision:** IN22-Gen/IN22-Conv are the primary Dravidian-language benchmark candidates, conditional on institutional review, exact access-term verification, revision pinning and formal admission. The initial candidate language subset is Tamil, Telugu, Kannada and Malayalam. OpenAlex is supplementary only. No records have been downloaded, acquired, admitted, frozen or annotated. The source register is a candidate inventory, not evidence that these sources were used.

## 5. Sole-researcher reference-assessment gate

The principal researcher is the sole initial assessor and reference-label decision-maker. This provides **procedural separation from detector predictions, condition identities and outcome results**, but does not itself satisfy H3's independent-ground-truth requirement. H3 requires a separately established ground-truth basis whose authority, independence, eligible population and validation procedure are specified in the approved proposal and frozen SAP. The proposal does not prescribe exactly two annotators or a third adjudicator. This design remains proposed and subject to the applicable institutional determination and frozen SAP.

| Gate ID | Required evidence | Existing artifact | Status | Closure criterion |
|---|---|---|---|---|
| A-01 | Versioned sole-researcher codebook | `docs/semantic-preservation-annotation-codebook-v0.1.md` | DRAFT | Investigator review, approved version and dated freeze |
| A-02 | Final invariant applicability rules and case unit | Semantic representation and benchmark design | DRAFT | Frozen invariant registry, comparator, applicability and evidence rules |
| A-03 | Sole-assessor role and conflict/positionality statement | Not recorded | PENDING | Record researcher role, domain familiarity, known prior exposure, potential conflicts and mitigation |
| A-04 | Detector/condition blinding and evidence separation | Provisional codebook; benchmark design update branch | DRAFT | Opaque case IDs; detector predictions, model/condition identity and outcome metrics hidden until label ledger frozen |
| A-05 | Frozen case inventory | No inventory | NOT STARTED | Inventory and source-group digests fixed before assessment |
| A-06 | Append-only sole-researcher label ledger | Codebook draft; annotation software | DRAFT | One decision per case/invariant with source/target evidence, rationale, applicability, uncertainty, assessor, timestamp and codebook digest |
| A-07 | Intra-rater repeatability | Provisional repeat-assessment design | PENDING | Predeclared subset and washout interval; exact agreement and label-transition table; describe only as intra-rater repeatability |
| A-08 | Reference-label release and detector join | No empirical label ledger | BLOCKED | Freeze/hash ledger before unblinding; preserve unblinding event, join script and joined-data digest; report UNKNOWN/missing and deviations |

Synthetic oracle outcomes remain a separate label stratum bounded to the encoded generator/operators and invariant outcomes. They may qualify as independent ground truth only for those controlled cases if generated independently of detector outputs and explicitly admitted by the SAP. They do not establish ground truth for source-derived real-world cases. Do not pool them with sole-researcher source-assessed labels; report strata separately and exclude any stratum lacking an eligible independent reference basis from confirmatory H3. No empirical annotation or validation run is authorized by this matrix.


## 6. Statistical Analysis Plan gate

| Gate ID | Required decision/evidence | Existing artifact | Status |
|---|---|---|---|
| S-01 | Primary/secondary endpoints and estimands | Research protocol readiness draft | DRAFT |
| S-02 | Analysis populations and comparison groups | Research protocol readiness draft | PENDING |
| S-03 | Sample-size or precision rationale | Not recorded | PENDING |
| S-04 | Statistical methods, assumptions and diagnostics | Pluggable SAP contract only | PENDING |
| S-05 | Confidence intervals, effect sizes and multiplicity | Adjustment primitives exist | PENDING |
| S-06 | Missing, invalid and non-evaluable outcome handling | Not finalised | PENDING |
| S-07 | Exclusions, sensitivity analyses and deviations | Not finalised | PENDING |
| S-08 | Software/method versions and analysis implementation identifiers | SAP contract supports metadata | PENDING |
| S-09 | Independent approval evidence and approver authority | No approval evidence | BLOCKED |
| S-10 | Frozen SAP digest and timestamp | No frozen SAP | BLOCKED |

The SAP freeze function's approval-reference field is a software gate only. It does not authenticate an approving person or institution. Approval must be independently verified and retained.

## 7. Execution authorization gate

| Gate ID | Required authorization | Status |
|---|---|---|
| E-01 | Approved research protocol under applicable institutional/investigator process | BLOCKED |
| E-02 | Dataset admission and handling approval | BLOCKED |
| E-03 | Approved sole-researcher reference-assessment instrument, blinding procedure and label-ledger controls | BLOCKED |
| E-04 | Frozen SAP and verified approval evidence | BLOCKED |
| E-05 | Explicit authorization for any pilot or confirmatory execution | BLOCKED |
| E-06 | Approved condition manifests, seeds, environment and stopping/failure rules | BLOCKED |

No pilot, confirmatory, LENS or SCI-12 execution is authorized by this matrix. Do not infer authorization from an open PR, passing CI, a frozen software contract or a dataset's public availability.

## 8. Replication and release gate

| Gate ID | Required evidence | Existing artifact | Status |
|---|---|---|---|
| R-01 | Exact dependency lock with versions and SHA-256 hashes | `replication/requirements.in`; preflight checker | BLOCKED — lockfile absent |
| R-02 | Lockfile tracked and clean at exact Git revision | `replication_preflight.py` | Implemented check; no qualifying lockfile |
| R-03 | Immutable container image digest | `replication/Dockerfile` | BLOCKED — digest not recorded |
| R-04 | Dataset and experiment manifest linkage | Contracts and preflight checker | Source-register and record-citation checks implemented; no admitted dataset/run |
| R-05 | Frozen SAP and exact code revision | SAP/preflight contracts | Implemented; no approved frozen SAP |
| R-06 | Independent rerun | No evidence | NOT STARTED |
| R-07 | Replication report and deviations | No report | NOT STARTED |

## 9. Engineering integration and review

- PR #10 is closed as superseded, not merged.
- PR #11 is awaiting promotion from draft after CI run #446; it has not been approved or merged into `main`.
- PR #12 is ready for human technical review; it has not been approved or merged. Integrate only after the PR #11 dependency is resolved.
- The development branch remains separate from `main`; verify its live ahead/behind count before any integration decision.
- CI and local test results are engineering evidence only and must be associated with the exact commit SHA they validate.
- Passing CI is engineering evidence only; independent review and explicit merge approval remain required.

## 10. Immediate next actions

1. Complete human technical review of PR #11; resolve findings before merge.
2. Complete human technical review of PR #12 and resolve its integration dependency on PR #11.
3. Obtain institutional decisions for IN22 access, privacy/ethics, storage, retention and Hugging Face access conditions.
4. Pin the exact IN22 revision and verify CC-BY-4.0 terms, attribution and the account-information access gate before authorized acquisition.
5. Inspect the acquired IN22 language subset and record its eligibility decision before benchmark construction.
6. Retain OpenAlex only as a supplementary source-grounded metadata benchmark, subject to its separate admission gate.
7. Finalise the sole-researcher codebook, blinded reference-assessment workflow, source-authority rules, append-only label ledger and intra-rater repeatability design.
8. Complete the SAP only after the benchmark population, H3 label-source strata, sole-researcher blinding/reference-assessment process, endpoints and missing-outcome rules are sufficiently defined.
9. Obtain explicit execution authorization before any pilot or confirmatory work.
10. Validate source-reference completeness and register integrity against real, independently admitted source records before dataset admission.
11. Reconcile dissertation in-text citations, reference list, tables and figures before submission.
12. Generate the dependency lock and immutable container evidence, then conduct an independent rerun.

**Change control:** Update this matrix only when a traceable artifact, decision, approval or execution record exists. Do not change a status based solely on intention or code availability.

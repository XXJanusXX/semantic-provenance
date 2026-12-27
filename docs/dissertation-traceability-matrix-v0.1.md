# Dissertation Traceability Matrix v0.2 — APPROVED-PROPOSAL ALIGNED

**Status:** Central project-control document aligned to the researcher-designated reviewed LENS DBA research proposal baseline (Turnitin-rendered copy, submitted 2 December 2026). The proposal is the controlling research-scope reference; this matrix does not itself approve the SAP, dataset, ethics position, implementation release, or experiment execution.

**Snapshot date:** 2026-12-27  
**Controlling proposal:** `Updated_LENS_DBA_Research_Proposal_Reviewed.docx` (18-page proposal rendered in the uploaded PDF; 5,410 words).  
**Authoritative public research repository:** `XXJanusXX/semantic-provenance`  
**Current integration candidate:** PR #11, branch `research/correctness-hardening-and-research-readiness-20261226`; draft during final sprint additions, unmerged; latest CI run #446 passed (181 tests, 89% aggregate coverage, Ruff, compilation, all JSON Schemas and source-register validation).  
**Knowledge-graph work:** PR #12, branch `feat/knowledge-graph-visualization-v0.1`; ready for human technical review, unmerged; CI run #323 passed after Ruff import-order correction. It must be integrated only after PR #11's dependency is resolved.

## 1. How to read this matrix

Status labels deliberately separate implementation from research evidence:

- **ENGINEERING — implemented:** code or a software contract exists. It does not establish empirical validity.
- **ENGINEERING — partial:** some components exist; integration, adapter coverage or operational proof remains.
- **DOCUMENT — draft:** a protocol, codebook, plan or chapter artefact exists but is not approved/frozen.
- **NOT EXECUTED:** no experiment execution evidence is recorded.
- **BLOCKED:** a prerequisite prevents the next governed stage.
- **DEFERRED / EXPLORATORY:** outside the current confirmatory core unless formally amended.
- **APPROVED / FROZEN:** use only when a dated approval or immutable frozen artifact is actually recorded.

A green CI run is software evidence, not ethics approval, sole-researcher blinded reference labels, hypothesis support or authorization to run G6.

## 2. Governing research architecture

### 2.1 Public three-RQ / four-hypothesis structure

| Objective | Public research question | Hypotheses | Evidence obligation |
|---|---|---|---|
| RO1 | To what extent do the structured measures of semantic preservation capture the preservation or loss of task-related semantics across different types of AI-driven transformations? | H1 primary; H2 and H3 secondary | Sole-researcher blinded initial invariant-level assessment plus a separately satisfied H3 independent-ground-truth requirement, paired B3/B1 outcomes, reconciliation and loss-detection results |
| RO2 | To what extent do canonicalization, content addressing, and digital signatures enable the verification of semantic transformation workflows? | H4 secondary | B4/B3 provenance-continuity comparison and bounded claims about integrity, traceability and authenticity |
| RO3 | How should reproducible datasets and evaluation protocols be designed to assess and evaluate mechanisms for semantic preservation and provenance? | No separate confirmatory hypothesis | Reconstructable dataset, sole-researcher reference-label authority, frozen protocol/SAP, full accounting and independent reproduction |

### 2.2 Approved-proposal scope and precedence

The investigator has identified the uploaded *Updated LENS DBA Research Proposal Reviewed* as the reviewed proposal. This matrix therefore adopts its three objectives, three research questions, four hypotheses, B0–B5 conditions, DSR methodology and scope boundaries as the controlling architecture. Where an earlier planning document or repository draft conflicts with the proposal, the proposal takes precedence unless a formally approved amendment supersedes it.

The proposal's core question is: **What is the potential for integrating semantic preservation and cryptographic provenance within reproducible frameworks to evaluate the preservation, integrity and traceability of information during transformations?**

The proposal explicitly establishes:
- RO1: measurement of semantic preservation;
- RO2: cryptographic provenance and integrity;
- RO3: reproducible empirical evaluation;
- RQ1–RQ3 and H1–H4, with H1 the sole primary hypothesis;
- B0 direct, B1 Ollama-mediated direct, B2 semantic/ontology-mediated, B3 Ollama + LENS contract/semantic validation, B4 B3 + conventional provenance/integrity, and B5 B4 + DLT (optional/deferred);
- Dravidian languages as a principal evaluation focus, subject to dataset quality, annotation and approved protocol;
- enterprise-style synthetic or appropriately anonymized scenarios as possible supporting empirical material;
- interoperability, agent communication and DLT comparisons as supporting/exploratory unless separately approved.

The proposal's Appendix D says Dravidian languages are the main focus of evaluation. Its methodology section also conditions inclusion on quality and availability of annotated/licensed resources. The operational language/sample plan must therefore be clarified and made feasible before G3 dataset freeze; the matrix does not silently downgrade Dravidian evaluation to an optional side study.

**G1 position:** the approved proposal supplies the governing research architecture. G1 implementation work is now to reconcile repository artefacts, chapter content and the experimental plan to that approved proposal—not to seek a new architecture decision by reverting to a historical six-RQ structure. Retain the approval record/reference in the project evidence register.

## 3. Six-chapter dissertation traceability

Chapter names below follow the current six-chapter DBA structure reflected in the supplied dissertation guidance. Detailed subheadings and required word counts must be reconciled with the institution's latest template.

| Chapter | Purpose and required content | Research traceability | Implementation / experiment evidence | Current position | Closure evidence |
|---|---|---|---|---|---|
| **1 — Introduction** | Context, problem statement, research gap, aim, objectives, RQs, contribution, scope, definitions and chapter map | RO1–RO3; public RQ1–RQ3; H1–H4 | Architecture overview; problem/use-case evidence; RQ/hypothesis crosswalk | Developing; architecture alignment pending | Verified proposal status/approval metadata; final RQ/hypothesis wording; bounded contribution and scope |
| **2 — Literature Review** | Critical synthesis, theoretical foundations, prior art, comparator analysis, research gap, conceptual framework and novelty boundary | RO1–RO3; evidence base for H1–H4 | Literature/source register; comparator matrix; semantic-preservation and provenance prior art | Developing; synthesis and citation closure outstanding | Verified bibliographic metadata/DOIs; full-text appraisal; critical synthesis; defensible novelty boundary; complete APA 7 references |
| **3 — Research Methodology** | Research philosophy/approach/design, DSRM, operational definitions, sampling, data sources, ethics, instrumentation, validity, reliability and SAP | RQ1–RQ3; H1–H4; G1–G5 | LENS DSRM plan; benchmark design; source register; annotation codebook; SAP contracts; ethics/privacy assessment | Partially developed; approval and freeze outstanding | proposal-to-methodology crosswalk; institutional ethics/privacy determination; admitted multilingual/enterprise-relevant benchmark; approved codebook; frozen SAP; condition manifests; explicit G5 authorization |
| **4 — Analysis and Interpretation** | Descriptive statistics, prespecified tests, effect estimates/intervals, hypothesis outcomes, failures, deviations, limitations and interpretation | H1–H4; E0–E6; E7/E8 only if separately authorized | Frozen run manifests; raw outputs; sole-researcher reference labels; reference-assessment records; analysis code; replication evidence | Preliminary only; no confirmatory outcomes | Authorized G6 execution; complete denominators; frozen-SAP analysis; independent reproduction; claim-to-evidence audit |
| **5 — Recommendations** | Recommendations derived from observed findings, practical implications, implementation/governance implications, limitations and conditions of applicability | RQ1–RQ3; results for H1–H4 | E1–E6 findings; cost/latency/operational measures; practitioner evidence only if approved | Preliminary; no empirical basis yet | Recommendations mapped to actual results and uncertainty; no recommendation based solely on software capability or untested assumptions |
| **6 — Conclusion** | Answers to RQs, contribution, theoretical/practical implications, limitations, generalisability boundary and future work | RO1–RO3; H1–H4; DSRM communication | Integrated evidence package; reproducibility release; final thesis crosswalk | Preliminary; dependent on Chapters 4–5 | Each conclusion traceable to evidence; unsupported claims removed; limitations and future work explicitly bounded |

### Chapter completion accounting

The investigator's latest dashboard reports normalized weighted completion of approximately **29.17%**, after correcting the chapter-weight denominator from 100% to 90%. This is retained as a reported planning estimate only. The underlying chapter-level completion inputs and evidence have not been independently re-scored in this matrix. Recalculate only after each chapter has a defined denominator of required sections/claims and an evidence-based completion assessment.

## 4. Research-question and hypothesis traceability

| ID | Question / hypothesis | Required evidence | Code / document trace | Current evidence state | Exit criterion |
|---|---|---|---|---|---|
| RO1 / RQ1 | Semantic preservation | Explicit representation, versioned invariants, sole-researcher initial assessment plus separately established H3 independent-ground-truth evidence and bounded performance evidence | `schemas/semantic-representation.schema.json`; `schemas/invariant-registry.schema.json`; `semantic_validation.py`; `semantic_reconciliation.py`; `docs/implementation/rq1-semantic-contracts-v0.3.md` | Engineering contracts and synthetic tests exist; empirical validity untested | Approved registry/codebook; sole-researcher initial source-evidence assessment; separate H3 independent-ground-truth validation; authorized E1–E3 results |
| H1 | B3 versus B1 semantic fidelity | Paired source-case outcomes, approved endpoint, estimand, effect estimate and uncertainty | RQ1 evaluator; benchmark runner; controlled SAP | **Not tested** | Reconciled primary endpoint (SF versus SL); approved SAP; sole-researcher reference labels; authorized E1; analysis/review |
| H2 | B3 versus B1 reconciliation failure | Frozen failure definition, denominator, paired outcomes and uncertainty | `semantic_reconciliation.py`; benchmark/run contracts | **Not tested** | Approved rubric and SAP; independent paired E2 outcomes |
| H3 | Invariant-level loss detection | Positive-case inventory, independently established ground-truth labels for the eligible held-out population, detector predictions, prespecified metric/threshold and uncertainty; retain sole-researcher initial assessments separately | `synthetic_cases.py`; annotation contracts; validation/reconciliation modules | Synthetic engineering cases only; no frozen held-out reference-assessment workflow | Approved codebook; separately established H3 independent ground truth; frozen detector; authorized E3 |
| RO2 / RQ2 | Cryptographic provenance and integrity | Canonicalization, digest/signature verification, provenance-chain continuity, trust assumptions | `canonicalization.py`; `semantic_provenance_crypto.py`; `trust_store.py`; `provenance_graph.py`; RQ2 implementation note | Core primitives implemented; operational trust/integration and empirical comparison incomplete | Frozen canonical profile; threat/trust assumptions; end-to-end evidence; authorized E4 |
| H4 | B4 versus B3 provenance continuity | Approved continuity endpoint and paired continuity outcomes | Provenance DAG, evidence bundles, signing/verification | Software verification only; **not tested scientifically** | Endpoint/estimand in approved SAP; B3/B4 manifests; authorized E4; analysis/review |
| RO3 / RQ3 | Reproducible empirical evaluation | Admitted dataset, source provenance, independent labels, frozen SAP, reproducible manifests and independent rerun | `benchmark_contract.py`; `in22_adapter.py`; `sap_contract.py`; `replication_preflight.py`; source register; replication package | Contracts, conditional IN22 adapter and scaffold implemented; full empirical package pending | Complete G3–G7 evidence and independent reconstruction/re-run |

**Scientific interpretation rule:** H1–H4 remain untested. Unit tests, integration tests, synthetic cases, cryptographic known-answer checks and CI success are engineering evidence only. No hypothesis may be marked supported, rejected or inconclusive until its prespecified empirical analysis is authorized and completed.

## 5. Experiment portfolio E0–E8

| Experiment | Purpose / RQ link | Main condition or evidence | Current progress | Required next milestone | Gate |
|---|---|---|---|---|---|
| **E0** | Component and integration readiness; supports RQ1–RQ3 | Frozen candidate artifact, schema/edge-case tests, evidence replay, known-answer crypto tests and integration report | Partial engineering validation; CI, IN22 normalization/leakage adapter, Ollama transport adapter and B0–B5 manifest contracts exist; integrated frozen release-candidate evidence is not established | Inventory critical tests, adapters, manifests and defects; produce versioned E0 report | G2 |
| **E1** | Primary semantic-fidelity comparison; RQ1/H1 | Paired B3 vs B1 on same source cases, independently annotated | Not executed; B1 Ollama adapter exists, but B3 orchestration, admitted benchmark and independent labels remain outstanding | Reconcile SF versus SL endpoint; freeze controls, independent labels and SAP | G6 after G1–G5 |
| **E2** | Reconciliation-failure comparison; RQ1/H2 | Paired B3 vs B1 failure outcomes using independent rubric | Not executed; reconciliation software exists | Freeze failure unit, denominator, repair rules and SAP | G6 after G1–G5 |
| **E3** | Invariant-level loss detection; RQ1/H3 | Detector versus independently established ground truth on positive loss cases and relevant controls; sole-researcher initial assessment remains blinded and separately recorded | Synthetic tests and H3 independent-ground-truth manifest contract only; no independent held-out evaluation | Freeze positive-case definition, codebook, sole-researcher initial-assessment ledger, independent H3 ground-truth basis, threshold/metric and analysis population | G4–G6 |
| **E4** | Provenance continuity; RQ2/H4 | B4 vs B3 using approved continuity endpoint; distinguish integrity, traceability and authenticity | Cryptographic primitives and B3/B4 matched-manifest validation exist; no end-to-end empirical verification | Freeze endpoint and condition manifests; verify trust/key assumptions and end-to-end evidence | G6 after G1–G5 |
| **E5** | Multi-stage and boundary evaluation; RQ1/RQ2 supporting | Multi-stage transformations including intermediate loss, apparent endpoint restoration and incorrect-but-intact provenance | Not executed | Define case families, stage-level oracle labels and boundary coverage; initially exploratory unless SAP-approved | G4–G7 |
| **E6** | Reproducibility and practitioner usefulness; RQ3 | Independent reproduction; optional practitioner task/interview component | Reproducibility infrastructure includes IN22 adapter and condition contracts; no admitted dataset, independent rerun or practitioner evaluation | Separate technical rerun from human-participant evaluation; ethics amendment if people recruited | G3–G7 |
| **E7** | Incremental DLT comparison; historical thesis RQ5/H5 | B5 vs B4 | Deferred | Only proceed after explicit scope amendment, working B5, separate approved protocol and resource justification | Separate approval |
| **E8** | Protocol interoperability; historical thesis RQ6 | Direct versus protocol-adapter route | Exploratory/deferred | Define protocol version, adapter and bounded interoperability claims; no confirmatory hypothesis implied | Supporting/exploratory |

The experiment portfolio and its gates are governed by the supplied *LENS DSRM Testing and Experimental Design Plan*. E0 is formative engineering evidence. E1–E4 carry the core H1–H4 evaluation obligations. E5/E6 support boundary and reproducibility/practitioner questions. E7/E8 remain outside the public confirmatory core unless formally amended.

## 6. Condition-to-implementation traceability

| Condition | Intended role | Minimum execution artefact | Current readiness |
|---|---|---|---|
| B0 | Direct transformation reference/diagnostic condition; not automatically a gold standard | Versioned input/output, deterministic configuration, run manifest and validation report | Component-level deterministic code exists; complete governed condition manifest not evidenced |
| B1 | Ollama-mediated direct transformation baseline | Model/version and immutable model digest, prompt/task, schema, runtime, seed/options, outputs, errors and resource use | `ollama_adapter.py` and `condition_contract.py` implemented with mocked tests; local Ollama runtime, immutable model digest and governed execution remain unverified |
| B2 | Semantic/ontology-mediated comparator | Named ontology/version, mapping rules, adapter, failure policy and outputs | Availability/maturity not established; optional comparator |
| B3 | B1 plus LENS contract and semantic validation | Same matched controls as B1 plus contract, validator, repair/retry and human-assistance records | Ollama adapter, semantic contracts/validator and B1/B3 matched-manifest validation exist; end-to-end orchestration and matched condition execution not established |
| B4 | B3 plus conventional provenance/integrity | B3 artefacts plus canonicalization profile, digest/signature, key/trust metadata and provenance verification | Crypto/provenance primitives and B3/B4 manifest matching exist; end-to-end condition execution not established |
| B5 | B4 plus DLT | Ledger/network configuration, contract version, transaction/finality evidence and B4-matched workload | Deferred; outside core confirmatory scope |

B1/B3 comparisons must hold model version, task, input, schema, environment and permitted resources constant where possible. Any extra calls, retries, tokens, latency or human repair in B3 must be measured. If budgets differ, the estimand is the whole governance package, not an isolated validator effect.

## 7. Implementation-module traceability

| Research component | Repository artefacts | Engineering position | Scientific evidence still needed |
|---|---|---|---|
| Semantic representation | `schemas/semantic-representation.schema.json`; `schemas/invariant-registry.schema.json`; `semantic_extraction.py`; `semantic_paths.py` | Versioned contracts and deterministic adapter foundations | Registry/codebook approval; adapter performance against independent labels |
| Ollama transformation | `ollama_adapter.py`; `docs/implementation/ollama-adapter-v0.1.md` | Non-streaming B1 model-call adapter; reusable model-call component for B3 | Live runtime/model-digest verification; B1/B3 orchestration; frozen prompt and environment; authorized execution |
| Semantic validation/reconciliation | `semantic_validation.py`; `semantic_reconciliation.py` | Taxonomy and validation logic implemented in PR #11 candidate | Independent correctness audit; E1–E3 outcomes |
| Canonicalization/content addressing | `canonicalization.py` | Legacy profile plus explicit JCS API and SHA-256 support | Frozen profile in manifests; cross-language/interoperability evidence for evaluated versions |
| Signatures/trust | `semantic_provenance_crypto.py`; `trust_store.py` | Ed25519 and caller-managed in-memory lifecycle primitive | Key-to-identity assumptions; durable trust architecture if claimed; E4 end-to-end verification |
| Provenance graph/evidence | `provenance_graph.py`; evidence bundle code | Hash-linked graph and bundle integrity mechanisms | Continuity endpoint and B4/B3 empirical evidence; avoid equating integrity with truth |
| Annotation/adjudication | `annotation.py`; codebook draft | Agreement and adjudication contracts; synthetic examples | Approved manual, sole-researcher initial blinded reference assessment and ledger; separately established H3 independent-ground-truth basis; no presumption of multi-annotator adjudication |
| Benchmark/dataset | `benchmark_contract.py`; `in22_adapter.py`; `openalex_acquisition.py`; dataset register; source register | Candidate acquisition, IN22 normalization/leakage checks and manifest scaffold | Institutional determination, IN22 dataset admission, inspection, sole-researcher blinded reference assessment, leakage/partition plan and independent access |
| SAP/analysis orchestration | `sap_contract.py` | Contract validation and analysis interfaces | Approved/frozen SAP; selected methods, estimands, thresholds, missingness and multiplicity decisions |
| Condition contracts | `condition_contract.py`; `docs/implementation/condition-contract-v0.1.md` | B0–B5 condition definitions, B1/B3 and B3/B4 matched-control validation, H3 independent-ground-truth requirements | Runtime evidence, approved protocol/SAP, dataset admission, independent annotation and authorization |
| Replication | `replication_preflight.py`; `replication/README.md` | Preflight and environment scaffold | Complete hash-pinned lockfile, immutable image digest, data permissions and independent rerun |
| Knowledge graph | PR #12, branch `feat/knowledge-graph-visualization-v0.1` | Ready for human review; CI run #323 passed; unmerged | Human technical review, schema/security review, provenance alignment and dependency-aware integration |

## 8. DSRM gate traceability

| Gate | DSRM relationship | Required deliverables | Current position | Exit condition |
|---|---|---|---|---|
| **G1 — Scope and authority** | Problem identification, objectives and research architecture | Approved proposal baseline; proposal-to-repository crosswalk; chapter/DSRM alignment; documented precedence | Approved proposal supplied; repository and implementation reconciliation in progress | Approval record indexed; three RQs/four hypotheses/B0–B5 and Dravidian/enterprise scope consistently represented |
| **G2 — Artifact readiness** | Design and development | PR #11 technical review; PR #12 review; integrated CI/test/schema report; B0–B4 capability inventory; E0 report | PR #11 draft candidate; PR #12 draft reported; integration review pending | Approved integration candidate with known limitations and reproducible E0 evidence |
| **G3 — Benchmark and ethics** | Evaluation preparation | Institutional ethics/privacy determination; approved data handling; admitted source/dataset; codebook and annotator plan | Assessment document drafted; institutional determination and dataset admission pending | Signed governance decision, approved workspace/retention and admitted benchmark |
| **G4 — Pilot** | Demonstration/formative evaluation | Development/pilot runs, independent labels where applicable, feasibility, variance and operational-cost report | Not authorized / not executed | Explicit pilot authorization and documented pilot scope; no confirmatory claims |
| **G5 — Freeze and authorization** | Evaluation design lock | Frozen benchmark, SAP, endpoints, hypotheses, condition versions, stop rules and approval references | Not frozen | Dated protocol/SAP approval and explicit named-programme authorization |
| **G6 — Held-out execution** | Formal evaluation | Locked inputs/outputs, independent annotations, manifests, deviations and full denominator | Not authorized / not executed | G1–G5 complete and explicit authorization before start |
| **G7 — Analysis and independent review** | Evaluation and reproducibility | Frozen-SAP analysis, uncertainty, null/negative results, independent reproduction and review | Not started | Reproducibility package and independent review signed off |
| **G8 — Communication** | Communication | Thesis Chapters 4–6, claims/evidence audit, release package | Preliminary only | Supervisor-approved reporting and claims bounded by evaluated population |

**Stop rule:** G6 must not begin until G1–G5 are complete and explicitly authorized. If independent labels, frozen SAP, artifact versions, dataset permissions or approvals are missing, continue only approved engineering, documentation, demonstration or explicitly authorized pilot preparation. Do not treat a draft document or a passing CI workflow as authorization.

## 9. Dataset scope and external-validity boundary

The approved proposal's multilingual/Dravidian and enterprise-transformation scope must govern benchmark selection. OpenAlex may be a bounded supplementary metadata benchmark, but it cannot be treated as the sole empirical dataset or as a proxy for Dravidian-language or enterprise transformation evidence.

| Dimension | IN22 Dravidian-language benchmark candidate | OpenAlex scholarly-metadata benchmark | Enterprise transformation scenario |
|---|---|---|---|
| Primary role | Primary candidate for bounded Tamil, Telugu, Kannada and Malayalam sentence/conversation transformations | Supplementary source-grounded scholarly-metadata benchmark for RQ3 and provenance tooling | Supporting domain/task layer aligned to enterprise-style semantic transformations |
| Data access | Hugging Face dataset cards state CC-BY-4.0; access requires acceptance of conditions and sharing account information; institutional determination and revision pinning pending | Public provider API, subject to institutional determination and terms review | Requires a named data owner, authorization, confidentiality and privacy assessment; synthetic/anonymized cases may be used subject to review |
| Semantic content | Aligned multilingual sentences and conversational turns across general, web, Wikipedia and daily-life domains | Bibliographic fields and relationships; source-record fidelity | Multilingual/Dravidian semantic structures and enterprise-style entities, relations, constraints, events, quantities, policies and workflow semantics |
| Ground truth | Translation alignment is not ground truth for LENS invariants; sole-researcher invariant-level source-evidence assessment under the approved, blinded codebook required | Deterministic expected outcomes for controlled synthetic transformations; separately justified independent H3 reference basis for eligible cases; provider metadata is not ground truth about scholarly truth | Domain-expert rubric and sole-researcher evidence assessment; source/system-of-record authority must be explicit |
| Generalisation | Supports bounded claims for selected language configurations and tested tasks only | Supports only claims about sampled scholarly-metadata transformations | Supports bounded claims about the tested language tasks and enterprise-style domain/tasks only |
| Limitations | Does not cover all Dravidian languages (including Tulu) and does not establish enterprise generalisability | Not representative of all enterprise workflows, languages, domains or transformation risks | Access, representativeness, confidentiality and domain-specific transfer limitations |

**Primary benchmark candidate identified, admission pending:** AI4Bharat IN22-Gen and IN22-Conv provide a plausible multilingual evaluation base with Tamil (`tam_Taml`), Telugu (`tel_Telu`), Kannada (`kan_Knda`) and Malayalam (`mal_Mlym`) configurations. The dataset cards report CC-BY-4.0, but Hugging Face requires acceptance of access conditions and sharing account information. No data has been downloaded. The institutional ethics/privacy/data-management assessment v0.1 currently covers OpenAlex and synthetic fixtures only; it must be updated before IN22 access or annotation. IN22 is a machine-translation evaluation benchmark, not independently source-evidence-based sole-researcher reference labels for LENS invariants; sole-researcher blinded reference assessment is the proposed method; preserve source evidence, decision rationale and label-ledger freeze. Keep all aligned language variants together in partitioning and group IN22-Conv turns by `doc_id`. This initial subset does not cover all Dravidian languages (including Tulu) and does not itself establish enterprise generalisability. OpenAlex remains supplementary only. Enterprise-style synthetic/anonymized cases remain a separate supporting layer subject to institutional review. State clearly which claims each dataset supports.

Do not infer that a scholarly-metadata transformation is equivalent to an enterprise information-exchange transformation. State the transfer argument and its limits.

## 10. Governance, dataset and evidence blockers

| Priority | Dependency | Blocks | Current state | Evidence required |
|---|---|---|---|---|
| P0 | Proposal-to-repository and chapter crosswalk | G1 | Approved proposal supplied; alignment not yet complete | Commit-linked mapping of proposal requirements to chapters, RQs, hypotheses, conditions and artefacts |
| P0 | PR #11 technical review and integration decision | G2 | Draft during final sprint additions; unmerged; latest CI run #446 passed | Human technical review, review-thread resolution and explicit merge authorization |
| P0 | PR #12 knowledge-graph technical review | G2 / additional implementation | Ready for human review; Ruff import defect fixed; CI run #323 passed; unmerged | Human technical review, graph semantics/security review and integration after PR #11 dependency is resolved |
| P0 | Institutional ethics/privacy/data-management determination | G3 | Investigator assessment drafted; institutional decision pending | Written determination, storage/retention/access and transfer decision |
| P1 | Dataset selection and admission | G3–G4 | IN22-Gen/IN22-Conv primary Dravidian-language candidate identified but not admitted; OpenAlex supplementary | Institutional review update, access/terms verification, authorized acquisition, sample inspection, sole-researcher blinded reference-assessment plan and signed admission |
| P1 | Sole-researcher reference assessment and ground-truth controls | G3–G6 | Not established | Sole-assessor role/conflict statement, detector/condition blinding, frozen codebook, source/target evidence, append-only initial-assessment ledger and intra-rater repeatability; separately defined H3 independent-ground-truth source and eligibility |
| P1 | Frozen and approved SAP | G5–G7 | Contract exists; approved/frozen SAP not evidenced | Approved estimands, endpoints, tests, thresholds, sample-size rationale, missingness and multiplicity |
| P1 | B0–B4 adapters and execution manifests | G2–G6 | Partial; actual end-to-end condition capability not evidenced | Condition-by-condition executable inventory, matched controls, versioned manifests and smoke tests |
| P2 | Held-out execution and analysis | G6–G7 | Not authorized/not executed | Explicit authorization, complete case accounting and frozen-SAP outputs |
| P2 | Independent replication | G7 | Pending | Independent operator, environment, lockfile, image digest, data access and rerun report |
| P2 | Evidence-backed recommendations/conclusion | Chapters 5–6 | Preliminary | Results-to-recommendation and results-to-conclusion traceability |

## 11. Progress dashboard baseline

| Area | Baseline status | Next milestone |
|---|---|---|
| Research architecture | Partially reconciled | Approved-proposal-to-repository crosswalk |
| Chapter 1 | Developing | Final RQ/objective/contribution alignment |
| Chapter 2 | Developing | Critical synthesis, full-text appraisal and citation closure |
| Chapter 3 | Partially developed | Approved methodology, ethics decision and frozen SAP |
| Chapter 4 | Preliminary; no confirmatory results | Authorized E1–E6 execution and analysis |
| Chapter 5 | Preliminary | Recommendations derived from findings |
| Chapter 6 | Preliminary | Evidence-bounded synthesis and contribution |
| RQ1 implementation | Integrated engineering candidate | E0 closure and E1–E3 evaluation adapters |
| RQ2 implementation | Integrated engineering candidate | Trust assumptions and E4 continuity evaluation |
| RQ3 implementation | Integrated engineering candidate | Admitted dataset, independent benchmark and replication |
| Knowledge graph | Ready-for-review PR #12; CI passing; not merged | Human technical review and dependency-aware integration |
| Experimental readiness | Incomplete | G1–G5 closure; G6 remains blocked |

The reported normalized weighted chapter completion of 29.17% is carried forward as an **investigator-reported planning estimate**, not independently validated completion. Proposal approval does not increase chapter completion or authorize experiments. It must not be interpreted as experiment readiness or scientific progress.

## 12. Change control and audit protocol

For each subsequent audit:
1. Record audit date, repository branch, commit SHA and PR state.
2. Inspect actual GitHub files, workflow runs, test results, review threads and merge state.
3. Link each claimed implementation to exact paths and commit versions.
4. Link each empirical claim to a case inventory, raw-output manifest, annotation/adjudication record and approved analysis.
5. Record deviations, failures, exclusions, unknowns and missing evidence; never convert absence of evidence into a pass.
6. Update chapter status only against predefined chapter section/claim inventories.
7. Update RQ/H/E/gate statuses only when their closure evidence is present.
8. Preserve prior matrix versions and decision history; do not overwrite approval history.

## 13. Controlling references

- `docs/research/research-objectives.md`
- `docs/research/research-questions.md`
- `docs/research/research-hypotheses.md`
- `docs/research-readiness-evidence-matrix-v0.1.md`
- `docs/benchmark-design-scientific-metadata-v0.1.md`
- `docs/dataset-eligibility-register-v0.1.md`
- `docs/ethics-privacy-data-management-assessment-v0.1.md`
- `docs/implementation/rq1-semantic-contracts-v0.3.md`
- `docs/implementation/rq2-cryptographic-provenance-v0.1.md`
- `docs/implementation/rq3-reproducible-evaluation-v0.1.md`
- Approved *Updated LENS DBA Research Proposal Reviewed* (uploaded Turnitin-rendered copy)
- Supplied `LENS DSRM Testing and Experimental Design Plan(2).md` (subordinate planning document; reconcile any conflicts against the approved proposal)
- Supplied DBA Dissertation Guidelines

**Document control:** v0.2 aligns the traceability baseline to the researcher-designated reviewed proposal baseline. Sole-researcher reference validation is a procedural-independence design, not inter-rater or third-party validation. SAP approval, dataset admission, institutional ethics determination, and experimental authorization remain separate controlled decisions. The proposal's approval does not itself authorize data acquisition, pilot execution or confirmatory G6 execution.


## 14. Sole-researcher validation clarification — 2026-12-27

The principal researcher is the sole initial assessor for RQ1/H3 reference assessment. This provides procedural separation from detector predictions and condition-level outcomes through frozen case inventories, opaque identifiers, blinded source/target review and a separate ledger. It does not itself satisfy H3's independent-ground-truth requirement; that requirement must be met through a separately established basis defined in the approved protocol and frozen SAP. The proposal does not prescribe exactly two annotators or a third adjudicator.

This is not inter-rater agreement, third-party adjudication or independent external replication. Intra-rater repeat assessment is reported only as repeatability. A source-derived label is a sole-researcher, source-assessed reference label and is not independent ground truth. A deterministic synthetic oracle may qualify as independent ground truth only for the controlled cases/operators it defines, subject to SAP approval and separation from detector outputs. The SAP must specify eligible H3 strata and report them separately; any stratum without an eligible independent reference basis is excluded from confirmatory H3.

The detailed procedure is in `docs/rq1-sole-researcher-reference-validation-protocol-v0.1.md` and `docs/semantic-preservation-annotation-codebook-v0.1.md`. The approach remains provisional pending investigator/institutional review, SAP reconciliation and explicit authorization. No data acquisition, annotation, pilot or confirmatory execution is authorized by this clarification.

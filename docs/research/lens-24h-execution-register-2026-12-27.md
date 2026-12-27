# LENS 24-hour execution register — 2026-12-27

**Status:** Active sprint register; not a protocol amendment, ethics determination, SAP approval, or authorization to execute confirmatory research.
**Repository:** XXJanusXX/semantic-provenance
**Sprint branch:** research/lens-24h-execution-20261227
**Baseline:** PR #11 head 21071bb0478c2d88510209b645504b3e699deee7
**PR #12 head:** 1fa6bd2fe04e76cff9705e08f070f6d69a24083f

## Investigator authorization update — 2026-12-27 05:55 SGT

The investigator explicitly stated: **“authorized for execution.”** This is recorded as the investigator's authorization to proceed with the bounded implementation and development-validation work in this sprint. It satisfies only the investigator-authorization declaration component where that component is required.

It does **not** constitute or replace institutional ethics/privacy approval, dataset access permission, dataset admission, independent annotation/adjudication, authenticated institutional gate decisions, an approved/frozen SAP, resolution of the H1 SF-versus-SL endpoint discrepancy, or a separate G5/confirmatory-execution authorization. No approval is inferred from this declaration. Formal pilot, held-out, confirmatory, participant/data-dependent execution and statistical unblinding remain stopped until all applicable independent prerequisites are evidenced.

## 1. Sprint objective

Within 24 hours, complete the maximum technically feasible work across LENS research governance, implementation integration, benchmark readiness, experimental tooling, reproducibility and dissertation traceability. Preserve all institutional, supervisory, dataset-rights, independent-ground-truth, SAP-freeze and confirmatory-execution safeguards.

This register distinguishes engineering completion (code, schemas, adapters, tests, CI and reproducible packaging), research readiness (approved scope, admitted data, independent labels, frozen endpoints/SAP and authorized conditions), and scientific completion (authorized execution, independent analysis/review, replication and evidence-bounded conclusions). These states are not interchangeable.

## 2. Repository baseline verified on 2026-12-27

| Item | Verified state | Evidence |
|---|---|---|
| PR #11 | Open, draft, 66 changed files, 182 commits; no submitted review; mergeable reported true | https://github.com/XXJanusXX/semantic-provenance/pull/11 |
| PR #11 head CI | Successful | Run 52008840210 |
| PR #11 earlier validation | 154 tests reported passing, 89% coverage; successful CI run #291 | https://github.com/XXJanusXX/semantic-provenance/actions/runs/51944822713 |
| PR #11 later validation | Successful CI run #359; current head run #52008840210 successful | https://github.com/XXJanusXX/semantic-provenance/actions/runs/52007614735 |
| PR #12 | Open, not draft, 5 changed files, 10 commits; no submitted review; mergeable reported true | https://github.com/XXJanusXX/semantic-provenance/pull/12 |
| PR #12 original head CI | Successful | Run 52006959500 |
| PR #12 intermediate hardening CI | Successful; 52 tests passed, 91% aggregate coverage, but graph tests were not yet included in pytest | Run 52009356436 |
| PR #12 corrected full CI | Successful; 64 tests passed, 92% aggregate coverage; knowledge_graphs.py 93% coverage | Runs 52009604034 and 52009608455 |
| PR #13 initial sprint register CI | Successful | Run 52009263793 |
| PR #13 updated proposal/gate reconciliation CI | Successful | Run 52009473069 |
| PR #11 authorization-boundary hardening | Successful CI run #514 on commit 43bbb5ef815904216e2dcf2ab7c461e378169d00 | Run 52012295089 |
| Main branch | Unchanged by these PRs; integration requires review and approval | Repository integration policy |

No PR was merged and no human review was recorded in the inspected review endpoints at baseline.

## 3. Scope and architecture controls

### 3.1 Public research architecture

The public repository defines three RQs: RQ1 semantic preservation; RQ2 cryptographic provenance and integrity; RQ3 reproducible empirical evaluation. Its hypothesis hierarchy is one primary hypothesis (H1 semantic fidelity) and three secondary hypotheses (H2 reconciliation failures; H3 loss detection; H4 provenance continuity). RQ3 is methodological and has no separate confirmatory hypothesis.

### 3.2 Proposal-version precedence

The central traceability matrix v0.2 identifies the reviewed November 2026 LENS DBA Research Proposal (Turnitin-rendered copy, submitted 2 December 2026) as the investigator-designated approved and controlling research-scope reference. It defines one overarching principal question, three related research questions and four hypotheses (H1 main; H2–H4 secondary), consistent with the public repository's three-RQ/four-hypothesis structure.

Earlier proposal/chapter materials containing six-RQ/five-H or eight-RQ/four-H structures are legacy drafts under this precedence decision. Do not silently renumber, combine or restore those older structures. G1 is therefore an alignment/traceability closure task: reconcile repository artefacts, chapter content and the experimental plan to the controlling proposal, and index the proposal's approval/reference record in the evidence register. Do not reopen the research architecture absent a formally approved amendment.

### 3.3 Two gate systems must remain distinct

The supplied DSRM programme gates G1–G8 govern scope/authority, artifact readiness, benchmark/ethics, pilot, freeze/authorization, held-out execution, analysis/replication and communication.

The established dissertation governance architecture also has chapter gates (CH1–CH6) and LENS-specific gates LENS-G0–G20, including separate semantic-contract, benchmark/ground-truth, deterministic-validator, pilot, experiment-freeze, statistical-analysis, reproducibility and DLT gates.

Do not collapse these into one numbered sequence. Maintain crosswalks and preserve each gate's own acceptance evidence. DSRM G6 confirmatory execution remains stopped until DSRM G1–G5 are completed and explicitly authorized; corresponding LENS and chapter gates must also be satisfied.

## 4. Priority work register

| ID | Priority | Work package | Current status | Completion evidence / stop condition |
|---|---|---|---|---|
| S01 | P0 | Close proposal-to-repository/chapter/experiment crosswalk | IN PROGRESS — controlling proposal designated | Commit-linked mapping to the investigator-designated approved proposal; index its approval/reference record and preserve exact RQ/H wording |
| S02 | P0 | Technical review PR #11 | READY FOR HUMAN REVIEW | Review code, schemas, benchmark/data claims, security, statistical contracts and tests; CI alone is not approval |
| S03 | P0 | Technical review PR #12 | READY FOR HUMAN REVIEW | Review graph referential integrity, deterministic exports, renderer bounds, packaging and CI |
| S04 | P0 | Dependency-aware PR #12 integration | BLOCKED by PR #11 review/approval | Retarget/rebase onto approved integration base; inspect diff for only intended KG increment; rerun full CI |
| S05 | P0 | Dataset choice and ethics/privacy update | BLOCKED | Current ethics assessment covers bounded OpenAlex metadata and synthetic fixtures only; it explicitly does not cover IN22. Update institutional review before IN22 access/download/processing/annotation |
| S06 | P1 | Benchmark admission | NOT ADMITTED | Rights/access review, exact dataset revision, sample inspection, inclusion/exclusion, leakage controls, storage approval, digest and signed admission |
| S07 | P1 | Independent annotations and ground truth | NOT AVAILABLE | Qualified independent annotators, codebook approval, blind labels, adjudication and agreement evidence |
| S08 | P1 | B0–B4 adapter/manifest inventory | IN PROGRESS | Exact source paths, conformance tests, configuration/version records and capability gaps |
| S09 | P1 | SAP reconciliation and freeze | NOT FROZEN — endpoint mismatch identified | Controlled SAP located; reconcile H1 SF versus SL primary endpoint, methods/multiplicity/missingness, obtain approval and record frozen digest |
| S10 | P1 | Statistical analysis implementation | PARTIAL FRAMEWORK | Implement only methods and endpoints specified by approved frozen SAP; do not select tests or estimands by convenience |
| S11 | P1 | Reproducibility package | PARTIAL | Hash-pinned dependency lock, verified immutable container digest, deterministic adapter controls and independent rerun instructions |
| S12 | P2 | Pilot | NOT AUTHORIZED / NOT READY | G1–G4 prerequisites, separate pilot cases, independent labels, documented feasibility and variance report |
| S13 | P2 | Confirmatory execution | BLOCKED BY STOP RULE | Explicit G5 authorization plus all institutional/data/ground-truth/SAP/manifest prerequisites |
| S14 | P2 | Independent replication and thesis claims | NOT STARTED | Independent operator, environment and reconciled outputs; claims linked to evidence |

## 5. Dataset and validity controls

PR #11 identifies AI4Bharat IN22-Gen/IN22-Conv as the preferred primary Dravidian-language candidate, with OpenAlex supplementary, Crossref secondary and S2ORC deferred. Appendix D of the reviewed November 2026 DBA proposal explicitly states that Dravidian languages are the main focus of evaluation. Its abstract conditions their evaluation on permission under the approved research protocol. The correct reading is therefore that IN22 is a potentially suitable primary-language benchmark candidate within the proposal's main focus, but acquisition and use remain conditional on the required institutional determination, access terms, dataset-quality assessment and independent annotation/adjudication. IN22 is not automatically a scope expansion merely because it is Dravidian.

Appendix E of the proposal states that broad language-family comparisons, interoperability and enterprise-level adoption remain exploratory for the time being. Results from selected IN22 configurations must therefore remain bounded to the tested Dravidian languages, data, tasks and transformations; they do not establish broad cross-family or enterprise-adoption generalizability. OpenAlex may remain supplementary for bounded scholarly-metadata/provenance tooling, but should not displace the Dravidian primary-language focus for semantic-fidelity evaluation without a documented proposal-level rationale.

The current investigator-prepared ethics/privacy assessment covers a bounded OpenAlex scholarly-metadata candidate and synthetic fixtures only; explicitly excludes IN22; requires an institutional update before any IN22 access, download, processing or annotation; and does not itself constitute ethics approval, exemption, legal opinion or acquisition authorization.

IN22 translation alignment is not independent ground truth for LENS semantic invariants, and OpenAlex scholarly metadata does not automatically represent enterprise information-transformation workflows. Independent annotation/adjudication remains necessary. The benchmark must operationalize the proposal's target population and controlled transformation tasks; its population, construct, task, target of inference and transfer limitations must be stated before admission.

## 6. Experiment portfolio status

| Experiment | Technical readiness target | Scientific status at baseline |
|---|---|---|
| E0 | Component/integration test report on frozen candidate | Partial engineering validation; PR CI success is not full E0 closure |
| E1 | Paired B3/B1 runner, case accounting and endpoint adapter | Not executed |
| E2 | Reconciliation failure taxonomy and paired comparison adapter | Not executed |
| E3 | Detector evaluation against independent oracle labels | This repository contains synthetic boundary tests. Separate historical SCI-10 v0.2 records report bounded fixture agreement (26/26 in the project baseline); this is not external human adjudication or a new independent held-out H3 evaluation |
| E4 | Provenance continuity capture and B4/B3 comparison | Software verification only; no empirical comparison |
| E5 | Multi-stage/boundary runner and case grouping | Not executed |
| E6 | Reproducibility package and practitioner-evaluation readiness | Infrastructure partial; independent replication/practitioner evidence pending |
| E7 | DLT incremental comparison | Deferred unless separately approved |
| E8 | Protocol interoperability | Exploratory/deferred unless separately approved |

All H1–H4 remain untested under the current confirmatory programme at this baseline. Historical SCI-10 fixture results are bounded prior engineering/evaluation evidence and must not be silently promoted into confirmatory support for H1–H4. Do not infer support from CI, synthetic fixtures, graph projections, or cryptographic unit tests.

## 7. B0–B5 adapter and orchestration inventory

This inventory is based on source inspection of the PR #11 integration candidate. A manifest validator is not an execution adapter, and reusable primitives are not an end-to-end condition implementation.

| Condition | Intended treatment | Existing implementation | Gap / readiness |
|---|---|---|---|
| B0 | Direct/deterministic reference condition | No dedicated B0 execution adapter or runner identified in PR #11 | NOT IMPLEMENTED as a reproducible condition; the direct transformation semantics and output contract must be specified before implementation |
| B1 | Ollama-mediated direct transformation | ollama_adapter.py provides one non-streaming /api/chat call, explicit generation options, request/response/output digests, no retries/fallbacks and injectable transport | ADAPTER IMPLEMENTED; local model/runtime identity, immutable model digest, prompt freeze and end-to-end run manifest still required |
| B2 | Semantic/ontology-mediated comparator | condition_contract.py validates ontology ID/version, mapping-rule digest and adapter identity fields | CONTRACT ONLY; no ontology, mapping rules or executable adapter selected |
| B3 | B1 plus LENS semantic contract, invariant validation and reconciliation | semantic representation schemas, semantic_extraction.py, semantic_paths.py, semantic_validation.py, semantic_reconciliation.py and B1 Ollama adapter | PRIMITIVES IMPLEMENTED; end-to-end B3 orchestration, isolated inputs and complete run evidence remain outstanding |
| B4 | B3 plus conventional cryptographic integrity/provenance | canonicalization.py, semantic_provenance.py, semantic_provenance_crypto.py, trust_store.py and provenance_graph.py | PRIMITIVES IMPLEMENTED; end-to-end B4 wrapper, key-identity authority, trust-store admission and condition-level continuity evidence remain outstanding |
| B5 | B4 plus DLT | No core DLT execution implementation in this PR set | DEFERRED / OPTIONAL; do not promote into core confirmatory scope without separate approval |

### Required engineering sequence

1. Specify B0's actual direct transformation semantics and deterministic reference behavior; do not infer it from B1.
2. Freeze the B1 model/runtime/prompt identity and capture actual local execution metadata.
3. Select B2 ontology and mapping authority only if B2 remains in the approved design; otherwise record it as diagnostic/unimplemented.
4. Implement B3 orchestration using the same B1 model/input/task controls, with explicit LENS intervention and no access to ground truth.
5. Implement B4 orchestration with signed provenance, key identity/trust evidence and tamper tests.
6. Add one condition-level integration test per implemented condition, while keeping all such tests synthetic until the required gates are authorized.
7. Keep B5 outside the core release unless the DLT extension is separately activated under its own gate and scope.

## 8. Historical SCI-10 / SCI-12 evidence reconciliation

The wider LENS project has prior evidence and governance artifacts outside the current semantic-provenance repository. They must be retained in the dissertation evidence lineage rather than erased, but they must not be conflated with the new repository's implementation or with confirmatory H1–H4 results.

### 8.1 SCI-10 v0.2

- Existing project records designate SCI-10 v0.2 as eligible bounded benchmark authority for SCI-12, with a frozen benchmark/semantic-truth version.
- The project baseline reports 26 cases (13 pilot, 7 expansion and 6 held-out) and 26/26 detector/ground-truth agreements. Before this result is used in a thesis claim, link the exact source-repository commit, benchmark JSON, result JSON, reconciliation audit and digests.
- The authority is explicitly bounded. It does not imply generalization beyond its declared benchmark domain.
- Historical limitations remain: balanced benchmark promotion, the earlier 39-case target, external human independent review, closure-level contamination/leakage audit, and prospective held-out transformation and representation families.
- Computational independence from the detector is not equivalent to external human independent adjudication.

### 8.2 SCI-12

- The historical SCI-12 benchmark-authority artifact marks SCI-10 v0.2 eligible as bounded authority, subject to the remaining freeze-readiness requirements.
- The controlled LENS SAP v0.1 is recorded as DRAFT / NOT FROZEN. A proposed amendment is also explicitly NOT APPROVED / NOT FROZEN.
- Endpoint mismatch requiring resolution: the public condition mapping hard-codes H1 endpoint SF, while the historical SAP draft identifies SL as the primary outcome and SF/RTE as secondary. Do not freeze either endpoint until the controlling SAP is approved and reconciled.
- The SCI-12 preflight reconciliation records GOVERNANCE_BLOCKED while the SAP is not frozen; actual B0–B4 manifests, adapter/input-isolation evidence, applicable gate decisions and authenticated institutional approvals remain outstanding.
- The investigator's explicit authorization declaration is recorded above; it does not remove any other stop condition.
- Therefore no formal SCI-12 comparative execution is authorized by the existence of the benchmark, schema, condition definitions, code or investigator declaration alone. Do not execute formal B0 or later conditions until the controlling SAP and all applicable gates are satisfied.

### 8.3 LENS-specific and dissertation gate status

The established master dissertation architecture retains LENS-G0–G20 and separate CH1–CH6 gates. Its recorded baseline identifies G0/G1 as locked; G2–G11 and G14–G19 as open; and G12/G13/G20 as activated evidence paths that remain open and require their own evidence. G12 (LLM-judge secondary validation) and G13 (human adjudication) are strengthening evidence paths, not substitutes for deterministic ground truth. G20 is a bounded DLT transaction-integrity extension; its activation does not make B5 a mandatory primary condition or justify a semantic-correctness claim from ledger integrity.

The DSRM G1–G8 programme gates remain a separate sequence. A crosswalk must map them to, but must not overwrite, the chapter and LENS-specific gates.

### 8.4 Required reconciliation action

Add the SCI-10/SCI-12 immutable evidence references and the latest gate-register/master-architecture precedence decision to the central traceability matrix. Until this is done, classify historical results as bounded prior evidence, SCI-12 as governance-blocked, and current PR #11/#12 as engineering candidates only.

## 9. 24-hour delivery acceptance

### Engineering release candidate
- PR #11 review issues resolved or explicitly documented.
- PR #12 reviewed and integrated only through the approved dependency sequence.
- Full suite, lint, schemas and packaging checks pass on the integrated candidate.
- B0–B4 adapter/manifest capability matrix is evidence-linked.
- E0–E8 technical readiness matrix is evidence-linked.
- Benchmark/source-register and replication preflight fail closed on missing approvals, unadmitted data, stale digests and incomplete dependencies.
- SAP tooling rejects draft/unapproved plans and runs only externally approved frozen plans.
- No private data, credentials or gated dataset files are committed.

### Research governance release
- Complete the proposal-to-repository/chapter/experiment crosswalk and index the controlling proposal approval/reference; G1 remains open only for this alignment evidence.
- Institutional ethics/privacy/data-management determination requested; if unavailable, G3 remains blocked.
- Dataset admission and independent annotation status recorded truthfully.
- SAP freeze and explicit G5 authorization recorded only if actual approval exists.
- Confirmatory execution remains disabled otherwise.

### Dissertation release
- Chapters 1–3 aligned to the approved architecture, with open decisions clearly marked.
- Chapter 4 separates engineering verification, demonstration, pilot and confirmatory results.
- Chapters 5–6 contain no invented empirical conclusions; unresolved claims remain placeholders or limitations.
- Claim-to-evidence register links every empirical statement to an authorized run and approved analysis.

## 10. Evidence and decision log

| Date | Event | Evidence |
|---|---|---|
| 2026-12-27 | PR #11 head metadata, changed-file inventory, reviews and CI inspected | PR #11; head SHA 21071bb0478c2d88510209b645504b3e699deee7; CI run 52008840210; no submitted reviews |
| 2026-12-27 | PR #12 metadata, changed-file inventory, reviews and CI inspected | PR #12; head SHA 1fa6bd2fe04e76cff9705e08f070f6d69a24083f; CI run 52006959500; no submitted reviews |
| 2026-12-27 | Research-plan and institutional-screening limitations reconciled | LENS DSRM Testing and Experimental Design Plan(2).md; PR #11 ethics assessment and dataset eligibility register |
| 2026-12-27 | Updated November 2026 DBA proposal inspected; public 3-RQ/4-H structure aligns; Dravidian extension is conditional on approved protocol | Updated_LENS_DBA_Research_Proposal_Reviewed, November 2026, pp. 1–4 |
| 2026-12-27 | PR #11 scope and execution-gate review comments submitted | Review comment IDs 6517088870 and 6517101482 |
| 2026-12-27 | PR #11 H1 endpoint mismatch (public SF vs SAP-draft SL primary outcome) reported for resolution | Review comment ID 6517112959 |
| 2026-12-27 | Corrected Dravidian scope interpretation after inspecting proposal Appendix D/E: Dravidian is the main evaluation focus; IN22 remains blocked by ethics/access/admission | Review comment ID 6517120282 |
| 2026-12-27 | PR #12 graph duplicate/reference validation hardened; CI omission discovered and corrected; final runs passed 64 tests at 92% aggregate coverage and 93% graph-module coverage | Head commit 28f4bdd688814a4a686a256a49e96f265bbe37c2; runs 52009604034 and 52009608455 |
| 2026-12-27 | PR #13 execution register created and historical SCI-10/SCI-12 context reconciled | Head commit 93a61732424951844f2e535c48ca2d37cf8f83a8; run 52009263793 successful |
| 2026-12-27 | PR #13 updated to reflect reviewed November 2026 proposal and conditional Dravidian scope; CI passed | Head commit c13027dfb4fbdbdee0f2f449d7781d2715f52d92; run 52009473069 successful |
| 2026-12-27 | PR #12 code review findings addressed; latest complete KG CI passed | PR #12 head 28f4bdd688814a4a686a256a49e96f265bbe37c2; 64 tests / 92% aggregate coverage |
| 2026-12-27 | PR #11 authorization-boundary and regression-test hardening CI passed | Commit 43bbb5ef815904216e2dcf2ab7c461e378169d00; workflow run 52012295089 (run #514) |
| 2026-12-27 05:55 SGT | Investigator explicitly authorized proceeding with execution; recorded as implementation/development-validation authorization only | User declaration in project conversation; institutional approvals, dataset admission, SAP freeze and G5 authorization remain separate and unverified |\n| 2026-12-27 | Proposal-verbatim DSRM lifecycle traceability artifact created from the controlling reviewed proposal | `docs/research/lens-dsrm-proposal-phase-traceability-v0.1.md`; commit `aa18e4bd3e7aaa943355b8bc25838dcbab969388`; exact nine-phase table and M1–M9 transcribed; status assessments remain evidence-bounded |

## 11. Release decision

**Current decision: DEVELOPMENT / INTEGRATION CANDIDATE ONLY.**

The investigator's execution authorization is recorded for bounded implementation and development validation. It does not authorize dataset acquisition, participant recruitment, pilot, confirmatory execution, statistical unblinding or public scientific claims. Each such action requires its own documented approval and gate evidence.

**24-hour target:** deliver an integrated, CI-verified engineering release candidate and a complete, auditable map of any remaining externally controlled research dependencies. If external decisions or independent human work do not occur within the window, report those gates as blocked rather than claiming total research completion.

## 12. Methodological control — DSRM is the approved methodology

The investigator has expressly reaffirmed that Design Science Research Methodology (DSRM) is the approved overarching research methodology specified in the proposal. All programme planning, artifact development, demonstration, evaluation, evidence capture, iteration and communication must therefore be organized and reported strictly under the proposal's DSRM structure. Do not substitute an alternative methodology, relabel the work as a different research design, or treat implementation activity as a substitute for a DSRM phase deliverable.

Operational rules:

1. The proposal's DSRM phases and DSRM programme gates G1–G8 are the controlling methodology-level sequence for this programme. Preserve the proposal's exact phase names, ordering, definitions and acceptance criteria in the authoritative crosswalk; do not invent or rename phases.
2. Every work package, commit, artifact, demonstration, evaluation, finding and thesis claim must map to its relevant DSRM phase/gate, with explicit inputs, outputs, evidence, acceptance status and unresolved dependencies.
3. DSRM gate completion requires the evidence specified by that gate. A code commit, passing CI, manifest digest, synthetic fixture, investigator declaration or self-authored checklist cannot independently satisfy institutional approval, independent review, dataset admission, SAP freeze or other externally controlled criteria.
4. DSRM G1–G8 remain distinct from CH1–CH6 dissertation chapter gates and LENS-G0–G20 technical/governance gates. Maintain a crosswalk between the systems; do not collapse, renumber, or allow one system's completion to imply another's.
5. The DSRM sequence governs the research lifecycle. Engineering tasks may proceed in parallel only where they do not bypass a DSRM prerequisite or contaminate later evaluation (for example, synthetic development tests, adapter engineering, documentation and reproducibility tooling).
6. Demonstration, pilot, evaluation and confirmatory execution must be classified using the proposal's DSRM definitions. Do not describe development tests as formal evaluation or claim scientific validation from engineering verification.
7. If a DSRM phase/gate is blocked by an external decision or missing independent evidence, record the blocker and continue only with work permitted before that gate. Never infer approval or phase completion from schedule pressure.

**Immediate control action:** establish a proposal-verbatim DSRM phase/gate crosswalk and make it the parent index for the sprint register, experiment portfolio, B0–B5 implementation, chapter traceability and evidence ledger. The exact proposal wording must be transcribed from the controlling proposal before phase labels or acceptance criteria are embedded in code or governance schemas. The first controlled crosswalk is now committed at [`docs/research/lens-dsrm-proposal-phase-traceability-v0.1.md`](lens-dsrm-proposal-phase-traceability-v0.1.md). It records the proposal's nine numbered phases, exact work-package labels and primary deliverable labels, four named stages, M1–M9 milestones, current evidence-based status, and separate gate namespaces. The stage-to-phase grouping is explicitly marked as an operational crosswalk, not a verbatim proposal assignment.


## 13. DSRM execution crosswalk — experiments, conditions, PRs and chapters

The next-level many-to-many mapping is committed at [`docs/research/lens-dsrm-experiment-condition-pr-chapter-crosswalk-v0.1.md`](lens-dsrm-experiment-condition-pr-chapter-crosswalk-v0.1.md), commit `15e2924efd83a6cad947e83710720e7ffb32fb8f`. It maps E0–E8, B0–B5, PR #11–#13 and provisional CH1–CH6 content alignment to the proposal's nine phases, with current statuses, closure evidence and stop conditions. Chapter titles/acceptance criteria are explicitly provisional pending reconciliation against the authoritative chapter plan. The crosswalk preserves DSRM G1–G8, CH1–CH6 and LENS-G0–G20 as separate systems. It does not authorize dataset work, pilot, confirmatory execution or unblinding.

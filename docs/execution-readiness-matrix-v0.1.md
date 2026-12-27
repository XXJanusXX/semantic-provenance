# LENS Execution Readiness Matrix v0.1 — DRAFT

**As-of:** 2026-12-27  
**Repository:** `XXJanusXX/semantic-provenance`  
**Parent baseline:** `research/correctness-hardening-and-research-readiness-20261226` at `a3a991b66152f70a1f6e66ed7aded941aaa18daf`  
**Purpose:** Consolidate the execution dependencies for RQ1–RQ3, H1–H4, B0–B4, DSRM progression, empirical data, analysis and replication.

**Control status:** This is a project-control and traceability artifact. It does not amend the approved proposal, research questions, hypotheses, SAP, metrics, conditions, ground-truth policy, or authorization rules. It does not authorize data acquisition, annotation, pilot, held-out, confirmatory or replication execution.

## 1. Interpretation and status rules

This matrix separates engineering readiness from scientific readiness. A green engineering check never substitutes for a scientific decision or authorization.

| Status | Meaning |
|---|---|
| COMPLETE — engineering | Code or documentation exists and its stated engineering checks passed. |
| PARTIAL | Some components exist; end-to-end acceptance evidence is missing. |
| DRAFT / DECISION REQUIRED | A proposed artifact or decision exists but has not been approved/frozen. |
| PENDING | Required evidence or activity has not yet been produced. |
| BLOCKED | The named dependent activity must not proceed until the prerequisite is satisfied. |
| CONDITIONAL | Applies only if the data, participants, institution, jurisdiction, or source terms trigger it. |
| NOT REQUIRED BY DEFAULT | Must not be imposed as a blanket gate; reassess if scope or applicable rules change. |

## 2. Execution summary

| Workstream | Current position | Blocks |
|---|---|---|
| Core software correctness | PARTIAL / advancing; PR #11 and stacked PR #30 have exact-head CI passes but remain open and unmerged | Independent technical review and controlled integration |
| RQ1 semantic contracts | PARTIAL; WP1 PR #36 exact-head CI passed | Approved invariant applicability, source-grounded benchmark and independent reference labels |
| RQ2 provenance | PARTIAL; WP1 PR #37 exact-head CI passed | End-to-end trust/key identity model and source-grounded integrity evaluation |
| RQ3 reproducibility | PARTIAL; WP1 PR #38 exact-head CI passed | Admitted dataset, frozen protocol/SAP, full manifests, environment freeze and independent rerun |
| Protocol/SAP | DRAFT / DECISION REQUIRED | Final endpoint/estimand and analysis decisions with documented approval |
| Dataset | Candidate assessment only; no empirical records acquired/admitted | Source-specific access/use review, eligibility, sampling, quality and leakage assessment |
| Ground truth | BLOCKED for empirical claims | Approved codebook, annotator qualification, independent labels, adjudication |
| Conditions B0–B4 | PARTIAL; B1/B3/B4 helpers exist, not all end-to-end executable | B0/B2 design decisions; B3 orchestration; B4 signer authentication; matched condition manifests |
| Pilot/confirmatory execution | NOT AUTHORIZED | Applicable DSRM/protocol prerequisites, frozen SAP, eligible dataset, ground truth and explicit execution authorization |
| Independent replication | NOT STARTED | Immutable environment, frozen inputs/manifests and independent operator |

## 3. RQ and hypothesis execution matrix

| RQ / hypothesis | Experimental comparison or evaluation | Engineering assets | Empirical evidence still required | Readiness |
|---|---|---|---|---|
| RQ1 / H1 primary | B3 versus B1; semantic-fidelity endpoint | `semantic_paths.py`, `semantic_validation.py`, `semantic_reconciliation.py`, `condition_contract.py`; RQ1 WP1 PR #36 | Final approved endpoint/estimand; approved invariant catalogue and applicability rules; source-grounded paired cases; independent annotations/adjudication; authorized outcomes | BLOCKED — protocol and empirical inputs |
| RQ1 / H2 secondary | B3 versus B1; reconciliation-failure endpoint | Reconciliation and condition-contract components | Frozen failure definition/denominator; matched runs; eligible cases; approved analysis and outcome data | BLOCKED — protocol and empirical inputs |
| RQ1 / H3 secondary | Detector versus independent ground truth on positive semantic-loss boundary cases | Synthetic boundary fixtures, annotation contract and detector/reconciliation components | Frozen positive-case definition and performance criterion; independent ground truth; eligible case inventory; approved analysis | BLOCKED — ground truth and SAP |
| RQ2 / H4 secondary | B4 versus B3; provenance-continuity endpoint | `canonicalization.py`, `semantic_provenance_crypto.py`, `trust_store.py`, `provenance_graph.py`; RQ2 WP1 PR #37 | Frozen endpoint and trust assumptions; authenticated signer/key identity for claims requiring authenticity; source-grounded matched runs; approved analysis | BLOCKED — protocol and empirical validation |
| RQ3 | Reproducibility criteria; no separate confirmatory hypothesis | Dataset/experiment contracts, `replication_preflight.py`, RQ3 WP1 PR #38 | Eligible reconstructable dataset, frozen protocol/SAP, complete execution records, immutable environment and independent rerun | PARTIAL infrastructure; empirical reproduction pending |

**Endpoint reconciliation note:** The public hypothesis record states H1 as Semantic Fidelity (SF), and the protocol maps B3 versus B1 on SF. A separate readiness record reports an SF-versus-SL discrepancy requiring reconciliation. Do not silently substitute Semantic Loss (SL), change the estimand, or mark this closed until the controlling approved proposal and SAP are reconciled in a traceable decision. H1 remains the sole primary hypothesis; H2–H4 remain secondary.

## 4. Condition readiness matrix

| Condition | Intended role | Existing implementation/evidence | Missing acceptance evidence | Status |
|---|---|---|---|---|
| B0 | Direct transformation reference/diagnostic | Proposal/protocol definition only | Operational adapter/runner semantics, input/output capture, failure accounting and manifest contract. Do not assume deterministic behavior. | BLOCKED — design decision and implementation |
| B1 | Ollama-mediated direct baseline for H1/H2 | `ollama_adapter.py`, `ollama_model_identity.py`, `ollama_condition_manifest.py`; synthetic/mocked tests | Local runtime verification, immutable model artifact identity, full run capture and matched-pair validation on eligible inputs | PARTIAL |
| B2 | Semantic/ontological diagnostic comparator | Proposal/protocol definition only | Identify authoritative ontology, version/licence, mapping policy, adapter, provenance and bounded evaluation scope; do not invent ontology authority | BLOCKED — design decision and implementation |
| B3 | Ollama plus LENS contract/semantic validation | Semantic contracts, `condition_contract.py`, `b3_model_pipeline.py`, synthetic development harness | End-to-end orchestration from model call through validation/reconciliation; matched B1/B3 manifest validation; failure and retry accounting; approved contract version | PARTIAL |
| B4 | B3 plus conventional integrity/provenance; H4 comparator | Crypto/provenance components, trust store, `b4_synthetic_provenance.py`, `b4_condition_manifest.py` | End-to-end signed provenance, authenticated key identity/trust-root governance, lifecycle/revocation policy and matched B3/B4 runs | PARTIAL; synthetic integrity only |
| B5 | B4 plus DLT | Deferred by approved design | No core-path work required unless scope is formally revised | DEFERRED / NOT A CORE EXECUTION BLOCKER |

B0–B4 manifests are execution artifacts, not approvals. Synthetic manifest fixtures can validate schema and tooling but cannot be counted as empirical runs.

## 5. Dataset, access and evidence admission

| Dependency | Required closure evidence | Current status | Dependency classification |
|---|---|---|---|
| Candidate selection | Map source fields and case units to RQ1–RQ3 and approved proposal scope | IN22-Gen/IN22-Conv preferred Dravidian-language candidates; OpenAlex supplementary; Crossref secondary; no records acquired | Required |
| Source access and terms | Verify source-specific access conditions, licence, attribution, research use, modification, publication and redistribution terms | Source-level review exists; exact revision/access conditions require acquisition-time verification | Required |
| Privacy/ethics determination | Determine whether selected records, processing, annotators, participants or institutional resources trigger review/approval | Existing assessment does not cover IN22; no current determination for that candidate | CONDITIONAL — not a universal institutional-review gate |
| Storage/handling | Document data minimisation, access controls, storage location, retention/deletion obligations, backup and permitted sharing | Pending | Required where applicable to the selected data and terms |
| Revision and acquisition provenance | Exact source revision/query, timestamp, fields, retrieval process, raw-object digest and acquisition manifest | No empirical acquisition performed | Required before empirical use |
| Dataset quality/eligibility | Coverage, missingness, duplicates, language/configuration quality, representativeness, suitability and limitations | Pending sample inspection | Required |
| Leakage and partitioning | Source-level deduplication; aligned variants grouped; IN22-Conv turns grouped by `doc_id`; frozen partition inventory | Adapter checks exist; real inventory absent | Required |
| Evidence admission | Explicit recorded decision against frozen eligibility criteria; source references and manifest verified | No empirical dataset admitted | Required before analysis |
| Independent access | Demonstrate a reviewer can lawfully reconstruct/access the same source revision, subject to access terms | Not tested | Required for the planned reproducibility claim |

### Institutional review is conditional

Institutional review is **not a universal prerequisite** for every dataset or every engineering task. It becomes a prerequisite only where applicable institutional policy, law, participant involvement, identifiable/private data, institutional resources, contractual terms or source-specific access conditions require it. A public or openly licensed dataset is not automatically exempt from every obligation, but absence of an institutional determination must not be used as a blanket blocker without identifying the applicable trigger.

For IN22 specifically, resolve the actual Hugging Face access conditions, dataset terms, privacy/data handling implications and any applicable institutional requirement. Do not presume that institutional ethics approval is necessarily required; record the applicability determination and its basis. The dataset still requires source eligibility, licence/access compliance, quality review, provenance, leakage controls and an admission decision.

Dataset admission is a research-governance decision. It is not synonymous with institutional ethics approval or legal permission.

## 6. Annotation and ground-truth readiness

| Item | Required evidence | Current position | Blocks |
|---|---|---|---|
| Codebook | Approved version, invariant applicability, case unit, label definitions, examples and indeterminate/not-applicable handling | v0.1 draft | Empirical annotation |
| Annotator qualification | Documented competence, instructions and conflict-of-interest handling | Not recorded | Independent annotation |
| Independent labels | Two distinct annotators, blinded to each other's labels, inventory and codebook version pinned | No empirical labels | Ground truth |
| Adjudication | Third-person adjudicator, reasoned decisions, retained original votes and disagreements | Procedure draft; no adjudication data | Ground-truth release |
| Agreement | Approved agreement statistic/reporting and missing/prevalence handling | Cohen's kappa implementation exists; policy and real data absent | Agreement reporting |
| Ground-truth package | Immutable inventory, original votes, adjudications, evidence references, provenance and digests | No empirical ground truth | H3 and semantic-fidelity claims |

Synthetic fixture labels remain engineering-only and cannot be promoted to independent ground truth.

## 7. SAP and analysis readiness

| Item | Required decision/evidence | Current position |
|---|---|---|
| H1 | Reconcile SF endpoint/estimand with approved proposal and SAP | DECISION REQUIRED |
| H2 | Freeze failure definition, denominator and estimand | PENDING |
| H3 | Freeze positive-case definition, metric, threshold and precision rationale | PENDING |
| H4 | Freeze provenance-continuity definition and B4/B3 estimand | PENDING |
| Analysis populations | Define eligible, paired, excluded, missing and non-evaluable cases | PENDING |
| Sample size/precision | Document defensible rationale appropriate to design and feasible population | PENDING |
| Statistical methods | Specify methods, assumptions, diagnostics, uncertainty, multiplicity and sensitivity analyses | PENDING |
| Method implementation | Register versioned analysis methods and test against known synthetic vectors | PARTIAL; pluggable contract only |
| Approval and freeze | Verify approver authority and approval evidence independently; freeze exact SAP and digest | NOT COMPLETE |

No statistical method, threshold, sample size, alpha allocation or missing-data policy may be invented by the implementation team. Implement the methods after the approved SAP specifies them.

## 8. Runtime, execution and replication

| Item | Required closure evidence | Current position |
|---|---|---|
| Dependency lock | Fully pinned dependencies with hashes, committed and clean at exact revision | `requirements.in` exists; hash-pinned lock absent |
| Container | Immutable base image digest and build evidence | Dockerfile exists; immutable digest not recorded |
| Runtime/model identity | Runtime version, model artifact digest, generation controls, hardware/configuration capture | Ollama identity tooling exists; local runtime verification pending |
| Condition manifests | B0–B4 manifests bound to exact inputs, condition configuration, software/model identity, seeds and outputs | Helpers/contract partial; complete matched manifests absent |
| Experiment manifest | Exact code revision, dataset digest, condition digests, case inventory and execution parameters | Contract exists; empirical manifest absent |
| Run evidence | Per-case inputs/outputs, errors, retries, timing/resource measures as specified, digests and execution trace | Synthetic scaffolding; no authorized empirical run |
| Preflight | Dataset/source-register, SAP, code revision, lock and container integrity checks | Implemented; no qualifying empirical package |
| Independent rerun | Independent operator/environment, recorded deviations and comparison report | Not started |

A successful replication preflight is an integrity/reproducibility check, not research authorization. The current benchmark runner is limited to development/validation fixtures and must not be used to execute held-out/confirmatory cases.

## 9. DSRM-aligned dependency map

Use the approved proposal's DSRM phases as the overarching methodology. This crosswalk is an execution-planning aid; it does not redefine or substitute for the proposal's named DSRM phases or gates.

| DSRM work area | LENS activity | Required evidence | Current status |
|---|---|---|---|
| Problem identification and motivation | Define semantic-preservation, provenance and reproducibility problem; reconcile scope to RQs | Approved proposal and traceable problem/RQ mapping | Proposal designated as controlling; implementation traceability ongoing |
| Objectives of a solution | Map objectives to RQ1–RQ3, H1–H4 and measurable outcomes | Approved objectives, endpoint concepts and scope boundaries | Objectives/RQs recorded; endpoint decisions incomplete |
| Design and development | Build semantic contracts, provenance mechanisms, condition adapters, benchmark and analysis tooling | Versioned artifacts, tests, technical review and architecture traceability | PARTIAL; active PRs and KGE implementation |
| Demonstration | Demonstrate artifact operation on bounded, eligible inputs under specified conditions | Condition manifests, execution logs, failure accounting and demonstrator outputs | Synthetic engineering demonstrations only; empirical demonstration pending |
| Evaluation | Evaluate H1–H4 and RQ3 reproducibility criteria | Adjudicated ground truth, eligible data, frozen SAP, authorized runs, statistical results and limitations | BLOCKED for confirmatory evaluation |
| Communication | Report design, implementation, evaluation, evidence, limitations and reproducibility | Chapters, traceability matrix, tables/figures, citations and replication package | In progress; Chapter 4 evidence must distinguish historical diagnostics from new empirical results |

## 10. Dependency order and actionable exit criteria

1. **Protocol decisions:** reconcile H1 endpoint; specify H2–H4 operational definitions; finalize codebook and case/invariant applicability. Exit: versioned, reviewed decisions with authority and date.
2. **Dataset eligibility:** choose source and scope; verify exact access/use terms; make a reasoned conditional institutional applicability determination; document handling; inspect a lawful feasibility sample. Exit: completed eligibility record and documented admission decision.
3. **Ground truth:** finalize annotation inventory; qualify annotators; obtain independent labels and adjudication. Exit: immutable ground-truth package and agreement report.
4. **Condition completion:** decide B0/B2 semantics; complete B3 orchestration; establish B4 signer/key trust model; verify B1 runtime/model identity. Exit: tested B0–B4 adapters and matched condition manifests on synthetic fixtures, clearly marked non-empirical.
5. **Analysis readiness:** approve SAP and implement its exact registered methods. Exit: frozen SAP digest, independently verified approval evidence and validated analysis implementation.
6. **Execution readiness:** freeze lock/container, dataset and experiment manifests; verify all relevant DSRM/protocol prerequisites and obtain explicit authorization for the specific pilot/confirmatory scope. Exit: reproducible preflight and authorization record.
7. **Pilot and confirmatory evaluation:** conduct only the authorized scope; preserve all successes, failures, exclusions and deviations. Exit: complete run evidence and analysis dataset.
8. **Independent replication:** independent operator reruns from frozen package. Exit: reproduction report, discrepancies and deviations reconciled.
9. **Dissertation reporting:** update Chapter 3/4 traceability and claims strictly to the evidence achieved. Exit: every reported result links to source data, code, protocol, analysis and evidence record.

## 11. Explicit non-blockers and safeguards

- Institutional review is not a blanket prerequisite; determine applicability based on actual triggers.
- Engineering implementation, synthetic tests, documentation, CI, condition-contract work, runtime tooling and analysis-pipeline preparation can continue while empirical gates remain open.
- PR review/integration is an engineering governance dependency, not a substitute for dataset, ground-truth or SAP readiness.
- B5 is optional/deferred and is not on the core B0–B4 execution critical path.
- OpenAlex is supplementary and must not displace the proposal's principal Dravidian-language evaluation emphasis.
- Passing CI, valid manifests, graph reachability, digests, signatures, synthetic results or a successful preflight do not establish scientific truth, evidence sufficiency, dataset admission, authorization or confirmatory support.
- Do not acquire restricted data, recruit annotators, access held-out data, run pilot/confirmatory experiments or unblind outcomes without the applicable approvals and explicit scope-specific authorization.
- Preserve frozen protocol artifacts and immutable evidence. Any proposed change requires formal change control and reconciliation.

## 12. Change control

Update a status only when its closure evidence exists and is traceable to an artifact, decision, approval or execution record. Record the exact revision/digest and date. Preserve prior matrix versions and decision history. Do not convert intentions, passing tests or draft documents into completed research gates.

**Current conclusion:** LENS has substantial engineering infrastructure, but empirical validation is principally blocked by unresolved protocol/SAP decisions, absence of admitted source-grounded data, absence of independent ground truth, incomplete B0–B4 end-to-end execution evidence, and missing frozen runtime/replication package. Institutional review is a conditional dependency, not a universal blocker.

# LENS DSRM execution crosswalk — experiments, conditions, PRs and chapters

**Version:** 0.1 — 2026-12-27  
**Parent methodology register:** [Proposal-verbatim DSRM phase traceability](lens-dsrm-proposal-phase-traceability-v0.1.md)  
**Programme register:** [LENS 24-hour execution register](lens-24h-execution-register-2026-12-27.md)  
**Status:** Evidence-bounded working crosswalk. This is not an approval, protocol amendment, SAP freeze or authorization to execute research.

## 1. Mapping rules

1. The proposal's nine numbered phases and four named stages are authoritative. This crosswalk adds traceability; it does not rename or redefine those phases.
2. Each experiment, condition, pull request and chapter can map to multiple phases. The mapping is many-to-many, not a forced one-to-one assignment.
3. A technical artifact can support a phase deliverable without closing that phase. Phase completion requires the proposal-defined deliverable and applicable independent/institutional evidence.
4. DSRM programme gates G1–G8, dissertation gates CH1–CH6 and LENS technical gates LENS-G0–G20 remain separate namespaces. The chapter mapping below is provisional until reconciled against the authoritative chapter plan.
5. E0–E8 are the experiment portfolio identifiers in the sprint register; they are not proposal phases and must not be confused with DSRM gates.
6. B0–B5 are experimental conditions; they are not research phases or approvals. B5 remains optional/deferred.
7. No row may be marked scientifically complete solely because code, tests, CI, manifests, hashes or synthetic fixtures exist.

## 2. E0–E8 experiment portfolio to proposal phases

| Experiment | Purpose / current portfolio definition | Primary proposal phase(s) | Supporting phase(s) | Current status | Closure evidence required |
|---|---|---|---|---|---|
| E0 | Component and integration readiness | 4 — Prototype implementation | 2, 9 | PARTIAL ENGINEERING VALIDATION | Integrated component/contract tests, security checks, reproducibility tests and immutable candidate identity; contributes to M4 but does not by itself close it. |
| E1 | B3 vs B1 semantic fidelity (H1) | 6 — Main quantitative evaluation | 1, 2, 3, 4, 5, 9 | NOT EXECUTED; BLOCKED | Approved/frozen H1 endpoint and SAP, admitted benchmark, independent ground truth, frozen B1/B3 conditions, authorized manifests, case accounting, approved statistical analysis and replication. |
| E2 | Reconciliation failure comparison (H2) | 6 — Main quantitative evaluation | 1, 2, 3, 4, 5, 9 | NOT EXECUTED; BLOCKED | Frozen RFR definition/denominator and SAP, admitted benchmark, B1/B3 conformance, authorization and case-level result/reconciliation evidence. |
| E3 | Invariant-level detector performance (H3) | 6 — Main quantitative evaluation | 2, 3, 4, 5, 9 | SYNTHETIC TESTS ONLY; NOT SCIENTIFICALLY EXECUTED | Independently established and adjudicated ground truth, prespecified positive-boundary cases and criterion, frozen detector version, approved run manifest and complete positive/negative/unknown accounting. |
| E4 | Provenance continuity comparison (H4; B4 vs B3) | 6 — Main quantitative evaluation | 2, 4, 5, 9 | SOFTWARE VERIFICATION ONLY | Defined/frozen PC construct and SAP, B3/B4 condition isolation, key/trust/identity evidence, authorized manifests, case-level continuity results and approved analysis. |
| E5 | Multi-stage / boundary runner and case grouping | 4 — Prototype implementation | 2, 3, 5, 6 | NOT EXECUTED | Frozen semantics and case grouping, deterministic orchestration, explicit treatment of unknown/indeterminate cases, condition isolation and integration tests; any empirical run still requires its own authorization. |
| E6 | Reproducibility package and practitioner-evaluation readiness | 9 — Validation, publication & final submission | 4, 7, 8 | INFRASTRUCTURE PARTIAL | Pinned environment/dependencies, immutable artifacts, operator instructions, independent rerun, reconciled outputs; practitioner evidence only if retained in scope and separately approved. |
| E7 | DLT incremental comparison | 9 — Validation, publication & final submission (optional extension) | 4, 6, 7 | DEFERRED / OPTIONAL | Separate scope and gate decision, workload/trust assumptions, approved design and comparative evidence. Not part of core H1–H4 confirmatory design. |
| E8 | Protocol interoperability | 7 — Enterprise/agent evaluation (exploratory) | 2, 4, 8 | EXPLORATORY / DEFERRED | Explicitly scoped interoperability tasks, approved evaluation protocol, bounded evidence and no inference to H1–H4 absent prospective approval. |

**Interpretation:** E1–E4 are the core hypothesis-aligned evaluation portfolio; E0/E5 are engineering/integration enablers; E6 supports reproducibility and final validation; E7/E8 are optional or exploratory under the proposal's claim boundaries. This mapping does not assert that the experiment design or SAP is frozen.

## 3. B0–B5 condition implementation to proposal phases and hypotheses

| Condition | Proposal description | Hypothesis / role | Primary phase(s) | Current implementation status | Required next technical work (synthetic/development scope only unless separately authorized) |
|---|---|---|---|---|---|
| B0 | Direct transformation baseline | Reference/diagnostic condition; baseline for comparisons | 2, 4, 5, 6 | NOT IMPLEMENTED as reproducible condition; exact direct transformation semantics/output contract unspecified | Specify baseline transformation semantics, deterministic input/output contract and conformance fixtures. Do not infer B0 from B1. |
| B1 | Ollama-mediated direct transformation | Comparator for H1 and H2 | 2, 4, 5, 6 | ADAPTER IMPLEMENTED; runtime/model identity and complete run manifest outstanding | Freeze model/runtime identity, prompt and generation settings; preserve no-retry/no-fallback behavior; capture complete execution metadata and synthetic conformance tests. |
| B2 | Semantic/ontological mediation | Diagnostic/supporting comparator | 2, 4, 5 | CONTRACT ONLY; ontology/mapping and executable adapter not selected | Decide whether retained as diagnostic; if yes, select governed ontology/mapping authority and implement explicit adapter. |
| B3 | Ollama plus LENS contract and semantic validation | Intervention for H1/H2; detector pipeline relevant to H3 | 2, 4, 5, 6 | REUSABLE PRIMITIVES; end-to-end orchestration incomplete | Implement B3 orchestration with same B1 inputs/task/model controls, explicit LENS intervention, input isolation and no ground-truth access; synthetic condition-level tests. |
| B4 | B3 plus conventional integrity and provenance mechanisms | Intervention for H4 | 2, 4, 5, 6 | CRYPTO/PROVENANCE PRIMITIVES; end-to-end condition wrapper and identity/trust evidence incomplete | Implement B4 wrapper, key/trust-store governance, sign-key-identity binding, provenance continuity capture and tamper tests. |
| B5 | B4 plus DLT | Optional deferred extension | 4, 7, 9 | DEFERRED / NOT CORE | No implementation priority until separately activated by scope/gate decision; never imply ledger integrity proves semantic correctness. |

**Critical endpoint control:** The proposal's Appendix E maps H1 to B3 versus B1 in the SF module. The historical controlled SAP draft identifies SL as primary and SF/RTE as secondary. H1 remains blocked until the controlling SAP discrepancy is formally reconciled and approved. Do not change condition code or analysis implementation to force one endpoint.

## 4. Pull requests to DSRM phases and gates

| PR | Workstream | Proposal phase(s) supported | Gate/namespace relationship | Current disposition | Review / integration rule |
|---|---|---|---|---|---|
| #11 | Correctness hardening, adapters, contracts, authorization boundaries, research-readiness tooling | 2, 4; supports 5 and 6 readiness; contributes to 9 reproducibility | May provide evidence for LENS technical gates and DSRM G2 artifact readiness; cannot satisfy ethics, dataset admission, SAP freeze or confirmatory authorization | OPEN; engineering candidate; latest Ollama hardening CI not verified in the known baseline | Independent human code/research-method review required; no merge solely on CI. |
| #12 | Knowledge graph projection, deterministic export, integrity and visualization | 2, 4; supports 8 synthesis and 9 reproducibility/communication | Supporting artifact only; does not satisfy benchmark, ground-truth or experiment gates | OPEN; technically validated at earlier recorded head (64 tests, 92% aggregate coverage); sequencing behind PR #11 review | Review and integrate only after dependency sequence and independent human approval. |
| #13 | 24-hour register and DSRM traceability governance | 1, 2, 3, 5, 6, 8, 9 as programme-wide governance index | Crosswalk parent for DSRM G1–G8, CH1–CH6 and LENS-G0–G20; not itself evidence of gate approval | OPEN / DRAFT; traceability artifact committed; latest workflow not yet verified | Keep status/evidence current; CI does not approve methodology or research. |

PR mapping describes the phases an artifact supports, not phase completion. PRs remain independent integration candidates until human review and repository governance requirements are satisfied.

## 5. Dissertation chapter mapping — provisional crosswalk

The proposal provides research phases and deliverables; the current evidence in this repository does not establish the authoritative final chapter titles or exact chapter-gate acceptance criteria. The following is therefore a **provisional content alignment only**, to be reconciled against the approved dissertation chapter plan before use as a controlling CH1–CH6 crosswalk.

| Chapter gate | Provisional dissertation content role | Proposal phase(s) most directly supported | Evidence and caution |
|---|---|---|---|
| CH1 | Research context, problem, aim, objectives, RQ and hypothesis architecture | 1 | Use the controlling proposal wording; legacy six-RQ/five-H and eight-RQ/four-H structures must not be restored. |
| CH2 | Literature review, synthesis, gap and novelty boundary | 1, 2 | Literature corpus is not equivalent to completed critical synthesis, validated references or a closed novelty boundary. |
| CH3 | Research methodology, design, protocol, sampling, ethics, measures and analysis plan | 1, 2, 3, 5, 6 | Must preserve proposal-defined DSR/DSRM and distinguish development, pilot and confirmatory work; SAP remains unfrozen. |
| CH4 | LENS artifact, architecture, formal model, implementation and technical verification | 2, 4 | Separate specification, implementation, demonstration and engineering verification; no unsupported scientific-validation claims. |
| CH5 | Evaluation design, authorized results, analysis, discussion and limitations | 5, 6, 7, 8 | Do not populate empirical findings until authorized runs and approved analysis exist; synthetic tests must be labeled as development evidence. |
| CH6 | Conclusions, contributions, limitations, recommendations and future work | 8, 9 | Claims must be bounded by observed evidence; optional DLT and broad interoperability/enterprise claims remain exploratory/deferred. |

**Required reconciliation:** import the exact approved chapter titles, section structure and CH1–CH6 acceptance criteria from the authoritative dissertation plan. Until then, this table must remain marked provisional and must not overwrite chapter governance.

## 6. Phase-to-gate relationship: evidence rules

| Proposal phase | DSRM gate family to check | CH gate(s) likely implicated | LENS gate family to cross-reference | Non-equivalence warning |
|---|---|---|---|---|
| 1 | G1 scope/authority; G2 protocol/artifact readiness as defined by programme register | CH1–CH3 | LENS-G0/G1 and SAP/protocol controls | A reconciled RQ matrix does not mean the protocol/SAP is frozen. |
| 2 | G2 artifact readiness | CH3–CH4 | Semantic model, contracts, deterministic validator and architecture gates | A schema or formal definition does not establish empirical validity. |
| 3 | G3 benchmark/ethics | CH3 | Dataset admission, annotation, ground-truth and benchmark gates | Candidate dataset selection is not access approval, admission or independent ground truth. |
| 4 | G2 artifact readiness; technical readiness prerequisites to G4 | CH4 | Adapter, condition, provenance, security and reproducibility gates | CI success does not establish pilot readiness or research authorization. |
| 5 | G4 pilot readiness/authorization and applicable freeze controls | CH3–CH5 | Pilot, benchmark freeze and condition manifest gates | Development validation is not a pilot; investigator implementation authorization is not pilot approval. |
| 6 | G5 freeze/authorization; G6 held-out execution; later G7 analysis/replication as defined in the programme register | CH3, CH5 | SAP, held-out, experiment execution, analysis and replication gates | No confirmatory run or unblinding before all applicable independent approvals. |
| 7 | Applicable G7/G8 evidence and communication gates | CH5–CH6 | Enterprise/agent evaluation and interoperability gates | Supporting/exploratory evidence cannot be used to validate H1–H4. |
| 8 | G7 analysis/replication and G8 communication | CH5–CH6 | Evidence reconciliation, claim register and chapter gates | Synthesis cannot upgrade blocked or missing evidence into findings. |
| 9 | G7 replication and G8 communication/closure | CH6 | Reproducibility, independent review, publication and submission gates | A reproducibility package is not complete until independent review/replication is evidenced. |

The G1–G8 descriptions in this table are concise labels inherited from the programme register and are not a replacement for its full gate definitions. If a gate definition differs in its controlling source, the controlling source prevails.

## 7. Immediate engineering sequence and safe parallelism

| Order | Work item | Proposal phase | Can proceed now? | Stop condition |
|---:|---|---|---|---|
| 1 | Resolve PR #11 review comments and run regression suite on the exact latest head | 4 | YES, bounded engineering | No merge until independent human review and CI pass. |
| 2 | Specify B0 direct baseline contract and add synthetic conformance fixtures | 2, 4 | YES | Do not execute research cases or infer baseline semantics without approved specification. |
| 3 | Complete B1 runtime/model identity capture and manifest contract | 4 | YES | No claim of reproducible model execution without immutable model/runtime evidence. |
| 4 | Implement B3 condition-level orchestration and input-isolation tests using synthetic fixtures | 2, 4 | YES | Must not access labels/ground truth; no formal experiment execution. |
| 5 | Implement B4 wrapper and trust/key identity evidence tests | 2, 4 | YES | Cryptographic digest/signature alone does not prove signer identity or semantic truth. |
| 6 | Maintain B2 as explicitly unimplemented diagnostic unless ontology/mapping governance is settled | 2, 4 | YES | Do not fabricate ontology authority or mapping rules. |
| 7 | Update E0/E5 engineering evidence and E6 packaging | 4, 9 | YES | Keep development tests distinct from pilot/replication. |
| 8 | Dataset acquisition, IN22 processing, annotation, recruitment or participant-dependent work | 3, 5 | NO until applicable institutional/access decisions | Ethics/privacy, rights, access, admission and approved protocol. |
| 9 | E1–E4 confirmatory/held-out execution or unblinding | 6 | NO | SAP discrepancy resolved/frozen, independent ground truth, authorized manifests, all gates and separate authorization. |
| 10 | E7 DLT or E8 interoperability claims | 7/9 | NO core priority | Separate scope/gate approval; exploratory claim boundaries. |

## 8. Current consolidated status

- **Proposal phase 1:** partial; protocol/SAP freeze not achieved.
- **Phase 2:** partial; architecture and contracts exist, formal closure/review outstanding.
- **Phase 3:** blocked; no admitted dataset and independent ground truth.
- **Phase 4:** active engineering; PRs and condition orchestration remain incomplete.
- **Phase 5:** not authorized/not ready.
- **Phase 6:** blocked; no confirmatory H1–H4 execution.
- **Phase 7:** exploratory/not started.
- **Phase 8:** partial synthesis and traceability; empirical claims remain constrained.
- **Phase 9:** not started; independent validation and final reproducibility/submission package not evidenced.

The sprint can legitimately complete additional software, documentation, synthetic regression, static validation, dependency capture and traceability work. It cannot legitimately mark the overall LENS research programme complete while phases 3, 5, 6, 7 and 9 remain blocked, unstarted or dependent on external approvals and independent evidence.

## 9. Update protocol

For every change, record: (a) proposal phase and deliverable; (b) experiment/condition/PR/chapter IDs; (c) immutable commit or artifact reference; (d) validation method and result; (e) gate namespace and exact gate; (f) evidence owner/independence; (g) status; (h) blockers and approval references. Never change a phase status based only on narrative assertion. Update this crosswalk after review/CI and after any authenticated institutional or independent decision.

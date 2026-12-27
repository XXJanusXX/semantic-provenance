# Chapter 3 and Chapter 4 Completion Execution Plan v0.1

**Plan date:** 2026-12-27  
**Status:** Proposed controlled execution plan — not an approved protocol, SAP, ethics determination, dataset admission, pilot authorization, or confirmatory authorization.  
**Repository authority:** `XXJanusXX/semantic-provenance`  
**Overarching methodology:** Design Science Research Methodology (DSRM)  
**Scope:** Completion of dissertation Chapter 3 (Research Methodology) and Chapter 4 (Analysis and Interpretation).

## 1. Executive assessment and completion objective

The immediate objective is to complete Chapter 3 as a coherent, authority-aligned, reproducible methodology chapter and to complete Chapter 4 in two evidence streams: (a) historical/engineering findings that can be written and reviewed now, and (b) confirmatory findings that can only be written after the approved DSRM execution gates and explicit authorization.

Working planning estimates as of 27 December 2026:

| Chapter | Working estimate | Assessment |
|---|---:|---|
| Chapter 3 — Research Methodology | 40% | Core methodological architecture exists; formal authority, operationalisation, approvals and freeze remain incomplete. |
| Chapter 4 — Analysis and Interpretation | 30% | Historical and engineering evidence is available; confirmatory experiments and inferential results remain incomplete. |

These are planning estimates, not manuscript-page completion, institutional grades or formal gate scores. The older November estimates of 92% for Chapter 3 and 51% for Chapter 4 reflected design/engineering maturity and must not be treated as current closure status. A current full Chapter 3/4 manuscript draft was not located in the authoritative repository during this audit; manuscript-level completion must be reconciled against the researcher's current dissertation document before percentages are treated as final.

### 1.1 What has materially advanced

- The public research architecture is documented as three RQs and four hypotheses.
- Chapter 4 now has an evidence-consolidation ledger, subsection-to-evidence traceability register, experimental completion plan and historical macOS runbook.
- Historical SCI-10 v0.2, SCI-11 v0.1 and SCI-13 v0.1 runners have been rerun at pinned source commits.
- The reproduction audit reports 44/44 fixture endpoint agreements, zero reported mismatches and 10/10 applicable byte comparisons.
- The reproduced results remain bounded historical evidence. They do not establish independent human ground truth, prospective holdout validity, population performance or confirmatory H1–H4 results.

### 1.2 Non-negotiable research boundaries

1. The approved dissertation proposal and institutional decisions take precedence over repository drafts.
2. DSRM remains the approved overarching methodology. Do not substitute a different methodology.
3. DSRM gates, Chapter 3 gates, Chapter 4 gates, LENS experimental gates and GitHub PR/CI states are separate control systems.
4. No DSRM G6 confirmatory execution until DSRM G1–G5 are formally closed and explicit written authorization is recorded.
5. This plan does not authorize recruitment, annotation, candidate-dataset access/processing, pilot execution or confirmatory execution.
6. Historical fixtures, synthetic tests, CI and cryptographic primitive tests must not be described as confirmatory evidence.
7. Do not invent, retrospectively alter or silently promote research questions, hypotheses, endpoints, datasets, sample sizes or results.

## 2. Current research architecture and authority decisions

The current public repository states:

- RQ1 — Semantic preservation.
- RQ2 — Cryptographic provenance and integrity.
- RQ3 — Reproducible empirical evaluation.
- H1 — Primary: semantic fidelity, B3 versus B1.
- H2 — Secondary: reconciliation failure, B3 versus B1.
- H3 — Secondary: semantic-loss detection against independently adjudicated oracle labels.
- H4 — Secondary: provenance continuity, B4 versus B3.

The historical dissertation architecture has also been recorded as six RQs and five hypotheses. These architectures must not be assumed equivalent. DSRM G1 requires the controlling approved proposal/version, approval provenance, and a formal old-to-new crosswalk.

### 2.1 Authority decision register

| Decision | Present position | Required owner/action | Freeze criterion |
|---|---|---|---|
| Approved RQ/hypothesis architecture | Historical six-RQ/five-H versus public three-RQ/four-H discrepancy | Researcher and authorized supervisor/protocol owner | Signed/traceable authority decision and complete crosswalk |
| H1 primary endpoint | SF versus SL conflict appears in prior protocol records | Authorized proposal/protocol owner | One operational primary endpoint and estimand in approved SAP |
| B5/DLT scope | Current Chapter 4 plan/traceability places E7/B5 as deferred; an earlier project decision proposed active B5 scope | Researcher and authorized supervisor/protocol owner | Explicit scope decision; reconcile proposal, RQs, condition spec, SAP and thesis text |
| B0–B4 conditions | E1–E4 use B1/B3/B4; other conditions only if approved | Researcher and protocol owner | Versioned definitions and controlled configuration |
| Dataset population | IN22-Gen/IN22-Conv remain candidate, not admitted | Institutional ethics/data authority and researcher | Written rights, privacy, ethics and admission determination |
| Sample size | Earlier 40 source cases and 60 detector examples are feasibility targets only | Researcher/statistical reviewer | Final derivation from pilot variance, clustering, missingness, attrition and approved precision/power objective |
| Ground truth | Independent annotation and adjudication not established | Researcher and qualified independent annotators/adjudicator | Approved codebook, qualifications, blinded independent labels and adjudication record |
| SAP | Not formally frozen | Researcher and authorized approver | Versioned SAP, review/approval evidence, freeze hash and deviation procedure |

No decision in this table may be resolved solely by convenience, repository defaults or observed historical results.

## 3. Chapter 3 — Research Methodology completion workstream

### 3.1 Target chapter structure

The final section numbering must follow the institution's required dissertation template. The following is the content-completion structure, not a replacement for the approved proposal.

| Section | Required content | Completion evidence |
|---|---|---|
| 3.1 Introduction and methodological purpose | Research problem, objectives, RQs, hypotheses and Chapter 3 roadmap | Approved architecture crosswalk |
| 3.2 Research philosophy | Saunders Onion philosophy and justification | Proposal-aligned rationale |
| 3.3 Research approach | Deductive/inductive/abductive positioning as approved | Traceability to RQs and theory |
| 3.4 Research strategy | DSRM as the overarching strategy; controlled evaluation and supporting methods | DSRM activity/phase mapping |
| 3.5 Methodological choice | Quantitative, qualitative and mixed-methods components; explain the integration logic | Mixed-methods integration matrix |
| 3.6 Time horizon | Cross-sectional/longitudinal or staged execution rationale | Protocol-aligned schedule and units |
| 3.7 DSRM process | Problem identification, objectives, design/development, demonstration, evaluation and communication | DSRM phase-to-deliverable/evidence map |
| 3.8 Research model and constructs | RQs, hypotheses, constructs, independent/dependent variables and confounders | Approved RQ-H-construct matrix |
| 3.9 LENS conditions and artifact | B0–B4 operational definitions, architecture and intervention boundaries | Condition specification and implementation traceability |
| 3.10 Measurement operationalisation | Semantic invariants, SL/SF, reconciliation failures, detection and provenance continuity | Metric dictionary and measurement contracts |
| 3.11 Population, sampling and units | Target population, eligibility, source-case unit, clustering, sampling and sample-size rationale | Approved sampling protocol and derivation |
| 3.12 Data sources and ground truth | Dataset rights, source revision, annotation codebook, blind annotators, adjudication and label lifecycle | Dataset admission and annotation protocol |
| 3.13 Experimental design | E0–E6, condition controls, pairing, randomisation, blinding, holdout and contamination controls | Frozen experiment protocol |
| 3.14 Statistical analysis | Estimands, hypotheses, descriptive/inferential methods, uncertainty, multiplicity, missingness, indeterminate outcomes | Approved and frozen SAP |
| 3.15 Ethics, privacy and governance | Institutional review, consent/waiver as applicable, licensing, privacy, retention, access and deletion | Written determinations and data management plan |
| 3.16 Validity, reliability and reproducibility | Construct/internal/external validity, reliability, reproducibility, independent review and limitations | Validity register and replication plan |
| 3.17 Methodological limitations and summary | Bounded claims, deviations and transition to Chapter 4 | Claim-to-method audit |

### 3.2 Chapter 3 execution phases

#### CH3-P0 — Authority and scope reconciliation

Tasks:
1. Locate and version the controlling approved proposal, supervisor decisions and any approved amendments.
2. Reconcile historical six-RQ/five-H and public three-RQ/four-H architectures.
3. Resolve the SF-versus-SL primary endpoint authority conflict through the authorized owner.
4. Resolve B5/DLT scope conflict: the current Chapter 4 plan marks E7 deferred, while an earlier recorded decision proposed B5 in scope. Do not write conflicting scope statements into the final methodology.
5. Freeze the approved objective/RQ/H/construct/metric/experiment crosswalk.

Acceptance:
- Authority index with source, date, version, approver and location.
- Approved RQ/H crosswalk with no orphan hypotheses, objectives or claims.
- Decision log for B5 and H1 endpoint.
- DSRM G1 evidence accepted.

#### CH3-P1 — Methodology narrative and DSRM alignment

Tasks:
1. Complete each Saunders Onion layer and justify the selected research philosophy, approach, strategy, methodological choice, time horizon and techniques.
2. Explain DSRM's six activities and map each activity to the artifact, demonstration, evaluation and communication deliverables.
3. Describe how quantitative experiment outcomes and any approved qualitative/practitioner evidence are integrated; do not claim mixed-methods integration if no qualitative evidence is planned or collected.
4. Separate DSRM methodology from experimental conditions and software lifecycle processes.

Acceptance:
- Complete Chapter 3 narrative and DSRM mapping.
- Traceability from every RQ/objective to method, data, measure and evidence.
- DSRM G2 methodology/artifact design evidence accepted where applicable.

#### CH3-P2 — Constructs, conditions and measurement operationalisation

Tasks:
1. Define each construct and operational variable.
2. Define B1, B3 and B4 in sufficient operational detail; define B0/B2 only where approved comparisons require them.
3. Specify extraction, invariant applicability, PASS/FAIL/UNKNOWN, indeterminate outcomes, reconciliation and retry handling.
4. Specify SL/SF and H1 endpoint only after authority resolution.
5. Define H2 failure taxonomy, H3 positive/negative/indeterminate classes and decision thresholds, and H4 provenance-continuity dimensions.
6. Define case-level and source/document cluster identifiers.

Acceptance:
- Metric dictionary, condition specification and measurement contracts versioned and mutually consistent.
- No metric or hypothesis decision rule left to post-hoc interpretation.
- CH3-G5 measurement operationalisation evidence accepted.

#### CH3-P3 — Data, sampling and ground-truth protocol

Tasks:
1. Define target population, inclusion/exclusion criteria, source provenance and sampling frame.
2. Conduct dataset rights/licence, privacy and ethics assessment before accessing or processing any candidate dataset.
3. Treat IN22-Gen/IN22-Conv as unadmitted until a written institutional determination explicitly covers them.
4. Finalize annotation codebook and annotator qualification.
5. Specify at least two independent blinded annotators where human semantic judgments are required and a separately documented adjudication procedure.
6. Preserve each annotator's original vote, disagreement, adjudicated outcome and rationale.
7. Define independent source-case/source-family sampling unit and cluster-aware sample-size derivation.
8. Keep 40 source cases and 60 detector examples as feasibility targets only until the approved pilot and calculation justify final N.

Acceptance:
- Dataset admission/ethics evidence.
- Versioned codebook and annotation SOP.
- Sampling frame and sample-size rationale.
- Ground-truth lineage and adjudication design.
- CH3-G7 data/benchmark and CH3-G11 ethics evidence accepted.

#### CH3-P4 — Statistical Analysis Plan and freeze

Tasks:
1. Resolve primary/secondary estimands and analysis populations.
2. Specify paired tests for paired E1/E2/E4 where appropriate and clustering/repeated-measures treatment.
3. Define descriptive statistics before inferential analysis.
4. Define effect sizes, uncertainty intervals, multiplicity, missingness, exclusions, technical failures and indeterminate/UNKNOWN handling.
5. Define H3 confusion-matrix denominators and performance thresholds.
6. Define H4 dimensions separately: byte integrity, signer authenticity, chain completeness, temporal ordering and semantic fidelity.
7. Define sensitivity analyses and all deviations from protocol.
8. Reconcile SAP, condition specification, benchmark authority, manifests and approval records; compute and record freeze hashes.

Acceptance:
- SAP formally reviewed and approved; not merely titled FROZEN.
- Exact analysis code/version and execution environment specified.
- CH3-G12 SAP freeze and CH3-G13 methodology closure evidence accepted.
- DSRM G3–G5 requirements closed as applicable before any confirmatory authorization.

#### CH3-P5 — Chapter writing and audit

Tasks:
1. Write the complete methodology chapter against the approved template.
2. Insert labelled figures/tables: Saunders Onion, DSRM process, research model, RQ-H-method matrix, condition matrix, sampling flow, annotation workflow and statistical decision map.
3. Verify citations and APA 7 references against the source corpus.
4. Run a claim/method/protocol consistency audit.
5. Conduct independent supervisor/methodological review and resolve comments.

Acceptance:
- Complete manuscript chapter, no unresolved placeholder or conflicting authority statement.
- Every method claim linked to an approved protocol or documented source.
- Chapter 3 review checklist signed off; formal chapter gate closed only by its authorized process.

## 4. Chapter 4 — Analysis and Interpretation completion workstream

### 4.1 Two-part writing strategy

**Part A — Historical and engineering analysis (can be drafted now):**
- 4.1 Evaluation purpose and evidence architecture.
- 4.2 LENS implementation and component verification.
- 4.3 SCI-10 v0.2 historical benchmark findings.
- 4.4 SCI-11 transformation-chain findings.
- 4.5 SCI-13 boundary and failure-mode findings.
- 4.6 Cryptographic provenance and integrity engineering results.
- 4.7 Historical reproduction and evidence-integrity assessment.
- 4.8 Engineering limitations, validity threats and synthesis.

**Part B — Confirmatory analysis (write only after authorized execution):**
- 4.9 Admitted dataset characteristics, sampling and annotation quality.
- 4.10 H1/E1 paired semantic-fidelity results (B3 versus B1).
- 4.11 H2/E2 reconciliation-failure results (B3 versus B1).
- 4.12 H3/E3 independent detector evaluation.
- 4.13 H4/E4 provenance-continuity results (B4 versus B3).
- 4.14 Descriptive and inferential statistical analysis, effect sizes and uncertainty.
- 4.15 Independent reproduction and deviations.
- 4.16 Hypothesis and RQ evaluation.
- 4.17 Mixed-methods integration, limitations and evidence-to-claim reconciliation.
- 4.18 Chapter summary.

Final section numbering should be reconciled with the existing Chapter 4 traceability register (4.1–4.17) and the approved institutional format before manuscript freeze.

### 4.2 Historical evidence work packages

#### CH4-H0 — PR and evidence-chain reconciliation

1. Review the stacked Chapter 4 PR sequence in dependency order: PR #31 traceability register, PR #32 experimental completion plan, PR #33 historical runbook, PR #34 historical reproduction audit.
2. Confirm each PR's exact head, base, CI, review and diff; merge only after review and acceptance, not solely because GitHub reports mergeable.
3. Preserve the authoritative dissertation repository boundary: `semantic-provenance` is the source of truth; `universal-language` is the immutable historical evidence source for SCI execution.
4. Preserve the local Mac output package and transcript. Remove usernames, home paths, secrets and machine-local package URLs before any repository publication.
5. Add case-level reconciliation tables for all 44 historical cases, not only aggregate counts.
6. Reconcile the missing SCI-10 v0.2 execution manifest; do not substitute the v0.1 manifest.
7. Reconcile SCI-11 and SCI-13 manifest execution-commit differences and pending measurement-provenance reviews.

Acceptance:
- Reviewed historical evidence ledger with immutable refs and hashes.
- Case-level results table preserving all cases and IND/inconclusive classifications.
- Manifest discrepancy register and explicit open/closed decisions.
- PR sequence reviewed and integrated through the approved branch process.

#### CH4-H1 — Draft historical and engineering sections

Tasks:
1. Write SCI-10 as 26 historical cases: EQ=6, NEQ=18, IND=2; binary determinate subset 24 only. State that 13/6/7 fixture split tags do not establish prospective holdout independence.
2. Write SCI-11 as an 11-case bounded transformation-chain diagnostic. Preserve the bootstrap seed and resampling count; intervals are descriptive fixture uncertainty, not population confidence intervals.
3. Write SCI-13 as seven bounded boundary cases; B/C/E confirmed within the fixture, A/D inconclusive.
4. Separate software tests, CI, schemas, hashes, crypto primitive checks and implementation capability from empirical condition effects.
5. Include negative, null, indeterminate and missing evidence. Avoid subjective conclusions and universal claims.
6. Label every table and figure consistently for the institution's list-of-tables/list-of-figures generation.

Acceptance:
- Every reported number traceable to source data and artifact hash.
- All results explicitly classified as historical bounded or engineering evidence.
- No H1–H4 confirmatory conclusion inferred from historical fixture agreement or CI.

### 4.3 Confirmatory experiment portfolio

| Experiment | Contrast / purpose | Chapter 4 output | Status / prerequisite |
|---|---|---|---|
| E0 | Component/release-candidate readiness | Requirements-to-code conformance, tests and release evidence | Partial; complete before experiments |
| E1 | B3 versus B1, paired semantic fidelity | Primary H1 effect estimate, uncertainty and case accounting | Not executed; requires G1–G5 and authorization |
| E2 | B3 versus B1, reconciliation failure | H2 failure counts/rates and paired contrast | Not executed; requires frozen failure taxonomy and SAP |
| E3 | Detector versus independent oracle labels | H3 confusion matrix and approved performance measures | Not executed; requires independent held-out labels and frozen threshold |
| E4 | B4 versus B3 provenance continuity | H4 integrity/continuity dimensions and failure analysis | Not executed; requires approved trust/key lifecycle assumptions |
| E5 | Multi-stage transformations/boundaries | Stage-level accumulation, recovery, interaction and path dependence | Supporting; SCI-11/13 are historical bounded evidence only |
| E6 | Independent operator/environment reproduction | Reproducibility reconciliation and deviations | Not established; practitioner component only if approved |
| E7 | DLT extension (B5) | Incremental DLT results | Deferred in current plan; scope authority conflict must be resolved |
| E8 | Protocol coexistence/interoperability | Exploratory conformance findings | Exploratory; not a core H1–H4 prerequisite |

For E1/E2/E4, use paired source cases where valid and account for source/document clusters. Do not count multiple invariants or transformations from one source as independent observations. Randomize/counterbalance condition order, freeze model/configuration, blind annotators where feasible, and preserve failed executions, retries, timeouts, exclusions and protocol deviations.

### 4.4 Chapter 4 analysis and reporting rules

For every experiment:
1. Describe the admitted sample, source provenance, inclusion/exclusion and missingness.
2. Present descriptive statistics before inferential tests.
3. Report full denominators, failed runs, UNKNOWN/IND outcomes and exclusions.
4. Report effect estimates and uncertainty, not only p-values.
5. Apply the frozen SAP; do not select tests or thresholds after seeing results.
6. Report primary H1 separately from secondary H2–H4 and apply approved multiplicity handling.
7. Include negative, null and inconclusive outcomes.
8. Separate statistical significance, practical significance and generalisability.
9. Trace every interpretation to a result, method, dataset and limitation.
10. Use neutral language; avoid subjective judgements and unsupported causal or universal claims.

### 4.5 Chapter 4 acceptance criteria

- Historical SCI-10/11/13 source artifacts, case-level outputs and local rerun are reconciled.
- Engineering and empirical evidence are clearly separated.
- B0–B4 conditions are operationally documented and validated.
- Dataset rights, ethics and admission are established.
- Independent ground truth, annotation and adjudication are complete.
- SAP and primary endpoint are approved and frozen.
- Authorized H1–H4 evidence is available with full denominators.
- Descriptive and inferential analysis follows the frozen SAP.
- Statistical uncertainty, clustering, missingness and multiplicity are addressed.
- Independent reproduction is documented.
- All conclusions are linked to evidence, RQs/hypotheses and limitations.
- CH4-G0–CH4-G14 closure evidence is accepted under the chapter governance process.

## 5. Integrated DSRM execution sequence and dependencies

The sequence below is the controlling programme. Work inside a phase may proceed in parallel only where it does not bypass a prior DSRM gate.

| Programme phase | DSRM gate / activity | Chapter 3 deliverable | Chapter 4 deliverable | Exit criterion |
|---|---|---|---|---|
| P0 — Authority | G1: problem/objective and research-authority reconciliation | Approved RQ/H, scope, endpoint and B5 decisions | Stable claim/evidence map | Signed authority index and crosswalk |
| P1 — Artifact readiness | G2: design/development and technical readiness | Condition/metric/measurement definitions | E0 release-candidate and implementation evidence | Reviewed implementation and conformance evidence |
| P2 — Ethics and data authority | G3: demonstration/data governance readiness | Dataset, ethics, annotation and sampling approvals | Admitted dataset and ground-truth lineage plan | Written institutional/data approvals |
| P3 — Feasibility | G4: authorized pilot/feasibility | Pilot procedure, feasibility and variance estimates | Pilot report, data-quality and resource assessment | Authorized pilot completed and reviewed |
| P4 — Analysis freeze | G5: evaluation protocol/SAP and authorization | Final SAP, sample-size rationale, freeze hashes | Frozen case/condition/analysis manifests | Formal approval and explicit Testing/Main-Experiment GO |
| P5 — Confirmatory evaluation | G6: authorized evaluation | Protocol adherence and deviation records | E1–E4 results, complete case accounting | Authorized runs completed under frozen protocol |
| P6 — Analysis and review | G7: analysis and independent evaluation | Final analysis method record | Descriptive/inferential analysis, independent review and replication | Reconciled results and claim-evidence review |
| P7 — Communication | G8: communication | Final methodology chapter | Final Chapter 4 and linked Chapters 5–6 inputs | Manuscript, reproducibility package and closure approval |

**Critical stop:** P5/G6 cannot start until P0–P4/G1–G5 are formally closed and the explicit authorization is recorded. Chapter-level gate progress or a passing GitHub workflow does not override this stop.

## 6. Prioritised immediate execution backlog

### P0 — Execute now (documentation, audit and governance only)

| ID | Action | Owner | Deliverable | Dependency |
|---|---|---|---|---|
| C34-01 | Review Chapter 4 PR #31–#34 in stack order and reconcile exact-head CI/review | Researcher/reviewer | Accepted PR sequence | Parent PR dependencies |
| C34-02 | Produce 44-case historical case-level reconciliation tables | Researcher | Case-level audit artifact | Local output package |
| C34-03 | Reconcile SCI-10 v0.2 missing manifest and SCI-11/13 manifest commit/provenance gaps | Researcher/reviewer | Manifest discrepancy and closure register | Immutable source records |
| C34-04 | Retrieve controlling proposal and supervisor/protocol-owner decisions | Researcher | Authority index | None |
| C34-05 | Build approved six-RQ/five-H to public three-RQ/four-H crosswalk | Researcher/authorized approver | Signed architecture decision | C34-04 |
| C34-06 | Resolve SF-versus-SL H1 primary endpoint and B5/DLT scope | Authorized approver | Endpoint/scope decision record | C34-04 |
| C34-07 | Create Chapter 3 section-by-section manuscript audit against the institution template | Researcher | CH3 gap register | Current manuscript draft |
| C34-08 | Create Chapter 4 Part A drafting matrix, figures and tables inventory | Researcher | CH4 writing register | Historical evidence ledger |

### P1 — Complete before pilot or confirmatory authorization

| ID | Action | Deliverable | Required gate |
|---|---|---|---|
| C3-09 | Complete Saunders Onion and DSRM chapter narrative | CH3 draft v1 | CH3-G1/G2 |
| C3-10 | Freeze construct, metric and condition definitions | Metric/condition register | CH3-G4–G6 |
| C3-11 | Obtain dataset eligibility, licensing, privacy and ethics determinations | Data governance package | CH3-G7/G11; DSRM G3 |
| C3-12 | Complete annotation codebook, annotator SOP and adjudication design | Ground-truth protocol | DSRM G3 |
| C3-13 | Derive sample size after approved pilot using paired variance, clustering, attrition and precision/power objective | Sample-size report | DSRM G4 |
| C3-14 | Complete and formally freeze SAP and execution manifests | SAP + hash manifest | CH3-G12; DSRM G5 |
| C4-09 | Complete E0 implementation/condition conformance | Release-candidate evidence | CH4-G1; DSRM G2 |
| C4-10 | Draft Chapter 4 Part A with case-level tables, evidence citations and limitations | CH4 historical/engineering draft | Evidence review |

### P2 — Authorized empirical execution and closure

| ID | Action | Deliverable | Required gate |
|---|---|---|---|
| C4-11 | Execute approved pilot only after written authorization | Pilot dataset/report | DSRM G4 |
| C4-12 | Execute E1–E4 only after explicit Testing/Main-Experiment GO | Immutable run manifests and raw results | DSRM G6 |
| C4-13 | Perform frozen descriptive/inferential analysis | Statistical analysis report | DSRM G7 |
| C4-14 | Independent operator/environment reproduction and review | Replication record | DSRM G7 |
| C4-15 | Complete RQ/H evaluation and evidence-to-claim audit | Chapter 4 Part B and closure matrix | CH4-G7–G14; DSRM G7/G8 |
| C3-15 | Freeze final Chapter 3 after all approved deviations are reconciled | Final Chapter 3 | CH3-G13 |
| C4-16 | Final manuscript review, references, figure/table labels and formatting | Final Chapter 4 | CH4-G14 |

## 7. Recommended sequencing over work sprints

These are work packages, not promises of calendar completion. External ethics, supervisor and independent-review turnaround cannot be assumed.

**Sprint 1 — Evidence and authority baseline**
- Reconcile PR #31–#34.
- Complete the 44-case historical reconciliation tables.
- Close historical artifact identity and manifest discrepancy items where evidence exists.
- Index the controlling approved proposal and supervisor decisions.
- Produce RQ/H, endpoint and B5 decision register.
- Audit current Chapter 3/4 manuscript text against the approved template.

**Sprint 2 — Chapter 3 methodology freeze candidate**
- Complete Saunders Onion, DSRM and mixed-methods narrative.
- Complete RQ/H/construct/condition/metric traceability.
- Finalize sampling, annotation, ground-truth and dataset governance documents.
- Reconcile ethics and licensing requirements.
- Prepare SAP amendment and sample-size derivation plan.
- Submit for authorized review; do not call it frozen until approvals are recorded.

**Sprint 3 — Chapter 4 historical/engineering manuscript**
- Draft and review Sections 4.1–4.8 using the verified bounded evidence.
- Produce descriptive tables and figures with clear source and denominator labels.
- Include all inconclusive and negative findings.
- Run a claim-to-evidence and citation audit.
- Keep H1–H4 results explicitly marked pending.

**Sprint 4 — G2/G3 readiness and authorized feasibility**
- Complete E0 and condition conformance.
- Obtain written dataset/ethics approval and independent annotation arrangements.
- Conduct only the pilot/feasibility activities expressly authorized.
- Estimate paired variance, clustering, missingness and resource requirements.
- Revisit the proposed sample size; do not convert 40/60 feasibility targets into final N without analysis.

**Sprint 5 — SAP freeze and confirmatory authorization**
- Finalize estimands, endpoint, hypotheses, exclusions, missingness, multiplicity and analysis code.
- Freeze benchmark, holdout, model, prompts, environment, conditions and manifests.
- Obtain explicit written authorization for confirmatory execution.
- If any gate remains open, stop and continue documentation/readiness work only.

**Sprint 6 — Confirmatory execution, analysis and closure**
- Execute E1–E4 as authorized.
- Preserve all raw outputs, failures, deviations and case-level annotations.
- Perform frozen analysis and independent review.
- Complete Chapter 4 Part B, RQ/H evaluation and closure.
- Update Chapter 3 only for approved deviations; do not retrospectively rewrite the method to fit observed results.

## 8. Progress measurement and reporting

Use two separate progress measures for each chapter:

1. **Manuscript completeness:** proportion of required sections with reviewed, cited, internally consistent text.
2. **Research-evidence closure:** proportion of applicable gates with accepted evidence and approval.

Do not combine these into one percentage. A chapter may be textually drafted while its research gate remains open; conversely, an experiment may be complete while the manuscript remains unwritten.

For each section, record:
- section ID and title;
- required claims;
- RQ/objective/hypothesis mapping;
- source/protocol authority;
- evidence class;
- manuscript status (not drafted / draft / reviewed / accepted);
- gate status (blocked / partial / verified / closed);
- missing artifacts;
- reviewer and review date;
- next action and dependency.

Update the percentage only from this register. A CI pass, PR merge, hash match or historical rerun may close only the specific engineering/provenance task it evidences.

## 9. Overall completion criteria

### Chapter 3 is complete when
- The approved RQ/objective/hypothesis architecture and all scope decisions are reconciled.
- Saunders Onion and DSRM are explained and justified.
- Mixed-methods integration is accurately specified.
- Constructs, conditions, measurements and analysis procedures are operationally defined.
- Population, sampling, sample-size rationale and ground truth are approved.
- Dataset, ethics, privacy and licensing requirements are resolved.
- SAP and manifests are formally frozen and approved.
- Reproducibility, validity, limitations and deviations are documented.
- All CH3-G0–G13 criteria are accepted and the authorized chapter closure is recorded.

### Chapter 4 is complete when
- Historical and engineering findings are reproducibly traceable and clearly bounded.
- All confirmatory experiments required by the approved proposal are executed under authorization.
- Independent ground truth and data integrity are established.
- Descriptive and inferential analyses follow the frozen SAP.
- H1–H4 and each approved RQ are evaluated using complete denominators and uncertainty.
- Null, negative, indeterminate and failed outcomes are retained and explained.
- Independent reproduction/review is completed to the approved standard.
- Every conclusion is traceable to evidence and limitations.
- All CH4-G0–G14 criteria are accepted and formal closure is recorded.

## 10. Immediate next action

Start with **Sprint 1**. The first concrete deliverable should be a combined authority-and-evidence baseline containing (a) the 44-case historical SCI reconciliation, (b) the controlling proposal/RQ/H crosswalk, (c) the SF/SL and B5 decision register, and (d) a manuscript section audit for Chapters 3 and 4. This prevents drafting or experimentation against unresolved research authority.

**Final stop-rule reminder:** this plan is a controlled work programme only. It does not approve any dataset, ethics activity, recruitment, annotation, pilot, confirmatory execution or DSRM G6. Written closure of DSRM G1–G5 and explicit authorization remain mandatory.

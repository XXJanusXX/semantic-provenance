# Chapter 4 Experimental Completion Plan v0.1

**Plan date:** 2026-12-27  
**Status:** Proposed execution plan — not an approved protocol, SAP, ethics determination, dataset admission, or authorization to execute.  
**Methodology:** Design Science Research Methodology (DSRM) remains the overarching research methodology.  
**Authority:** This plan is subordinate to the approved dissertation proposal, institutional requirements, the final research protocol and the frozen SAP. Where this plan conflicts with any approved authority, the approved authority prevails.

## 1. Executive decision

Chapter 4 should be completed through two distinct evidence streams:

1. **Historical and engineering analysis:** complete now using SCI-10 v0.2, SCI-11 v0.1, SCI-13 v0.1 and reviewed implementation evidence, with bounded claims and source-level recalculation.
2. **Confirmatory evaluation:** execute E1–E4 only after DSRM G1–G5 are closed and explicit authorization is recorded. E5/E6 are supporting evaluations. E7 remains deferred; E8 remains exploratory unless formally promoted.

The proposed minimum confirmatory core is E1–E4. This is the smallest portfolio that maps directly to H1–H4. E0 is a readiness prerequisite, E5 strengthens multi-stage boundary analysis, and E6 establishes reproducibility. E7 and E8 are not prerequisites for the core hypotheses and should not delay Chapter 4 unless the approved proposal explicitly requires them.

**Stop rule:** no pilot or confirmatory participant/data activity is authorized by this plan. In particular, do not access/process candidate IN22-Gen or IN22-Conv data, recruit/annotate, run a pilot, or start held-out confirmatory execution until the relevant institutional and research approvals, dataset permissions, protocol and SAP are in place. DSRM G6 remains prohibited until G1–G5 are closed with explicit written authorization.

## 2. Research questions, hypotheses and experiment mapping

The current public repository defines three RQs and four hypotheses. The historical dissertation architecture has also been described as six RQs/five hypotheses. Resolve this authority/crosswalk discrepancy at DSRM G1; this plan does not supersede the approved proposal.

| Research construct | Hypothesis / objective | Experiment | Main contrast | Intended Chapter 4 output |
|---|---|---|---|---|
| Semantic fidelity | RQ1 / H1 primary | E1 | B3 explicit semantic governance vs B1 direct baseline, paired on the same eligible source cases | Primary effect estimate, uncertainty interval, case accounting and practical interpretation |
| Reconciliation failure | RQ1 / H2 secondary | E2 | B3 vs B1, same paired source cases where technically valid | Failure counts/rates, paired contrast, uncertainty and failure taxonomy |
| Semantic-loss detection | RQ1 / H3 secondary | E3 | Detector outputs vs independently adjudicated oracle labels on held-out positive and negative cases | Confusion matrix, sensitivity/specificity or approved metrics, uncertainty and class-specific limitations |
| Provenance continuity | RQ2 / H4 secondary | E4 | B4 (B3 plus cryptographic provenance controls) vs B3 | Integrity/continuity outcomes, paired contrast, failure modes and trust assumptions |
| Multi-stage transformation | Supports RQ1/RQ3 | E5 | Transformation chains with stage-level measurements | Accumulation, recovery, interaction and path-dependence diagnostics |
| Reproducibility | RQ3 | E6 | Primary run vs independent operator/environment rerun | Exact-match/reconciliation report, deviations and reproducibility criteria |
| Component readiness | Supports all RQs | E0 | Requirements and component verification | Readiness/conformance evidence; not hypothesis results |
| DLT increment | Exploratory | E7 | B5 vs B4 | Deferred; separate scope and approval |
| Protocol coexistence | Exploratory | E8 | Adapter/protocol conformance | Bounded interoperability report; not a hypothesis test |

## 3. Common experimental architecture

### 3.1 Experimental unit and paired design

For E1, E2 and E4, the preferred unit is an eligible source case processed under both relevant conditions. This creates within-case paired observations and controls case-level difficulty. The source case, transformation family and any repeated outputs must be represented in the analysis data model.

Do not treat multiple transformations from one source document as independent observations. Record the source/document cluster, transformation family, language/register, task type, annotator/adjudication group and execution batch. The SAP must state the independent unit and any clustering or repeated-measures treatment.

### 3.2 Conditions

The protocol must define B1, B3 and B4 operationally before execution:

- **B1:** direct transformation baseline. Specify model/service, prompt/template, parameters, preprocessing, postprocessing and output contract.
- **B3:** explicit semantic-governance condition. Specify extraction/representation, invariant constraints, reconciliation, validation, repair/retry policy and what is exposed to the transformation system.
- **B4:** B3 plus the exact conventional cryptographic provenance/integrity layer. Specify canonicalization, content addressing, signature algorithms, key identity binding, trust registry, signing/verification events, key rotation/revocation and failure handling.

All other factors must be held constant or explicitly blocked/randomized. If B3 changes the model, prompt, context budget or other factors relative to B1, those differences must be documented as part of the treatment, not hidden as nuisance variation.

B0/B2 and any additional conditions should be included only where the approved protocol defines a specific comparison needed for the RQs. Do not add conditions after seeing results.

### 3.3 Randomization, blinding and contamination controls

Subject to the approved protocol:

- Randomize or counterbalance condition execution order within each source-case block to reduce order, service-drift and batch effects.
- Freeze prompts, model identifiers, parameters, preprocessing and software versions before the pilot and again before confirmatory execution.
- Blind human annotators to condition identity and detector output wherever feasible.
- Separate development/tuning cases from held-out evaluation cases at the source-document and transformation-family level, not merely at row level.
- Freeze the holdout manifest and its hash before confirmatory execution; restrict access to the held-out labels until the evaluation is locked.
- Record exclusions, retries, timeouts, malformed outputs and protocol deviations. Do not silently drop failed runs.

### 3.4 Data eligibility and rights

No dataset is admitted by this plan. Before acquisition or processing, document source authority, licence/terms, permitted purpose, privacy risk, personal-data handling, retention, deletion, redistribution restrictions and institutional ethics determination.

IN22-Gen and IN22-Conv remain candidates until the exact source revision and processing procedures are covered by written institutional determination and rights review. OpenAlex metadata or synthetic fixtures must not be assumed to provide ethical/rights clearance for other datasets. Synthetic fixtures can support engineering tests but cannot replace real-source evidence for claims about target-language or target-domain performance.

### 3.5 Ground truth and annotation

Use a versioned annotation codebook with operational definitions for semantic preservation/loss, reconciliation failure, invariant violations and relevant boundary classes. The codebook must specify positive, negative, indeterminate and not-applicable outcomes, with examples and adjudication rules.

Where human semantic judgments are required, use at least two independent qualified annotators blinded to condition/detector outputs, followed by a separately recorded adjudication process for disagreements. Capture individual votes before adjudication; never overwrite disagreement with only the final label. Report agreement with an appropriate statistic and its limitations, alongside raw agreement and prevalence. The approved protocol must define annotator qualification, language competence, conflict handling, compensation (if applicable), confidentiality and withdrawal.

For E3, detector outputs must be generated and locked before oracle labels are unblinded. Labels used for tuning or threshold selection must not also serve as held-out evaluation labels.

## 4. Experiment protocols

### E0 — Component and release-candidate readiness

**Purpose:** establish that the artifact can execute the protocol faithfully. This is engineering validation, not scientific evidence for H1–H4.

**Work packages**
1. Requirements-to-code traceability for semantic extraction, canonical representation, invariant validation, reconciliation, provenance, manifests and analysis.
2. Unit, integration, schema and adversarial negative tests, including malformed/ambiguous records, duplicate identifiers, Unicode/path handling, numeric precision, signature/trust lifecycle, tampered evidence bundles and incomplete manifests.
3. Condition conformance tests for B1/B3/B4 using frozen example inputs.
4. Determinism and repeat-run checks; dependency and container pinning.
5. Independent code/release review and documented known limitations.

**Acceptance:** all critical tests pass on the exact release-candidate commit; no unresolved critical/high severity defect affecting primary endpoints or evidence integrity; B1/B3/B4 adapters and manifests pass protocol conformance; release candidate, dependencies, container digest and test report are immutable and reviewed.

### E1 — Primary semantic-fidelity comparison (H1)

**Design:** paired B1-versus-B3 comparison on each eligible source case. Use the exact primary endpoint selected by the approved proposal/protocol/SAP. The public research materials currently contain an SF-versus-SL authority conflict; this plan deliberately does not choose between them.

**Per-case record:** source-case ID and cluster; source revision/hash; condition; transformation family; model/runtime/configuration; semantic representation; raw output; endpoint components; final endpoint value; indeterminate/missing/failure reason; timestamps and run-manifest references.

**Analysis:** estimate the paired treatment effect under the frozen estimand. The SAP must define the unit of analysis, scale/direction, aggregation across semantic dimensions, paired test/model, confidence/compatibility interval, practical-effect threshold, missingness, multiplicity relationship to secondary hypotheses and sensitivity analyses. If observations are clustered by source document or family, account for clustering rather than treating every row as independent.

**Acceptance:** complete paired denominators; no post-hoc endpoint changes; prespecified analysis reproducible from immutable case-level data; effect estimate and uncertainty reported whether positive, null or negative; deviations and failures retained.

### E2 — Reconciliation-failure comparison (H2)

**Design:** use the same eligible paired source-case cohort as E1 where the protocol confirms the comparison is meaningful. Apply a frozen taxonomy distinguishing semantic conflict, missing evidence, structural mismatch, invariant violation, indeterminate result and system/technical failure.

**Analysis:** report per-condition numerator/denominator and paired discordance. The SAP must define whether the endpoint is any failure, a particular failure class or a severity-weighted outcome; it must specify treatment of indeterminate and technical failures. Do not redefine failure after inspecting the observed differences.

**Acceptance:** independent or otherwise authorized adjudication of the reconciliation labels; stable denominator and taxonomy; paired analysis under the frozen SAP; full case-level failure accounting.

### E3 — Independent semantic-loss detector evaluation (H3)

**Design:** construct a dedicated evaluation set with positive semantic-loss cases and negative/no-loss controls. The proposed 60-example detector set is a feasibility target only, not an approved sample size. Use source-family/document-level separation between development/tuning and held-out evaluation.

**Ground truth:** two independent blind annotations plus adjudication where required; preserve raw votes and label provenance. Freeze detector version, thresholds and postprocessing before unblinding.

**Analysis:** confusion matrix with all categories and denominators; sensitivity/recall and specificity where defined; precision/PPV and negative predictive value with prevalence context; uncertainty intervals appropriate to the sampling design; class- and transformation-family breakdowns; false-positive and false-negative case review. The primary H3 metric and threshold must be selected in the SAP before execution.

**Acceptance:** independent oracle labels; no train/tune/test leakage; prespecified threshold and metric; held-out results computed from locked detector outputs and labels; all indeterminate/unscorable cases disclosed.

### E4 — Provenance-continuity comparison (H4)

**Design:** paired B3-versus-B4 comparison on the same eligible transformations, with B4 adding only the prespecified cryptographic provenance layer. B3 and B4 must share the semantic-governance path so the incremental contribution of provenance controls is identifiable.

**Test events:** canonicalization; digest creation and verification; content-addressed linkage; signature verification; signer/key identity binding; trust-chain lookup; key rotation/revocation; tampering; missing/duplicated/reordered provenance events; serialization/replay; end-to-end provenance continuity across transformation stages.

**Outcomes:** define continuity as a prespecified set of verifiable events/properties, not as a vague binary success. Separate byte integrity, signer authenticity, chain completeness, temporal ordering and semantic fidelity. Cryptographic validity does not prove semantic correctness.

**Analysis:** paired B3/B4 continuity outcome and failure-mode counts; report each property separately and any approved composite. Include latency/overhead only as secondary engineering measures if the protocol requires them.

**Acceptance:** B4/B3 matched runs; keys and trust assumptions documented; all tamper and lifecycle cases retained; independent verification of manifests and signatures; prespecified comparison reproducible. Existing crypto unit tests alone do not close E4.

### E5 — Multi-stage transformation and boundary extension

**Purpose:** extend the historical SCI-11/SCI-13 observations with independently labelled and broader transformation chains. E5 is supporting evidence, not a substitute for E1–E4.

**Design:** select source cases and transformation chains spanning approved families, languages/registers and task types. Capture semantic state after each stage and at the final output. Include controlled loss, partial recovery, round-trip, reordering, composition and interaction scenarios only when predeclared.

**Analysis:** stage-wise semantic drift, cumulative change, recovery/cancellation and path dependence. Use source/document-level clustering. Bootstrap only at the independent sampling unit; do not bootstrap individual dependent stages as if independent.

**Acceptance:** independent stage-level labels; predeclared chain families; complete per-stage manifests; all inconclusive and counterexample cases reported. Avoid universal/additive-law claims unless a separate formal proof supports them.

### E6 — Independent reproducibility and (if approved) practitioner evaluation

**Reproducibility arm:** a second operator, not the primary implementer, receives the frozen release package, dependency lock, container digest, dataset/fixture manifest, run instructions and analysis script. The operator executes in a separately provisioned environment without undocumented intervention.

**Comparison:** compare input hashes, configuration, output hashes, case accounting, metric tables and analysis outputs. Define tolerances only where nondeterminism is an approved property; otherwise require exact identity.

**Practitioner arm:** include only if RQ3/proposal requires it and ethics approval covers recruitment and data collection. Predefine participant criteria, tasks, instruments, sample-size rationale and qualitative analysis before recruitment.

**Acceptance:** independently signed rerun report; every discrepancy classified and resolved or disclosed; reproducibility criteria met. Practitioner evidence is not inferred from developer feedback or informal conversations.

### E7 — DLT extension

Deferred. Do not make B5 a Chapter 4 dependency unless the approved proposal requires it. A future E7 needs a separate protocol and ethics/security review, executable B5, a B5-versus-B4 incremental estimand and an explicit decision about why distributed-ledger anchoring is scientifically necessary beyond conventional cryptographic provenance.

### E8 — Protocol coexistence

Exploratory. Limit to an executable adapter and a small, predeclared conformance suite. Evaluate interoperability, preservation of provenance semantics and non-interference. Do not promote exploratory adapter tests to H1–H4 evidence.

## 5. Pilot and sample-size strategy

The earlier proposal of 40 independent source cases for a pilot and a separate 60-example detector set is a feasibility target, not a final sample-size determination or execution authorization.

**Pilot purpose:** assess feasibility, endpoint variance/paired differences, within-source clustering, annotation disagreement, indeterminate/missingness rates, runtime/failure rates and operational burden. Pilot cases must be clearly labelled and excluded from confirmatory analysis if their exposure could influence tuning, threshold selection or protocol refinement.

**Sample-size procedure:**
1. Freeze the primary estimand and smallest effect of practical interest with the research authority.
2. Use pilot paired-difference variance and observed cluster structure to estimate the required number of independent source units.
3. Account for clustering/design effect, repeated transformations, annotator disagreement, expected missing/indeterminate cases and attrition.
4. Set the target power or precision and confidence level in the SAP, with a justified method and assumptions.
5. Derive E3 sample size separately for the required precision of sensitivity/specificity (and any primary detector metric), accounting for positive/negative prevalence and source-family clustering.
6. Document sensitivity analyses for plausible variance, effect and missingness assumptions.
7. Obtain approval and freeze the calculation code/output before confirmatory recruitment/acquisition.

Do not use the observed confirmatory effect to revise the sample size unless a blinded, prespecified nuisance-parameter re-estimation procedure is approved.

## 6. Statistical Analysis Plan decisions required before execution

The SAP must explicitly freeze:

- Primary hypothesis and primary endpoint authority (including resolution of SF vs SL).
- Estimand, analysis unit, paired structure and target population.
- B1/B3/B4 operational definitions and controlled covariates.
- Eligibility, exclusions, duplicate handling and source/document clustering.
- Annotation codebook, independent label authority, adjudication and indeterminate handling.
- Primary and secondary metrics, direction, scale and practical-effect thresholds.
- Statistical model/test, interval method, assumptions and diagnostics.
- Multiplicity strategy across H2–H4 and any multiple endpoint families.
- Missing data, technical failures, retries and deviations.
- Sample-size/power/precision rationale.
- Subgroup and sensitivity analyses, clearly marked confirmatory or exploratory.
- Stopping rules, protocol amendments, code/configuration freeze and unblinding controls.
- Reproducible analysis scripts and output schema.

No method is selected in this plan where the SAP has not yet established it.

## 7. DSRM-gated execution sequence

| Sequence | DSRM gate(s) | Work | Required exit evidence | Experiment status impact |
|---|---|---|---|---|
| P0 — Authority | G1 | Reconcile approved proposal/version, RQs/Hs, SF/SL endpoint, scope and claim boundaries | Versioned authority crosswalk and decision record | No experiment status change |
| P1 — Artifact readiness | G2 | Complete E0; verify B1/B3/B4 adapters, security, correctness, manifests and release candidate | Reviewed RC, exact-head CI/test report, conformance evidence | E0 may close |
| P2 — Ethics/data/protocol | G3 | Dataset rights/admission; institutional determination; annotation protocol; protocol approval | Written determinations, admitted-source register, approved protocol | E1–E6 remain unexecuted |
| P3 — Pilot authorization and pilot | G4 | Execute only approved feasibility pilot; estimate variance, clustering, annotation and missingness | Pilot report, deviations, feasibility and sample-size inputs | Pilot evidence only; no H1–H4 confirmation |
| P4 — SAP freeze/authorization | G5 | Final sample-size, estimands, analysis code, multiplicity/missingness and release freeze | Approved SAP digest, authorization record, immutable preregistration/freeze | G6 still blocked until explicit authorization |
| P5 — Confirmatory execution | G6 | Execute E1–E4 on locked cases/conditions; preserve all outcomes | Complete manifests, case ledger, locked outputs and deviation log | E1–E4 executed |
| P6 — Analysis/review | G7 | Run frozen analyses; independent statistical/technical review; E6 independent rerun | Reproducible report, review record, rerun reconciliation | Hypothesis verdicts may be evaluated |
| P7 — Thesis closure | G8 | Integrate historical and confirmatory results; evaluate RQs/Hs; limitations and reporting | Final claim-evidence matrix and approved Chapter 4 | Chapter 4 can be closed |

G1–G5 are prerequisites, not paperwork to be completed retrospectively. G6 authorization must be explicit and traceable.

## 8. Chapter 4 deliverable structure

| Section | Deliverable | Minimum completion evidence |
|---|---|---|
| 4.1 | Research design, DSRM and protocol | Approved authority, conditions and execution flow |
| 4.2 | Artifact architecture and implementation | Reviewed release candidate and conformance evidence |
| 4.3 | Dataset and benchmark construction | Admitted dataset register, eligibility and annotation records |
| 4.4 | Historical SCI-10/11/13 | Case-level recalculation and qualified historical narrative |
| 4.5 | E1 semantic fidelity | Frozen paired analysis and result |
| 4.6 | E2 reconciliation | Frozen paired analysis and result |
| 4.7 | E3 detector performance | Independent held-out oracle evaluation |
| 4.8 | E4 provenance continuity | Matched B4/B3 comparison |
| 4.9 | E5 multi-stage diagnostics | Stage-level evidence if authorized and completed |
| 4.10 | E6 reproducibility | Independent rerun and practitioner arm only if approved |
| 4.11 | Statistical synthesis and hypothesis evaluation | SAP-compliant analysis, independent review and bounded verdicts |
| 4.12 | RQ synthesis, limitations and threats to validity | Claim-evidence mapping, null/inconclusive findings and limitations |

Section numbering should be reconciled with the final dissertation template; this table is a proposed analytical sequence, not a mandate to alter approved chapter headings.

## 9. Risk register and mitigations

| Risk | Consequence | Control |
|---|---|---|
| Proposal/RQ/H conflict | Wrong confirmatory target | Resolve at G1 before protocol freeze |
| SF/SL endpoint ambiguity | Invalid or post-hoc primary outcome | Written authority decision and frozen SAP |
| Dataset rights/ethics gap | Unlawful or unauthorized processing | No access/processing until written clearance |
| Non-independent labels | Inflated detector or fidelity claims | Blind independent annotation and adjudication |
| Source-level leakage | Overstated generalization | Split by source/document and transformation family; freeze manifest |
| Condition confounding | Cannot attribute differences to semantic governance | Matched inputs, controlled configuration, randomized/counterbalanced order |
| Clustered observations treated as independent | Underestimated uncertainty | Define independent unit; cluster-aware analysis |
| Outcome-driven exclusions | Biased results | Frozen exclusion and missingness rules; preserve all failures |
| Model/service drift | Non-reproducible treatment | Pin model/version/configuration; timestamp and log service changes |
| Cryptographic integrity confused with semantic correctness | Overclaim H4 | Report integrity, authenticity, continuity and semantic fidelity separately |
| Pilot contamination of confirmatory set | Optimistic estimates | Separate pilot and confirmatory source families; access control |
| Independent rerun by same implementer | Weak reproducibility claim | Independent operator and separately provisioned environment |

## 10. Immediate work plan (no gated data execution)

The following documentation/engineering work can proceed without initiating human-subject or candidate-dataset activity, subject to repository access and normal code-review controls:

1. Complete SCI-10/11/13 case-level recalculation from the already referenced historical artifacts; generate scripts and a reconciliation report.
2. Create a protocol authority decision log listing unresolved RQ/H crosswalk and SF/SL decision; do not fill the decision by inference.
3. Create a condition specification for B1/B3/B4 with configuration fields, run-manifest schema and conformance tests using synthetic fixtures only.
4. Finalize annotation codebook drafts and vote/adjudication data schema; do not recruit or annotate until approved.
5. Build a sample-size calculation template that takes pilot variance, paired effect, clustering, missingness and precision/power assumptions as explicit inputs; do not publish a final N before pilot and approval.
6. Harden E1–E4 analysis scripts with synthetic test vectors and known-answer cases; do not treat synthetic tests as experiment results.
7. Prepare the independent replication package and operator checklist for E6 using synthetic fixtures.
8. Update the Chapter 4 traceability register only when a governing artifact changes; record the exact commit and reason.

## 11. Definition of Chapter 4 completion

Chapter 4 is scientifically complete only when:

- The approved proposal/RQ/Hypothesis architecture and protocol are reconciled.
- Historical SCI-10/11/13 claims are recalculated and traceable to source artifacts.
- E0 release readiness is reviewed and closed.
- Dataset rights, institutional determinations, annotation authority and admission are complete.
- Pilot and sample-size derivation are completed under approval.
- SAP is frozen and G1–G5 are closed with explicit G6 authorization.
- E1–E4 are executed with complete manifests and all cases accounted for.
- Statistical analysis is reproduced and independently reviewed.
- E6 independent reproduction is completed if required by the approved RQ3 criteria.
- Every Chapter 4 claim maps to evidence; limitations, nulls, failures, inconclusive findings and deviations are reported.

If E1–E4 cannot be authorized or completed, Chapter 4 may still be submitted as a historical/engineering chapter only if the institution and supervisor accept that scope and the text explicitly states that H1–H4 were not evaluated. It must not present hypotheses as supported or rejected.

## 12. Final recommendation

Prioritize the core portfolio in this order:

**E0 readiness → historical SCI recalculation → G1 authority resolution → G2/G3 readiness and approvals → authorized pilot/G4 → SAP/G5 → E1/E2/E3/E4 confirmatory execution → E6 independent reproduction → G7 analysis/review → G8 thesis integration.**

E5 is a valuable supporting extension if resources and approvals permit. E7 should remain deferred and E8 exploratory. This sequence minimizes scope expansion while preserving a defensible route to complete Chapter 4 under DSRM.

---
**Document control:** Experimental Completion Plan v0.1. Proposed plan only; no data access, annotation, pilot, participant activity or confirmatory execution is authorized by this document.

# Proposal-verbatim DSRM phase traceability — LENS DBA

**Authority:** Updated LENS DBA Research Proposal, November 2026, submitted 2 December 2026 (controlling reviewed proposal).
**Repository:** `XXJanusXX/semantic-provenance`
**Status:** Working traceability baseline; not an institutional approval, protocol amendment, SAP freeze, or research execution authorization.
**Version:** 0.1 — 2026-12-27

## 1. Methodological authority and interpretation

The controlling proposal states under **Research Methodology → Research Design**:

> This will be a Design Science Research (DSR) study using quantitative controls and focused evaluation to ensure reproducibility. This design is appropriate because the goal of the study is to construct an artefact to address a defined technological and organizational gap. The study will use an iterative process of defining, designing, implementing, and evaluating the artefact. Evaluation will distinguish between the development and pilot work and the confirmatory experiments. Only experiments approved and frozen by the researcher will be considered as part of a confirmatory claim.

Accordingly, the approved overarching methodology is Design Science Research / Design Science Research Methodology (DSR/DSRM) as specified in the proposal. The four verbs **defining, designing, implementing, and evaluating** describe the proposal's iterative process; they are not a replacement set of named phases for the nine-phase research-plan table below. The proposal separately groups the overall work into four stages: **development, pilot, execution and thesis synthesis**.

This document transcribes the nine phase labels, work-package labels, timeline and primary deliverables from the proposal's Research Plan and Timeline table (proposal PDF page 14 of 20; printed proposal page 12). The grouping of numbered phases under the four stages is an operational crosswalk for tracking; it does not alter the proposal's phase names or imply that the proposal explicitly assigns each numbered phase to a stage.

## 2. Proposal-defined nine-phase plan

| Phase | Exact proposal phase / work-package wording | Proposal timeline | Exact primary deliverable wording | Stage crosswalk | Current evidence-based status |
|---:|---|---|---|---|---|
| 1 | Literature consolidation & protocol freeze | Months 1–2 | Final research questions, gap matrix, hypotheses, protocol | Development | PARTIAL / NOT FROZEN — controlling proposal and three-RQ/four-hypothesis architecture identified; SAP endpoint discrepancy and protocol freeze remain unresolved. |
| 2 | Conceptual architecture & formal specification | Months 2–4 | LENS specification, semantic model, governance model | Development | PARTIAL — architecture, semantic contracts and governance artifacts exist; formal closure and independent review remain outstanding. |
| 3 | Dataset and benchmark construction | Months 3–6 | Multilingual/Dravidian benchmark and annotation protocol | Development | BLOCKED / NOT ADMITTED — candidate identification is not dataset admission; ethics/privacy determination, rights/access, quality review and independent annotation/adjudication remain prerequisites. |
| 4 | Prototype implementation | Months 4–8 | Semantic, crypto, provenance and interoperability modules | Development | IN PROGRESS — engineering modules and PR candidates exist; integration, human review, full condition orchestration and release verification remain incomplete. |
| 5 | Pilot experiments & refinement | Months 7–9 | Pilot results, repaired benchmarks, frozen experimental conditions | Pilot | NOT AUTHORIZED / NOT READY — development tests do not constitute a pilot; applicable approvals, benchmark/ground truth, protocol freeze and pilot authorization remain outstanding. |
| 6 | Main quantitative evaluation | Months 9–13 | Comparative experimental results and statistical analysis | Execution | BLOCKED — no confirmatory execution; H1 endpoint SF-versus-SL mismatch and SAP freeze/authorization remain unresolved. |
| 7 | Enterprise/agent evaluation | Months 11–14 | Usability, governance and interoperability evidence | Execution | EXPLORATORY / NOT STARTED — proposal scope retains this as supporting evaluation; no evidence to claim completion. |
| 8 | Synthesis & thesis writing | Months 14–17 | Integrated findings, limitations, contributions | Thesis synthesis | PARTIAL / IN PROGRESS — proposal, literature and traceability work exists; empirical findings must remain unclaimed until authorized evidence exists. |
| 9 | Validation, publication & final submission | Months 17–18 | Reproducibility package, papers and doctoral submission | Thesis synthesis | NOT STARTED — final independent validation, publication and submission package not evidenced. |

**Timeline note:** The proposal describes an approximately 18-month plan, subject to programme requirements, supervisory judgement, ethics approval, benchmark readiness and controlled protocol gates. The 24-hour engineering sprint is not a replacement for that research timeline and cannot compress external approvals, independent annotation, pilot or confirmatory work.

## 3. Four-stage lifecycle crosswalk

The proposal explicitly names the four stages as **development, pilot, execution and thesis synthesis**. For operational traceability, use this phase grouping:

| Proposal stage | Numbered phases tracked under the stage | Lifecycle intent | Exit evidence |
|---|---|---|---|
| Development | 1–4 | Consolidate the research problem/protocol; specify the artifact; construct an admitted benchmark; implement the prototype. | Phase-specific deliverables in the table above, with protocol/authority and dataset safeguards satisfied where applicable. |
| Pilot | 5 | Conduct an authorized feasibility/pilot evaluation, document limitations, repair benchmarks and freeze experimental conditions. | Pilot results, documented refinements and frozen conditions; no automatic authorization for confirmatory execution. |
| Execution | 6–7 | Conduct only the approved quantitative evaluation and separately scoped enterprise/agent evaluation. | Authorized case-level results and statistical analysis for Phase 6; appropriately bounded usability/governance/interoperability evidence for Phase 7. |
| Thesis synthesis | 8–9 | Integrate evidence, limitations and contributions; independently validate reproducibility and complete publication/submission. | Integrated findings and claims-to-evidence traceability; reproducibility package, papers and doctoral submission. |

## 4. Proposal milestones — exact wording and evidence status

| Milestone | Exact proposal wording | Current status |
|---|---|---|
| M1 | Research problems, questions and hypotheses are formulated and reconciled with controlled protocols which have been frozen. | PARTIAL — questions/hypotheses reconciled to controlling proposal; controlled protocol/SAP not frozen. |
| M2 | LENS architecture, semantic model and metric specifications have been formally defined. | PARTIAL — substantial artifacts exist; formal metric and endpoint closure remains open. |
| M3 | Benchmark datasets, ground truth and annotation instructions have been validated. | NOT MET — dataset not admitted and independent ground truth/annotation validation not available. |
| M4 | Prototype passes functional and security checks and reproducibility tests. | PARTIAL — component tests/CI exist; full integrated prototype, security and reproducibility acceptance not yet evidenced. |
| M5 | A pilot study has been conducted and its limitations have been documented. | NOT MET — no authorized pilot evidenced. |
| M6 | Experimental confirmation has been obtained using authorised evidence manifests and frozen configurations. | NOT MET / BLOCKED — no authorized confirmatory execution evidenced. |
| M7 | An evaluation of the agent or enterprise technology, as retained in the project scope, has been completed. | NOT MET / NOT STARTED. |
| M8 | Analysis of limitations and claims on contributions have been documented and chapters of the thesis have been written. | PARTIAL — limitations and scope controls documented; final evidence-backed synthesis and chapter completion outstanding. |
| M9 | A package has been created to facilitate reproducibility of the research, and independent reviewers have been invited to view and evaluate the package and related publication manuscripts. | NOT MET — package and independent-review invitation/evaluation not evidenced as complete. |

## 5. Research questions, hypotheses and analysis boundary

The proposal establishes three research questions and four hypotheses. H1 is the sole main hypothesis; H2–H4 are secondary. RQ3 is addressed through reproducibility evaluation and has no separate hypothesis.

- **H1:** Implementing explicit semantic governance would improve semantic fidelity compared to a direct transformation baseline. Proposal Appendix E maps H1 to B3 versus B1 in the SF module. The historical controlled SAP draft's SL-primary endpoint conflicts with this; do not silently resolve the discrepancy.
- **H2:** Explicit semantic governance would reduce reconciliation failure compared with a direct transformation baseline; proposal mapping B3 versus B1 in the RFR module.
- **H3:** The semantic-invariant mechanism achieves the prespecified level of performance for detection along positive semantic-loss boundary cases; requires independent ground truth and a prespecified approved criterion.
- **H4:** Conventional cryptographic provenance/integrity mechanisms provide further improvement in provenance continuity compared with semantic governance; proposal mapping B4 versus B3 in the PC module.
- **RQ3:** Reproducibility of experiments, including manifest completeness, repeatability and traceability; no separate confirmatory hypothesis.

The proposal's Appendix E keeps broad language-family comparisons, interoperability and enterprise-level adoption exploratory while B5/DLT is deferred from the core confirmatory design. Dravidian languages are the main evaluation focus under Appendix D, but any candidate dataset remains conditional on approved protocol, access, admission, quality and independent-ground-truth requirements.

## 6. Gate-system separation and crosswalk rules

Three governance namespaces must remain distinct:

1. **DSRM programme gates G1–G8:** methodology-level lifecycle controls. Retain the existing programme gate definitions and evidence requirements; this document does not redefine them.
2. **Dissertation chapter gates CH1–CH6:** chapter readiness and dissertation governance.
3. **LENS technical/research gates LENS-G0–G20:** artifact, semantic contract, benchmark, ground-truth, condition, pilot, SAP, execution, provenance and related technical/research controls.

No gate namespace is renumbered or merged into another. A phase's work can depend on multiple gates from the other namespaces. Completion in one namespace does not imply completion in another. Maintain a separate row-level crosswalk in the central traceability matrix.

## 7. Non-negotiable stop rules

- Development validation with synthetic fixtures is not a formal pilot, held-out run or confirmatory evaluation.
- A passing test suite, CI workflow, code commit, schema validation, manifest digest or investigator declaration is not institutional ethics approval, dataset access permission, dataset admission, independent adjudication, SAP approval or confirmatory authorization.
- No dataset-dependent or participant-dependent activity proceeds without the applicable institutional determination and access permission.
- No pilot or confirmatory claim proceeds without the applicable gate decisions and approved protocol conditions.
- No H1 inferential endpoint is selected until the SF-versus-SL discrepancy is reconciled through the controlling SAP approval process and the SAP is frozen.
- No statistical unblinding or confirmatory execution occurs until all applicable prerequisites and separate authorization are evidenced.
- Unknown, indeterminate, missing and failed cases remain visible in case-level accounting; they are not silently recoded as success or failure.
- Report results as positive, null, mixed or inconclusive according to the approved analysis; do not predetermine outcomes.

## 8. Immediate execution sequence

1. Preserve this proposal-verbatim phase register as the parent lifecycle index.
2. Link each current repository PR, implementation component, experiment E0–E8, benchmark artifact, chapter and evidence item to one or more numbered phases without changing the phase labels.
3. Reconcile DSRM G1–G8, CH1–CH6 and LENS-G0–G20 in a separate many-to-many crosswalk with explicit evidence and dependencies.
4. Close Phase 1 protocol/SAP discrepancies only through documented review and approval; do not alter hypothesis endpoints by implementation convenience.
5. Continue Phase 2/4 development work that is permitted before later gates, while keeping Phase 3 admission and Phase 5–7 research execution blocked where prerequisites are absent.
6. Update phase and milestone status only when immutable evidence is linked and acceptance criteria are met.
7. Report the 24-hour sprint outcome as engineering/research-readiness progress, not completion of the 18-month research programme.

## 9. Source reference

Controlling source: *Updated LENS DBA Research Proposal — Semantic Preservation, Cryptographic Provenance and Reproducible Evaluation in AI-Driven Information Transformations*, November 2026, submitted 2 December 2026. Relevant locations:
- Research Methodology → Research Design: PDF pages 11–12 of 20 (printed proposal pages 9–10).
- Research Plan and Timeline; nine-phase table and M1–M9: PDF pages 13–15 of 20 (printed proposal pages 11–13).
- Appendix D: Scope Boundaries and Appendix E: Confirmatory Governance and Claim Boundaries: PDF pages 19–20 of 20 (printed proposal pages 17–18).

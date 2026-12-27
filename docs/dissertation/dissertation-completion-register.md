# Dissertation Completion Register

**Register version:** 0.4.0  
**Last reconciled:** 2026-12-27  
**Status:** Initial controlling dashboard proposal; requires approval against the signed/approved dissertation proposal and institutional requirements.  
**Repository:** `XXJanusXX/semantic-provenance` (authoritative dissertation repository)

## 1. Purpose and control rule

This register is the single working control point for dissertation completion. It links manuscript sections, research questions and hypotheses, DSRM work, experiments, datasets, evidence artifacts, approvals and chapter acceptance criteria.

**A manuscript draft, source-code implementation, passing CI run or completed PR does not by itself close a chapter or establish a research finding.** Every completion claim must be supported by the appropriate evidence and approval records.

The register records the state visible in the repository and the supplied dissertation work as of the reconciliation date. Unknown or unavailable evidence is marked `NOT_VERIFIED`, not assumed complete.

## 2. Governing research architecture

### 2.1 Research objectives and questions

| Objective | Research question | Intended completion evidence |
|---|---|---|
| RO1 — Semantic preservation | RQ1: To what extent can structured semantic-preservation measures detect and quantify preservation or loss of task-relevant semantic information across AI-driven transformations? | Versioned representation and invariant definitions; validated measures; independent evaluation and bounded findings. |
| RO2 — Cryptographic provenance and integrity | RQ2: To what extent can canonicalization, content addressing, digital signatures and provenance verification provide reproducible evidence of integrity and traceability across semantic transformation workflows? | Canonicalization and provenance contracts; end-to-end cryptographic tests; condition comparison and bounded findings. |
| RO3 — Reproducible empirical evaluation | RQ3: How can reproducible datasets, benchmark protocols and experimental procedures evaluate the effectiveness, reliability and limitations of semantic-preservation and provenance mechanisms? | Frozen benchmark/protocol, reference-label authority, case-level records, reproducible execution and reviewable analysis. |

RQ3 is methodological and has no separate confirmatory statistical hypothesis.

### 2.2 Hypothesis control

| Hypothesis | Role | Comparison / evaluation | Current disposition |
|---|---|---|---|
| H1 — Semantic fidelity | Sole primary | E1: B3 versus B1; approved semantic-fidelity endpoint and estimand | NOT_EXECUTED; endpoint conflict unresolved |
| H2 — Reconciliation failure | Secondary | E2: B3 versus B1; approved reconciliation-failure definition | NOT_EXECUTED |
| H3 — Semantic-loss detection | Secondary | E3: detector against independent ground truth on prespecified positive semantic-loss boundary cases | NOT_EXECUTED; sole-researcher blinded reference-assessment population and SAP eligibility not frozen |
| H4 — Provenance continuity | Secondary | E4: B4 versus B3 | NOT_EXECUTED |

The exact endpoint operationalisations, estimands, eligibility rules, thresholds, missing-outcome handling, multiplicity and statistical tests are governed by the approved Statistical Analysis Plan (SAP). This register does not amend that plan.

### 2.3 Architecture decisions requiring formal closure

| Decision | Current register status | Required closure evidence |
|---|---|---|
| Three RQs / four hypotheses | PUBLIC_STRUCTURE_DEFINED; proposal crosswalk pending | Approved proposal mapped line-by-line to RO1–RO3, RQ1–RQ3 and H1–H4, with superseded formulations identified |
| SF versus SL primary endpoint | PROPOSAL_RESOLVED_AS_SF; SAP_RECONCILIATION_OPEN | Verify the exact approved SAP matches proposal H1=SF, then reconcile denominator, outcome handling, estimand and analysis across Chapters 1–3, code and plan |
| B5 / DLT | EXPLORATORY_OR_DEFERRED; not a confirmatory hypothesis | Explicit scope decision in approved architecture; any future confirmatory inclusion requires formal protocol revision |
| Chapter structure | SIX_CHAPTER_WORKING_STRUCTURE | Verify against current institutional/Rushford requirements and approved proposal |
| Contribution claims | BOUNDED_WORKING_POSITION | Claim-to-evidence matrix; remove universal/first/unique claims not established by reviewed literature and empirical evidence |

**Working six-chapter structure:**  
1. Introduction  
2. Literature Review  
3. Research Methodology  
4. Framework Design and Implementation  
5. Experimental Evaluation and Results  
6. Discussion, Conclusions and Recommendations

This is the working structure and is not represented as institutionally approved until checked against the controlling requirements.

## 3. Six work packages and exit controls

| Work package | Scope | Exit condition | Current status |
|---|---|---|---|
| WP1 — Freeze dissertation architecture | Proposal crosswalk; SF/SL; B5/DLT; chapter structure; contribution statements | Approved architecture and crosswalk | BLOCKED_BY_DECISIONS |
| WP2 — Complete Chapters 1 and 2 | Introduction; literature archive audit; deduplication/screening; bibliographic verification; critical synthesis; novelty boundary | Chapters 1 and 2 independently reviewed and frozen | DRAFTS_EXIST; REVIEW_AND_SOURCE_AUDIT_OPEN |
| WP3 — Complete Chapter 3 | DSRM; annotation/measurement; eligibility; ethics/privacy/licensing; sampling; SAP | Applicable G1–G5 formally closed and written execution authorization recorded | NOT_CLOSED; AUTHORIZATION_NOT_ESTABLISHED |
| WP4 — Historical Chapter 4 | Recalculate SCI-10/11/13 from case-level data; provenance reconciliation; implementation/cryptographic results; descriptive tables and limitations | Reviewed historical evidence section with complete case-to-source-to-calculation traceability | PARTIALLY_REPRODUCED; RECONCILIATION_OPEN |
| WP5 — Confirmatory evaluation | Authorized E1–E4; descriptive/inferential reports; H1–H4 dispositions; reproducibility and review | All planned confirmatory claims have evidence-backed dispositions | BLOCKED; NOT_AUTHORIZED |
| WP6 — Chapters 5 and 6 | Findings-linked recommendations; answers to each RQ; hypothesis outcomes; limitations; contributions and future research | Six chapters pass final consistency and evidence audit | NOT_STARTED_FOR_CLOSURE |

WP4 and WP5 are distinct: historical fixture reproduction must not be presented as confirmatory evaluation.

## 4. Six-chapter manuscript control

| Chapter | Required content and acceptance criteria | Manuscript status | Evidence status | Chapter closure |
|---|---|---|---|---|
| 1 — Introduction | Context, problem, bounded gap, aim, objectives, RQs, H1–H4, scope, definitions, contribution claims and chapter map; traceable to approved proposal | DRAFT_AVAILABLE (v1.1 working draft) | Architecture decisions and citations require final reconciliation | OPEN |
| 2 — Literature Review | Reproducible search/screening description; deduplicated corpus; verified references; critical synthesis; prior-art comparison; bounded novelty | WORKING_DRAFT_AVAILABLE (v1.0) | Review audit and reference verification remain incomplete | OPEN |
| 3 — Research Methodology | DSRM phases; design/evaluation logic; sampling; dataset eligibility; annotation/adjudication; measures; SAP; ethics/privacy/licensing; reproducibility | WORKING_DRAFT_AVAILABLE (v1.0) | SAP and applicable approvals not frozen/verified | OPEN |
| 4 — Framework Design and Implementation | Architecture, contracts, algorithms, implementation, software verification, historical SCI evidence, provenance reconciliation, limitations | WORKING_DRAFT_AVAILABLE (v1.0) | Historical source-case recalculation and traceability reconciliation remain open; confirmatory work separate | OPEN |
| 5 — Experimental Evaluation and Results | Authorized E1–E4; participant/case flow where applicable; descriptive and inferential results; all null, failed, missing and inconclusive outcomes; H1–H4 dispositions | NOT_ESTABLISHED | Confirmatory execution not authorized or evidenced | OPEN |
| 6 — Discussion, Conclusions and Recommendations | Direct answers to RQ1–RQ3; interpretation of H1–H4; contributions bounded by evidence; limitations; recommendations and future work | NOT_ESTABLISHED | Depends on reviewed Chapter 4/5 evidence | OPEN |

### Chapter acceptance rule

A chapter can be marked `CLOSED` only when:
1. Manuscript review is complete and the accepted version/commit is recorded.
2. Its RQ/objective/hypothesis claims have traceability entries.
3. Every factual or empirical claim has a source or evidence artifact.
4. Contradictions with the proposal, SAP and other chapters are reconciled.
5. Required independent review and institutional checks are recorded.
6. No critical blocker remains for that chapter.

## 5. RQ / hypothesis / experiment traceability

| Research element | Chapter locations | Experiment / evidence | Dependency | Status |
|---|---|---|---|---|
| RO1 / RQ1 | Ch. 1, 2, 3, 4, 5, 6 | Semantic representation, invariant registry, reconciliation and E1–E3 | Stable semantic contracts; approved measurement and annotation protocol; independent ground truth | ENGINEERING_ADVANCING; EMPIRICAL_NOT_EXECUTED |
| RO2 / RQ2 | Ch. 1, 2, 3, 4, 5, 6 | Canonicalization, content addressing, signatures and E4 | Stable semantic records; key/identity and trust lifecycle; approved provenance-continuity measure | ENGINEERING_PARTIAL; EMPIRICAL_NOT_EXECUTED |
| RO3 | Ch. 1, 2, 3, 4, 5, 6 | Benchmark contracts, dataset/ground-truth controls, manifests, analysis and replication | Dataset rights; protocol/SAP freeze; DSRM gates; independent rerun | METHOD_DESIGN_PARTIAL; EMPIRICAL_NOT_EXECUTED |
| H1 | Ch. 1, 3, 5, 6 | E1: B3 vs B1 | SF/SL decision; frozen SAP; authorized eligible dataset; independent review | NOT_EXECUTED |
| H2 | Ch. 1, 3, 5, 6 | E2: B3 vs B1 | Frozen reconciliation-failure definition and SAP | NOT_EXECUTED |
| H3 | Ch. 1, 3, 4, 5, 6 | E3: detector vs independent ground truth | Approved sole-researcher codebook, blinded assessment view, source-evidence ledger, label-population eligibility, positive boundary-case definition and frozen population | NOT_EXECUTED |
| H4 | Ch. 1, 3, 4, 5, 6 | E4: B4 vs B3 | End-to-end provenance implementation and approved continuity endpoint | NOT_EXECUTED |

### 2.4 Reference-label authority — current protocol direction

The reviewed proposal uploaded on 2026-12-27 (20-page Turnitin-rendered copy of the November 2026 proposal) explicitly requires H3 evaluation against independent ground truth on prespecified positive semantic-loss boundary cases (proposal pp. 9–10; Appendix E, p. 17). It allows a documented independent process to validate ground truth if human validation cannot be satisfied (p. 10), but it does not waive independence. Under the researcher's clarified design, the principal researcher is the sole assessor. The reference assessment is procedurally independent of detector predictions and condition outcomes through frozen rules, opaque case IDs, blinded source/target review, a separate label ledger and pre-unblinding freeze. This is not inter-rater agreement, third-party adjudication or external replication. Repeat assessment measures intra-rater repeatability only. The sole-researcher method is now specified in a draft protocol; SAP and institutional review remain outstanding. The evidence classes must remain distinct:

| Label source | Permitted description | Evidence boundary |
|---|---|---|
| Controlled synthetic generator with specified operator and expected semantic effect | Deterministic synthetic oracle labels | Authoritative only for encoded synthetic transformations and invariant outcomes; not real-world ground truth |
| Source-derived cases assessed by the principal researcher under a frozen codebook | Researcher-assigned, source-supported reference labels | Not independent or independently adjudicated ground truth |
| Optional second/external reviewer | Separate robustness assessment | Preserve the original researcher label and reviewer assessment independently |
| Unresolved case | UNKNOWN | Do not force a determinate label |

PR #55 supplied an initial single-researcher direction. The dedicated protocol in PR #61 makes the operational safeguards explicit: freeze/hash the codebook and inventory; mask detector, condition and outcome information; make case-level decisions from permitted source/target evidence; retain an append-only ledger; freeze the ledger before unblinding; and record the controlled join to detector outputs. The design is procedural independence within a sole-researcher study; it does not claim inter-rater reliability or external replication. PR #54's multi-annotator validator remains an optional software feature, not a study requirement.

**Decision for this study's design:** adopt sole-researcher blinded reference assessment as the proposed H3 procedure, documenting that independence is procedural separation from detector and condition outcomes, not a second assessor. Preserve the single-assessor bias limitation, source authority, label provenance, conservative UNKNOWN handling and intra-rater repeatability. This procedure remains provisional until reconciled with the approved SAP and any applicable institutional determination. It does not authorize empirical assessment or execution.

## 6. DSRM and governance control

DSRM remains the approved overarching methodology. The exact phase names, gate definitions and closure evidence must be copied from the controlling approved proposal/protocol; this register must not invent or rename institutional gates.

| Gate / control | Required evidence | Current status |
|---|---|---|
| G1 | Use exact approved G1 definition and its required artefacts | NOT_VERIFIED_CLOSED |
| G2 | Use exact approved G2 definition and its required artefacts | NOT_VERIFIED_CLOSED |
| G3 | Use exact approved G3 definition and its required artefacts | NOT_VERIFIED_CLOSED |
| G4 | Use exact approved G4 definition and its required artefacts | NOT_VERIFIED_CLOSED |
| G5 | Use exact approved G5 definition and its required artefacts | NOT_VERIFIED_CLOSED |
| G6 / confirmatory execution | Formal G1–G5 closure plus explicit written authorization under the approved governance process | BLOCKED; NO_AUTHORIZATION_EVIDENCED |

### Mandatory governance dependencies

- Approved proposal and formal RQ/objective/hypothesis crosswalk.
- Authorised resolution of SF versus SL.
- Approved annotation codebook and adjudication procedure.
- Dataset eligibility, provenance, licensing and access records.
- Applicable ethics/institutional determination and privacy/data-protection controls.
- Sampling and statistical analysis plan freeze.
- B0–B4 condition manifests and configuration freeze.
- Independent ground-truth authority and leakage/contamination controls.
- Independent human/technical review as required by the approved protocol.
- Explicit written authorization before pilot or confirmatory activity where required.

An ethics determination must be recorded accurately; do not assume either approval or exemption. No dataset access, human annotation, pilot or confirmatory activity is authorised by this register.

## 7. Historical evidence ledger — Chapter 4

The following is the bounded historical evidence position carried into this register. Each entry requires a case-level source-data and calculation crosswalk before Chapter 4 historical closure.

| Evidence item | Known historical result | Required reconciliation | Status |
|---|---|---|---|
| SCI-10 v0.2 | 26 fixture cases; 26/26 agreement with declared fixture labels; EQ=6, NEQ=18, IND=2; determinate binary subset=24 | Case-level records, pinned source/manifest, exact calculation, eligibility and fixture-label authority | REPORTED; CASE_LEVEL_RECALCULATION_OPEN |
| SCI-11 v0.1 | 11 fixture cases; 11/11 endpoint agreement; 10,000 bootstrap resamples, seed 20260927 | Case-level reconciliation; explain descriptive fixture uncertainty, not population confidence intervals | REPORTED; CASE_LEVEL_RECALCULATION_OPEN |
| SCI-13 v0.1 | 7 fixture cases; 7/7 endpoint agreement; A/D inconclusive, B/C/E confirmed within fixture | Case-level reconciliation and measurement-provenance review | REPORTED; CASE_LEVEL_RECALCULATION_OPEN |
| Aggregate fixture instances | 44 case instances; not a pooled sample of 44 independent observations | Prevent pooling or independence claims; preserve study/fixture boundaries | BOUNDED |
| Artifact comparisons | 10/10 applicable artifact comparisons byte-identical | Identify exact compared artifacts, procedure and source hashes | RECONCILIATION_REQUIRED |
| Historical reproduction | Same-researcher computational reproduction; pinned source commits; environment differences and incomplete standalone stdout capture | Full execution environment, command/log provenance, dependency and worktree reconciliation | PARTIAL_REPRODUCTION |

Historical fixtures are not confirmatory H1–H4 evidence, do not establish independent ground truth, and do not constitute independent operator replication. Do not convert fixture agreement into population performance claims.

## 8. Repository implementation and PR evidence ledger

The authoritative repository is `XXJanusXX/semantic-provenance`. The following PRs are implementation evidence only. PR state must be refreshed before any integration decision.

| Work package / artifact | Branch or PR | Known status at register creation | What it establishes / does not establish |
|---|---|---|---|
| WP1 semantic contract hardening | [PR #36](https://github.com/XXJanusXX/semantic-provenance/pull/36) | Open draft; exact-head CI passed; independent review pending | Typed paths and record integrity engineering; no empirical validation |
| WP2 invariant registry/reconciliation | [PR #40](https://github.com/XXJanusXX/semantic-provenance/pull/40) | Open draft; exact-head CI passed; independent review pending | Applicability and reconciliation software contract; no approved endpoint change |
| WP3 case-level measurement | [PR #45](https://github.com/XXJanusXX/semantic-provenance/pull/45) | Open draft; exact-head CI passed; independent review pending | Case-level prototype accounting; does not resolve SF/SL or amend SAP |
| WP4 extraction adapters | [PR #46](https://github.com/XXJanusXX/semantic-provenance/pull/46) | Open draft; exact-head CI passed; independent review pending | Injected ontology/model candidate interfaces; candidate outputs are not ground truth |
| WP5 validation readiness | [PR #54](https://github.com/XXJanusXX/semantic-provenance/pull/54) | Open draft; refresh exact-head CI before acceptance | Annotation and partition validators; two-annotator minimum is a software option, not an approved protocol assumption |
| Reference-label procedure alignment | [PR #55](https://github.com/XXJanusXX/semantic-provenance/pull/55) | Open draft; not integrated | Sole-researcher source-supported labels and intra-rater repeat assessment do not, by themselves, satisfy proposal H3's independent-ground-truth requirement; may be retained only as a component with independent validation |
| Condition execution evidence envelope v0.2 | [PR #57](https://github.com/XXJanusXX/semantic-provenance/pull/57) | Open draft; exact-head push and PR workflows passed | Structural record for COMPLETED/FAILED/NOT_RUN, artefact digests, condition bindings and retry lineage; does not authenticate artifact bytes or authorize experiments |
| B0 synthetic reference runner v0.1 | [PR #58](https://github.com/XXJanusXX/semantic-provenance/pull/58) | Open draft; exact-head push and PR workflows passed | Reconciles registered synthetic source/target fixtures; not a live B0 transformation, not a determinism result and not confirmatory evidence |
| Dissertation completion register | [PR #56](https://github.com/XXJanusXX/semantic-provenance/pull/56) | Open draft based on main; superseded by this v0.2 refresh | Initial dashboard version; requires review and approval |

**Integration topology:** the repository currently uses both main-based self-contained increments and dependency-stacked PRs (including #55, #57 and #58). The architecture clarification on this branch states that a PR should be stacked when it consumes unmerged shared contracts; a self-contained PR may target main. This clarification itself requires review before becoming the controlling policy.

## 9. Required status fields

Every chapter, experiment, dataset and work package must maintain these six independent status dimensions. A single overall status must not conceal a blocker in another dimension.

| Field | Allowed values | Meaning |
|---|---|---|
| `manuscript_status` | NOT_STARTED, DRAFT, IN_REVIEW, REVISION_REQUIRED, FROZEN | State of the written chapter/artifact only |
| `evidence_status` | NOT_STARTED, PLANNED, IN_PROGRESS, PARTIAL, REPRODUCED, INDEPENDENTLY_REVIEWED, ACCEPTED | State of supporting evidence; specify evidence IDs |
| `methodology_status` | NOT_DEFINED, DRAFT, UNDER_REVIEW, FROZEN, DEVIATION_RECORDED | State of protocol, measures and analysis design |
| `approval_status` | NOT_REQUIRED_CONFIRMED, NOT_REQUESTED, PENDING, APPROVED, DECLINED, EXEMPTION_CONFIRMED, NOT_VERIFIED | Formal governance/institutional status; record authority and evidence |
| `repository_status` | NOT_TRACKED, LOCAL, BRANCH, PR_OPEN, CI_PASS, REVIEWED, MERGED, TAGGED | Software/document integration state; CI_PASS is not research acceptance |
| `chapter_closure_status` | NOT_ASSESSED, OPEN, BLOCKED, READY_FOR_REVIEW, CLOSED | Chapter acceptance state after all relevant dimensions are assessed |

### 9.1 Initial status snapshot

| Workstream | manuscript_status | evidence_status | methodology_status | approval_status | repository_status | chapter_closure_status |
|---|---|---|---|---|---|---|
| Chapter 1 | DRAFT | PARTIAL | DRAFT | NOT_VERIFIED | WORKING_DRAFT_OUTSIDE_REPO | OPEN |
| Chapter 2 | DRAFT | PARTIAL | DRAFT | NOT_VERIFIED | WORKING_DRAFT_OUTSIDE_REPO | OPEN |
| Chapter 3 | DRAFT | PARTIAL | DRAFT | NOT_VERIFIED | WORKING_DRAFT_OUTSIDE_REPO | BLOCKED |
| Chapter 4 historical | DRAFT | PARTIAL | DRAFT | NOT_VERIFIED | PR_EVIDENCE_OPEN | OPEN |
| Chapter 4 confirmatory | NOT_STARTED | NOT_STARTED | DRAFT | NOT_VERIFIED | PR_EVIDENCE_OPEN | BLOCKED |
| Chapter 5 | NOT_STARTED | NOT_STARTED | NOT_FROZEN | NOT_VERIFIED | NOT_TRACKED | BLOCKED |
| Chapter 6 | NOT_STARTED | NOT_STARTED | NOT_FROZEN | NOT_VERIFIED | NOT_TRACKED | BLOCKED |
| Formatting | IN_PROGRESS | NOT_APPLICABLE | NOT_APPLICABLE | INSTITUTIONAL_RULES_NOT_VERIFIED | NOT_TRACKED | OPEN |

The labels above are a conservative initial snapshot, not assertions that the institution has granted or denied any approval. Replace them only when source evidence is indexed.

## 10. Dataset and experiment register

| Item | Intended role | Eligibility / authority | Current status |
|---|---|---|---|
| IN22-Gen candidate | Candidate empirical source | Licensing, access, relevance, representativeness and eligibility must be documented | CANDIDATE_ONLY; NOT_ADMITTED |
| IN22-Conv candidate | Candidate empirical source | Same requirements; do not infer admission from prior mention | CANDIDATE_ONLY; NOT_ADMITTED |
| Historical SCI-10/11/13 fixtures | Software/historical reproduction | Fixture provenance and declared labels; not independent population ground truth | HISTORICAL_FIXTURE_ONLY |
| Future development set | Adapter/invariant development | Rights, eligibility, source grouping and separation from validation/held-out | NOT_FROZEN |
| Future validation set | Protocol/threshold development as approved | No contamination with held-out; protocol defines permitted use | NOT_FROZEN |
| Future held-out set | Confirmatory evaluation | Prospective freeze, access controls, source-group separation and authorization | NOT_ADMITTED; NOT_AUTHORIZED |

No sample-size target is established by this register. Earlier feasibility targets must not be represented as approved sample sizes.

### 10.1 New synthetic execution tooling

PR #57 introduces a versioned v0.2 execution evidence envelope. It captures execution status, timestamps, source revision, dataset/environment/configuration digests, runner identity, artifacts and their SHA-256 references, condition-specific model/ontology/LENS/provenance bindings, and retry lineage. Schema validity is structural only: it does not verify the artifact bytes at their locators, establish source authority, admit a dataset, approve SAP or authorize execution. B5 is constrained to non-confirmatory records.

PR #58 introduces a B0 synthetic reference runner. Its declared result fields set `confirmatory=False`, `execution_authorized=False` and `transformation_executed=False`. It validates and reconciles pre-registered synthetic source/target pairs. This is not an executed live direct-transformation baseline and must not be reported as E1 evidence or as determinism performance.

Neither PR changes RQs, hypotheses, endpoints, estimands, SAP, B0–B5 definitions or execution authorization.

## 11. Evidence artifact index

Populate this index with immutable identifiers and links. Do not record an artifact as accepted until its content, provenance and review are verified.

| Artifact class | Minimum metadata |
|---|---|
| Proposal and approval | Exact version, approval date/authority, file hash, section/page references |
| SAP and protocol | Version, freeze date, owner, approval evidence, hash, amendments/deviations |
| Annotation/reference-label materials | Codebook version, label authority, researcher assessment records, synthetic oracle manifest, repeat-assessment and append-only correction history, access controls |
| Dataset | Dataset/version ID, licence, source, access authority, eligibility decision, transformation history, hash |
| Benchmark case | Case ID, source-group ID, partition, condition, invariant registry version, explicit reference-label authority and evidence references |
| Execution | Immutable commit, environment/container digest, dependency lock, command, timestamps, stdout/stderr, exit code |
| Measurement | Case-level input/output, schema version, calculation implementation, denominator and missing/unknown accounting |
| Statistical report | SAP version, analysis code commit, input manifest, output hash, deviations and reviewer |
| CI / software | PR, exact head SHA, workflow run URL, job result, test report, reviewer |
| Manuscript | Chapter version, source commit/file hash, reviewer, corrections and closure decision |

## 12. Chapter-specific acceptance checklists

### Chapter 1 — Introduction
- [ ] Approved proposal crosswalk signed/recorded.
- [ ] RO1–RO3, RQ1–RQ3 and H1–H4 consistent across all controlling documents.
- [ ] SF/SL endpoint decision reflected consistently.
- [ ] B5/DLT and exploratory scope stated accurately.
- [ ] Contribution statements bounded by literature and evidence.
- [ ] All in-text citations and references verified.
- [ ] Independent chapter review completed.

### Chapter 2 — Literature Review
- [ ] Literature archive inventoried and deduplicated.
- [ ] Search strategy, sources, dates and screening decisions documented.
- [ ] Inclusion/exclusion log and source-level eligibility retained.
- [ ] DOI, author, title, year, venue and APA 7 metadata verified.
- [ ] Critical synthesis compares methods, evidence and limitations.
- [ ] Novelty boundary reconciled with prior art; no unsupported first/unique claims.
- [ ] Gaps tied explicitly to objectives and RQs.
- [ ] Independent review completed.

### Chapter 3 — Research Methodology
- [ ] Approved DSRM mapping reproduced exactly.
- [ ] Research design and condition mapping reviewed.
- [ ] SF/SL endpoint and all estimands resolved by authorised owner.
- [ ] Independent H3 ground-truth process, codebook, source/oracle authority, detector-output blinding and any repeat-assessment procedure approved.
- [ ] Dataset eligibility, sampling and source grouping frozen.
- [ ] Applicable ethics/privacy/licensing determinations recorded.
- [ ] Statistical tests, thresholds, missingness, multiplicity and sample size approved.
- [ ] SAP and protocol version frozen and hashed.
- [ ] G1–G5 closure evidence indexed.
- [ ] Explicit authorization recorded before applicable execution.

### Chapter 4 — Framework Design and Implementation
- [ ] Architecture and contracts trace to RQ1/RQ2.
- [ ] Implementation versions and design decisions recorded.
- [ ] Software tests and CI results tied to immutable commits.
- [ ] Cryptographic claims limited to demonstrated end-to-end properties.
- [ ] SCI-10/11/13 case-level data reconciled and recalculated.
- [ ] Measurement-provenance chain complete.
- [ ] Historical fixture results separated from confirmatory evidence.
- [ ] Limitations and negative/inconclusive results reported.
- [ ] Independent technical/research review completed.

### Chapter 5 — Experimental Evaluation and Results
- [ ] Confirmatory authorization and frozen protocol verified.
- [ ] E1–E4 executed only under approved conditions.
- [ ] Dataset/case flow, exclusions and deviations reported.
- [ ] Complete case-level results and denominators preserved.
- [ ] Descriptive and inferential outputs reproducible.
- [ ] H1–H4 dispositions follow the frozen SAP.
- [ ] Negative, null, failed, missing and inconclusive outcomes included.
- [ ] Independent rerun/review completed as required.

### Chapter 6 — Discussion, Conclusions and Recommendations
- [ ] RQ1 answer directly tied to measured semantic results and limits.
- [ ] RQ2 answer directly tied to cryptographic/provenance results and limits.
- [ ] RQ3 answer directly tied to reproducibility evidence.
- [ ] H1–H4 dispositions accurately stated; no hypothesis inferred from CI.
- [ ] Contributions separated into demonstrated, designed and proposed.
- [ ] Recommendations trace to actual findings.
- [ ] Limitations, validity threats and generalisability bounded.
- [ ] Future work distinguished from completed research.
- [ ] Cross-chapter and citation audit completed.

## 13. Formatting and submission control

Formatting is a parallel production workstream, not evidence of research closure.

- [ ] Confirm current institutional/Rushford formatting guide and submission checklist.
- [ ] Confirm title page, declaration, abstract, acknowledgements and contents requirements.
- [ ] Verify heading hierarchy, pagination, tables, figures and captions.
- [ ] Verify APA 7 citations and reference list consistency.
- [ ] Verify appendices, ethics/data statements and required supporting materials.
- [ ] Run final document-wide consistency, spelling and accessibility checks.
- [ ] Archive exact submission PDF and editable source with checksums.

## 14. Register update protocol

1. Update the register in the same PR that changes a material dissertation artifact, or in a dedicated documentation PR.
2. Every status change must cite an immutable evidence artifact, commit, PR, approval record or reviewer decision.
3. Record owner, date, prior status, new status, rationale and dependency.
4. Never infer approval from silence, CI success, PR mergeability or a manuscript draft.
5. Keep planned, executed, reproduced, independently reviewed and accepted states distinct.
6. Preserve historical values; do not overwrite a prior result without an auditable correction note.
7. Review the register at each DSRM review and before any chapter is declared frozen.
8. Refresh GitHub PR/CI state before reporting repository status; this document's PR snapshot is a dated baseline, not a live feed.

### Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-27 | Initial six-chapter, three-RQ/four-H, DSRM, experiment, evidence and approval control register. |
| 0.2.0 | 2026-12-27 | Refreshed PR ledger; recorded sole-researcher reference-label proposal, synthetic oracle distinction, B0 reference runner, execution evidence envelope and proposed mixed PR topology policy. |
| 0.3.0 | 2026-12-27 | Reconciled against the uploaded reviewed proposal: H3 retains independent ground truth; sole-researcher labels and intra-rater repeat assessment alone are insufficient; H1 SF is the sole primary endpoint; H2 RFR and H4 PC comparisons and B5 deferral confirmed. |
| 0.4.0 | 2026-12-27 | Applied user clarification: sole researcher performs H3 reference assessment with procedural independence from detector/condition outcomes; added explicit blind workflow, source-evidence ledger, unblinding control, source/oracle strata and repeatability limits. Pending SAP/institutional reconciliation. |

## 15. Immediate critical path

1. Index the reviewed proposal and its approval metadata; reconcile its H1=SF primary endpoint with the exact approved SAP and verify the SAP freeze/approval record.
2. Confirm B5/DLT and six-chapter scope with the authorised academic/research owner.
3. Complete Chapters 1–2 source/reference and novelty audit.
4. Close Chapter 3 protocol, dataset, annotation, statistical and applicable approval dependencies; record G1–G5 evidence and authorization.
5. Recalculate historical SCI-10/11/13 from original case-level source data and reconcile measurement provenance for Chapter 4.
6. Only after formal authorization, execute E1–E4 and prepare Chapter 5.
7. Complete Chapter 6 from the actual evidence-backed outcomes.
8. Run the final six-chapter, reference, formatting and submission audit.

**Current controlling conclusion:** the reviewed proposal fixes H1's primary endpoint as SF and requires independent ground truth for H3; software implementation and synthetic execution tooling are advancing; historical fixture evidence remains bounded and partly reconciled; the approved SAP and H3 independent-validation process remain unresolved; confirmatory research is not ready or authorized on the evidence currently indexed. Dissertation completion must be measured against this register's manuscript, evidence, methodology, approval, repository and chapter-closure dimensions independently.


## 16. Architecture reconciliation audit — 2026-12-27

### 16.1 Source availability and authority

The public repository currently contains the three-question/four-hypothesis architecture in its research objectives, questions, hypotheses, contribution and boundary documents. These are coherent public research descriptions, but their presence in `main` does not itself establish that they are the formally approved proposal or an institutionally approved SAP.

The controlling approved proposal and a frozen/approved SAP, including their exact version identifiers and approval records, were not available in the repository source tree during this audit. Prior dissertation-work records identify a November 2026 proposal draft/review with three RQs and four hypotheses, but no exact approved version, approval authority or signed approval record has been established. Accordingly, the proposal crosswalk remains **NOT VERIFIED AS FORMALLY APPROVED**.

### 16.2 SF versus SL

The reviewed proposal explicitly designates Semantic Fidelity (SF) as the H1 primary endpoint and sole primary inferential comparison (pp. 9–10). The proposal-level choice is therefore **RESOLVED AS SF**. The earlier concern arose from historical SAP text that used Semantic Loss (SL); the exact controlling SAP and its approval/freeze record still require verification.

For the current working architecture:
- H1 remains the sole primary hypothesis.
- SF is the proposal-defined primary endpoint.
- SF and SL may be complementary only under a fixed, fully specified denominator and outcome treatment; `SL = 1 - SF` must not be assumed to resolve differences in missing, unknown, introduced, not-applicable or indeterminate outcomes.
- No code, chapter or register should silently redefine the endpoint or denominator.
- The remaining blocker is **SAP RECONCILIATION AND APPROVAL VERIFICATION**, not an unresolved proposal choice.

Required evidence: exact SAP version and approval/freeze record; confirmation that it matches H1=SF; a signed specification of the primary estimand, denominator, treatment of all statuses, comparison direction, analysis method and multiplicity/missingness rules. Then reconcile every dependent chapter, experiment manifest, metric implementation and analysis script.

### 16.3 B5 / DLT

The public research-questions document explicitly places distributed-ledger anchoring among supporting or exploratory investigations unless the protocol is formally revised. Earlier proposal material describes B5 as LENS plus DLT and Appendix E as exploratory, while older gate/SAP records have deferred or incompletely specified B5.

Therefore, this register retains B5/DLT as **EXPLORATORY / DEFERRED FROM CONFIRMATORY H1–H4** pending an authoritative approved scope decision. It is not added as a hypothesis or confirmatory experiment. Any change to confirmatory status requires formal proposal/protocol/SAP amendment and approval before execution.

### 16.4 DSRM gate definitions

The repository does not contain the controlling approved proposal's exact DSRM G1–G6 (or any extended G1–G8) definitions and acceptance evidence. Prior notes confirm the safeguard that G6/confirmatory execution cannot proceed until the prerequisite gates are closed and explicit written authorization is recorded; they do not supply the approved verbatim gate definitions or closure records.

The register therefore preserves the gate labels as tracking placeholders only. Do not invent gate meanings, infer closure from implementation, or authorize G6. Import the exact definitions and evidence requirements from the approved controlling document when it is indexed.

### 16.5 Integration topology

The current public architecture policy describes stacked RQ1→RQ2→RQ3 dependencies. WP1–WP5 implementation PRs were instead opened against `main`. This is a repository process inconsistency. PR #56 records it as a blocker; it does not change the policy. Before integration, the repository owner/research lead must approve one topology and document how dependent contracts and PR diffs will be reconciled.

### 16.6 PR #56 validation update

- PR #56 exact head: `0a9d25c830d135f618a58e3b336084498c325443`.
- Pull-request workflow run #52108005652 completed successfully.
- Push-event workflow lookup returned no run for that exact head; the successful pull-request workflow is the CI evidence recorded here.
- PR remains open, draft and unmerged; independent review is pending.

### 16.7 Architecture closure decision

**WP1 is not closed.** The public architecture is internally coherent at the 3RQ/4H level, but formal proposal approval, SF/SL SAP resolution, exact DSRM gate definitions and B5/DLT approval status are not evidenced by the authoritative documents currently indexed. The next controlling action is to obtain and index the exact approved proposal and SAP with their approval records, then produce a signed crosswalk and decision log. Until then, maintain the current public architecture as a working baseline only and preserve all execution safeguards.


## 17. Reconciliation against reviewed proposal — 2026-12-27

### 17.1 Source record

A reviewed proposal was supplied in this conversation as a 20-page Turnitin-rendered PDF of `Updated_LENS_DBA_Research_Proposal_Reviewed.docx`, dated November 2026 in its title page. It is now indexed as the proposal text used for this reconciliation. The upload itself does not include a separate signed approval letter, institutional decision, or approved SAP. Therefore, its content is treated as the reviewed proposal baseline supplied by the researcher; formal approval metadata and SAP authority remain to be indexed.

### 17.2 Confirmed research architecture

The proposal states:
- One overarching research question: potential for integrating semantic preservation and cryptographic provenance within reproducible frameworks.
- Three specific research questions (RQ1–RQ3) and three objectives (RO1–RO3).
- H1 is the sole main/primary hypothesis; H2–H4 are secondary.
- H1: B3 versus B1 semantic fidelity (SF).
- H2: B3 versus B1 reconciliation failure rate (RFR).
- H3: semantic-loss detector against independent ground truth on prespecified positive boundary cases.
- H4: B4 versus B3 provenance continuity (PC).
- RQ3 is addressed through reproducible datasets, protocols and procedures and does not require a separate hypothesis.
- B0 and B2 are diagnostic/supporting; B5 is optional/deferred and outside the four-hypothesis confirmatory design.

### 17.3 Primary endpoint

The proposal explicitly identifies SF as the H1 primary endpoint and sole primary inferential comparison (pp. 9–10). This resolves the proposal-level endpoint choice. The exact approved SAP must still be checked for consistency, including its formal approval/freeze status, denominator, treatment of UNKNOWN/INDETERMINATE/INTRODUCED/NOT_APPLICABLE, missingness and inferential procedure. Until the SAP is reconciled, no confirmatory analysis may run. The register should not continue describing the proposal itself as ambiguous between SF and SL.

### 17.4 H3 ground-truth requirement

The proposal repeatedly requires independent ground truth for H3 (pp. 5, 10 and 17). It states that human validation may be used; if the human-validation conditions cannot be satisfied, an independent, documented process to validate ground truth is to be used (p. 10). It further states that detector evaluation must use ground truth established independently of detector output (p. 10).

Therefore:
- A sole-researcher label set is not, by itself, independent ground truth.
- Repeat assessment by the same researcher is intra-rater consistency, not independent validation.
- A synthetic oracle is authoritative only for the transformations and expected outcomes encoded by its generator; it does not establish real-world ground truth or replace the H3 validation of the prespecified positive boundary-case population.
- PR #55 can supply a source-supported initial annotation and audit trail, but requires a separately documented independent validation step to satisfy the proposal's H3 requirement.
- The proposal does not mandate exactly two annotators; PR #54's two-annotator software validation rule must not be misrepresented as a proposal requirement.
- Any change to the independent-ground-truth requirement needs authorised protocol/proposal amendment before confirmatory execution.

### 17.5 Other scope and method boundaries

- B5/DLT remains optional/deferred and outside H1–H4 confirmatory design. DLT superiority is not a research claim.
- Dravidian language evaluation is conditional on protocol permission, data quality and annotation quality; any language-specific generalisation is bounded to sampled tasks, datasets and languages.
- Agent-to-agent interactions and DLT workloads are not assumed to be used for validation.
- The proposal describes the methodology as Design Science Research, with quantitative controls and focused evaluation. The dissertation's detailed DSRM phase/gate mapping must be traceable to the approved protocol and must not be invented from generic DSRM templates.
- The proposal describes a four-stage overall research sequence (development, pilot, execution and thesis synthesis) and an approximately 18-month plan; these are not a substitute for formal DSRM gate closure or written execution authorization.

### 17.6 Updated controlling conclusion

The proposal baseline supports the three-RQ/four-H structure, H1 SF as the primary endpoint, B3-vs-B1 H1/H2 comparisons, H3 independent ground truth, B4-vs-B3 H4 comparison, and B5/DLT deferral. The remaining critical protocol dependency is to obtain and reconcile the exact approved SAP and approval record, plus define an sole-researcher blinded H3 reference-assessment process. The uploaded proposal does not authorize dataset admission, human recruitment, pilot execution or confirmatory execution.


## 18. Sole-researcher reference validation clarification — 2026-12-27

The researcher has explicitly designated the principal researcher as the sole assessor and reference-label authority. The intended independence is **procedural independence from detector predictions, model/condition outcomes and hypothesis results**. It is achieved through a frozen inventory and decision rules, opaque case identifiers, a blind source/target assessment view, a separate reference-label ledger, ledger freeze/hash before unblinding, and a controlled post-freeze join to detector results.

The repository protocol is `docs/rq1-sole-researcher-reference-validation-protocol-v0.1.md` (proposed in PR #61). The codebook, benchmark design, H3 statement, readiness matrix, boundaries, dissertation traceability matrix and README have corresponding updates on the same branch.

The sole-researcher method does not claim inter-rater agreement, third-party adjudication, or independent external replication. Intra-rater repeat assessment is reported only as repeatability. Source-derived labels are limited to the named source record and permitted context; deterministic synthetic oracle labels are a separate stratum limited to the generator/operator specification. The frozen SAP must state which strata enter H3 and how they are reported.

This is a provisional procedural specification, not an authorization. No dataset acquisition, annotation exercise, pilot, or confirmatory execution is authorized by this PR. SAP alignment, institutional determination and applicable execution gates remain separate.

| Control | Current position |
|---|---|
| Sole assessor | Design decision recorded; principal researcher |
| Detector/condition blinding | Specified in protocol and codebook; not yet empirically exercised |
| Source/target evidence ledger | Schema/procedure specified; no empirical label ledger exists |
| Synthetic oracle stratum | Separate, generator-bounded stratum; no admitted benchmark |
| Source-derived stratum | Sole-researcher assessed; no source cases acquired/admitted |
| Intra-rater repeatability | Required design element; subset/washout not frozen |
| SAP population and analysis | Not frozen/verified |
| Institutional determination and execution authorization | Not evidenced; no empirical execution authorized |

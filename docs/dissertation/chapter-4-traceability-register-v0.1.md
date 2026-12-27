# Chapter 4 Traceability Register v0.1

**Audit date:** 2026-12-27  
**Status:** Controlled draft; maintained alongside the Chapter 4 evidence consolidation ledger.  
**Owner:** Dissertation researcher  
**Repository:** [semantic-provenance](https://github.com/XXJanusXX/semantic-provenance)  
**Purpose:** Trace every Chapter 4 subsection and material claim to its research question/hypothesis, experiment, dataset, analysis method, source artifacts, evidence class, current status and closure condition.

> **Authority and stop rule.** This register is a control ledger, not an approved protocol, ethics determination, SAP, dataset admission, pilot authorization or confirmatory authorization. Follow the approved Design Science Research Methodology (DSRM) as the overarching methodology. DSRM gates, Chapter 4 subsection gates, LENS experiment gates and repository PR/CI states are separate control systems. No DSRM G6 confirmatory execution may begin until DSRM G1–G5 are closed with explicit, documented authorization.

## 1. Status vocabulary and evidence rules

| Status | Meaning |
|---|---|
| Draftable — qualified | A bounded historical or engineering account can be written with explicit limitations and source links. |
| Partial | Some supporting evidence exists, but a material verification, independence, completeness or integration criterion is missing. |
| Blocked | The required evidence, decision, approval or authorized execution is absent. |
| Not executed | The experiment has not been run under the current confirmatory programme. |
| Deferred | Deliberately outside the current core confirmatory programme. |
| Verified — artifact only | The referenced bytes/identity have been checked; no scientific conclusion follows automatically. |
| Closed | All stated acceptance criteria are met and the closure record is linked. |

Evidence classes must not be conflated:

1. **Historical bounded result:** completed prior fixture/programme observations within their declared scope.
2. **Engineering verification:** tests, CI, schemas, software and cryptographic integrity checks.
3. **Confirmatory evidence:** authorized execution under admitted data, independent labels, frozen conditions and approved SAP.
4. **Independent replication:** an independent operator/environment rerun with reconciled outputs.
5. **Artifact provenance verification:** Git object identity and raw-byte digest verification only.

A successful CI run is engineering evidence. A SHA-256 match proves byte identity relative to the stated digest, not the correctness of the underlying measurement or conclusion. Missing evidence is recorded as missing/unverified, never as passed.

## 2. Chapter 4 subsection-to-evidence traceability

| Chapter 4 subsection / claim family | RQ / hypothesis | Experiment / condition | Dataset / unit | Analysis method | Canonical repository evidence | Evidence class / present status | Closure condition |
|---|---|---|---|---|---|---|---|
| 4.1 Research design, DSRM and experimental logic | RQ1–RQ3; H1–H4 | E0; B0–B4 design | Approved proposal, protocol, condition definitions | DSRM phase/gate mapping; design rationale; protocol-to-implementation conformance | `docs/research-protocol-readiness-v0.1.md`; `docs/research/research-questions.md`; `docs/research/research-hypotheses.md`; PR #11 | Draftable — qualified; protocol remains draft | Index controlling proposal/version and approval provenance; reconcile old/new RQ-Hypothesis architecture; record signed/approved protocol and condition conformance |
| 4.2 Artifact and implementation architecture | RQ1–RQ3 | E0; implementation across B1/B3/B4; B5 deferred | Source code, schemas, manifests, synthetic fixtures | Requirements traceability; component tests; integration tests; deterministic verification | `docs/implementation/rq1-semantic-contracts-v0.3.md`; `docs/implementation/rq2-cryptographic-provenance-v0.1.md`; `docs/implementation/rq3-reproducible-evaluation-v0.1.md`; PR #11; PR #27–#29 | Partial engineering evidence | Review and integrate required implementation; verify release candidate and end-to-end B0–B4 capability; retain exact commit and CI report |
| 4.3 Historical SCI-10 v0.2 | Historical RQ1 relevance; not current H3 support | SCI-10 v0.2; bounded fixture; not E1/E3 confirmatory | 26 cases; EQ=6, NEQ=18, IND=2; fixture tags 13 PILOT / 6 EXPANSION / 7 HELD_OUT | Descriptive counts; agreement accounting; binary metrics on 24 determinate cases only | Provenance register `evidence/external/universal-language/lens-evidence-provenance-v1.0.json`; raw-byte report `evidence/external/universal-language/raw-byte-verification-report-2026-12-27.json`; full source links recorded in PR #18 ledger Sections 12–15 | Draftable — qualified historical bounded result; seven registered artifacts have byte-level verification | Retain all 26 cases and 2 IND; report binary metrics only on the declared 24 determinate subset; attach a case-level metric recomputation and label-provenance audit; complete prospective contamination/leakage audit before any held-out claim |
| 4.4 Historical SCI-11 v0.1 composition observations | Historical RQ1/RQ3 relevance; not H1 support or completed E5 | SCI-11 v0.1; 11-case transformation-chain fixture | 11 cases; fixture and raw result inventory | Descriptive endpoint summaries; 10,000-resample bootstrap as fixture-level descriptive uncertainty | Provenance register; raw-byte report; source analysis artifact and closure references in PR #18 ledger | Draftable — qualified historical bounded diagnostic; artifact identity verified for fixture/results/analysis | Recompute estimates from case-level data; verify endpoint definitions, resampling unit, seed and script; preserve intervals as descriptive fixture summaries, not population CIs |
| 4.5 Historical SCI-13 v0.1 boundary/failure observations | Historical RQ1/RQ3 relevance; not independent H3 oracle evaluation | SCI-13 v0.1; 7-case boundary fixture | Seven cases, boundary classes A–E | Descriptive boundary-family classification and endpoint agreement | Provenance register; raw-byte report; execution and reconciliation/package commit references in PR #18 ledger | Draftable — qualified; provenance review status remains recorded as pending in source manifest | Verify class decisions, thresholds, measurement provenance and two distinct commit references; preserve A and D as inconclusive and B/C/E as confirmed only within this fixture |
| 4.6 Engineering, correctness and security validation | RQ1–RQ3 implementation support; no direct hypothesis support | E0; synthetic/adversarial tests | Synthetic test fixtures and software inputs | Unit/integration tests, schema validation, static analysis, adversarial negative tests, CI | PR #11; correctness-hardening files and tests; PR #27–#29 knowledge-graph checks | Partial engineering evidence | Exact-head CI success; code review; documented coverage and limitations; integrated mainline release; do not report as scientific performance |
| 4.7 Provenance, integrity and knowledge-graph capabilities | RQ2; supports design rationale for H4 only | E0/E4 readiness; B4 capability; KGE-14 | Synthetic records, graph revisions, temporal assertions and provenance fixtures | Digest recomputation, canonicalization checks, signature/trust lifecycle tests, structural/temporal invariant checks | PR #11; PR #18 external provenance register/verifier; PR #29 | Partial engineering evidence; 7/7 artifact byte checks reported for external SCI bundle | Verify the full B4–B3 condition comparison on admitted cases; demonstrate signing/key identity lifecycle where claimed; verify end-to-end provenance manifests; close independent review |
| 4.8 Reproducibility infrastructure and protocol readiness | RQ3 | E0/E6; B0–B4 manifests | Dependency lock, container image, source/data manifests, operator/environment records | Determinism checks, preflight validation, environment identity, independent rerun reconciliation | PR #11; `replication/`; `replication_preflight.py`; PR #18 provenance verifier and report | Partial; no independent operator reproduction established | Exact dependency lock and hashes; immutable image digest; source/data manifests; frozen execution command; independent operator rerun and reconciliation |
| 4.9 Historical/engineering synthesis and limitations | RQ1–RQ3; H1–H4 must remain unevaluated | SCI-10/11/13; E0–E8 status | Historical fixtures, implementation records, current governance artifacts | Evidence-class synthesis; claim-evidence audit; limitation and deviation accounting | This register; PR #18 Chapter 4 ledger; E0–E8 readiness documents on PR #11 branch | Partial; qualitative/quantitative integration not yet established | Complete claim-by-claim review; reconcile discrepancies; include null, negative, inconclusive and missing evidence; approved mixed-methods integration evidence if required |
| 4.10 Confirmatory H1 evaluation | RQ1 / H1 primary | E1; paired B3 vs B1 | Admitted eligible source cases; paired experimental units | Frozen primary SF estimand and SAP-specified paired analysis (method not selected here) | Protocol draft; SAP contract implementation; no confirmatory result artifact identified | Blocked — not executed | Resolve SF-vs-SL authority; approved protocol/SAP; eligible admitted data; independent labels as required; sample-size justification; G1–G5 closure and explicit G6 authorization; matched run manifests; execute and analyse exactly per freeze |
| 4.11 Confirmatory H2 evaluation | RQ1 / H2 secondary | E2; paired B3 vs B1 | Same eligible paired cases or approved H2 population | Failure-rate estimand and approved SAP method | Protocol draft; `sap_contract.py`; no confirmatory result artifact identified | Blocked — not executed | Freeze failure definition, denominator, estimand, missingness and multiplicity; obtain approvals and G1–G5 closure; authorized paired execution |
| 4.12 Confirmatory H3 detector evaluation | RQ1 / H3 secondary | E3; detector vs independent oracle | Independent held-out positive semantic-loss cases with adjudicated labels | Prespecified sensitivity/precision or approved detection metric; CI and threshold from SAP | SCI-10 historical fixtures are not independent oracle; annotation codebook and vote schemas in PR #11 branch | Partial engineering/historical diagnostics; confirmatory evaluation blocked | Approved codebook, independent blind annotations, third-person adjudication, positive-case definition, contamination-safe holdout, sample-size/precision rationale and authorized execution |
| 4.13 Confirmatory H4 provenance evaluation | RQ2 / H4 secondary | E4; B4 vs B3 | Admitted matched cases with declared trust/key assumptions | Frozen provenance-continuity outcome and SAP-specified paired comparison | Provenance implementation docs; B4 manifests and synthetic tests on PR #11 branch | Partial engineering; empirical comparison not executed | Demonstrate B4 adds the declared provenance controls over B3; freeze continuity definition, key/trust lifecycle and comparison; authorize and execute matched B4/B3 benchmark |
| 4.14 E5 multi-stage and boundary extension | Supporting RQ1/RQ3; no independent hypothesis | E5; multi-stage transformations | Expanded independently labelled transformation chains | Stage-level semantic drift and accumulation analysis under approved protocol | SCI-11 and SCI-13 historical diagnostics; proposed E5 readiness references | Partial historical diagnostics; E5 not closed | Expanded cases, independent stage-level labels, source-family coverage, frozen endpoint and complete manifests |
| 4.15 E6 reproducibility and practitioner evaluation | RQ3 | E6; independent replication; practitioner evaluation only if approved | Frozen benchmark package and independent environment; approved practitioner sample if applicable | Exact rerun reconciliation; approved qualitative/quantitative practitioner analysis | Replication preflight and evidence tooling; no independent rerun record identified | Incomplete | Independent operator/environment rerun with matching manifests/results; practitioner protocol, ethics and evidence only if approved |
| 4.16 E7 DLT extension | Exploratory, outside core RQ/H mapping | E7; B5 vs B4 | Separately admitted DLT cases and infrastructure | Incremental cost, latency, integrity and governance comparison, only under separately approved design | Architecture references only; no executable authorized B5 evidence established | Deferred | Separate scope, protocol, architecture, security review, executable B5 adapter and explicit authorization |
| 4.17 E8 protocol coexistence/interoperability | Supporting RQ2/RQ3 | E8; bounded adapter/interoperability | Registered protocol/adapter test vectors and eligible records | Conformance and bounded interoperability tests | Architecture/knowledge-graph engineering references | Exploratory | Executable adapter, conformance vectors, bounded use case, non-interference claims and approved scope |

## 3. Hypothesis and experiment control matrix

| Hypothesis | Role | Confirmatory mapping | Required data authority | Current verdict |
|---|---|---|---|---|
| H1 — semantic fidelity | Primary | E1: paired B3 vs B1 | Approved primary endpoint, eligible admitted cases, frozen SAP | Not tested |
| H2 — reconciliation failure | Secondary | E2: paired B3 vs B1 | Frozen failure taxonomy and denominator, SAP | Not tested |
| H3 — semantic-loss detection | Secondary | E3: detector vs independent oracle labels | Independent blind labels and adjudication; held-out positive cases | Not tested |
| H4 — provenance continuity | Secondary | E4: B4 vs B3 | Frozen continuity definition and trust/key assumptions | Not tested |

**Endpoint conflict control:** The current public protocol maps H1 to SF, while the historical SAP draft has been reported as SL-primary with SF/RTE secondary. No endpoint is selected in this register. Resolve this only through the controlling proposal/protocol owner and a versioned, approved SAP decision. Repository code or implementation convenience does not resolve research authority.

**Architecture conflict control:** The public repository currently publishes three RQs/four hypotheses, while an earlier dissertation architecture is recorded as six RQs/five hypotheses. The controlling proposal/version, supervisor/protocol-owner decision and explicit crosswalk are required. Do not infer that the public repository mapping supersedes the approved dissertation proposal.

## 4. Historical evidence record and allowable claims

### SCI-10 v0.2

- 26 cases; 26/26 detector-to-declared-label agreements reported.
- Outcome counts: EQ=6, NEQ=18, IND=2.
- The binary determinate subset is 24 cases: TP=6, TN=18, FP=0, FN=0. Any perfect binary metrics apply only to this fixture subset and declared labels.
- Fixture-declared split: 13 PILOT, 6 EXPANSION, 7 HELD_OUT. This is an inventory count, not proof of prospective selection or independence.
- The original broader #172 contract remains unmet according to the source provenance record.
- Seven upstream artifacts have raw-byte Git blob identity and SHA-256 matches recorded in `raw-byte-verification-report-2026-12-27.json`. This verifies artifact bytes, not the correctness or independence of the labels or scientific interpretation.

### SCI-11 v0.1

- 11 transformation-chain cases; 11/11 endpoint agreements reported.
- 10,000 bootstrap resamples; seed 20260927 in the provenance record.
- Reported endpoint semantic loss 0.053 (95% interval 0.0076–0.1061) and composition residual -0.0972 (95% interval -0.1528 to -0.0417) are historical fixture summaries.
- Bootstrap intervals are descriptive fixture uncertainty, not population confidence intervals. No universal/additive composition law or external human replication is established.

### SCI-13 v0.1

- Seven boundary/failure-mode cases; 7/7 endpoint agreements recorded.
- B (intermediate loss), C (round-trip limitation) and E (integrity/semantic boundary) are confirmed within this fixture; A (observation-insufficiency completeness) and D (scalar masking) are inconclusive.
- The manifest execution commit and reconciliation/package commit are distinct; cite them separately.
- Measurement-provenance review remains pending in the source manifest. No universal semantic-equivalence or invariant-completeness claim follows.

## 5. Experiment portfolio (E0–E8)

| Experiment | Current status | Closure evidence |
|---|---|---|
| E0 — Component readiness | Partial | Critical tests, integration and reviewed release-candidate evidence |
| E1 — Semantic fidelity | Not executed | Authorized paired B3/B1 benchmark under frozen primary estimand |
| E2 — Reconciliation | Not executed | Independent paired reconciliation labels and frozen failure estimand |
| E3 — Detection | Partial | Independent held-out oracle evaluation; historical/synthetic tests do not close it |
| E4 — Provenance | Partial | Empirical B4/B3 comparison with declared trust assumptions |
| E5 — Multi-stage | Partial | Expanded independently labelled transformation chains |
| E6 — Reproducibility/practitioner | Incomplete | Independent rerun; approved practitioner procedure and evidence if applicable |
| E7 — DLT | Deferred | Separate approval and executable B5 condition |
| E8 — Protocol coexistence | Exploratory | Executable adapter and bounded interoperability evaluation |

Portfolio status is independent from Chapter 4 drafting progress and PR status. An engineering PR changing from draft to merged does not automatically advance E1–E8.

## 6. Research governance control: DSRM G1–G8

The overarching methodology remains Design Science Research Methodology (DSRM). The following control sequence records the latest known position supplied for the dissertation audit; revalidate each gate against its governing record before changing a status.

| DSRM gate | Required outcome | Status at 2026-12-27 | Evidence required to close |
|---|---|---|---|
| G1 | Scope and research authority reconciled | Outstanding | Approved proposal/version, supervisor/protocol-owner decision, RQ/Hypothesis crosswalk and endpoint authority |
| G2 | Artifact readiness verified | Partial | Reviewed release candidate; correctness/security test evidence; condition-level conformance and immutable artifacts |
| G3 | Benchmark design and ethics approved | Outstanding | Approved protocol, data permissions, institutional determination, annotation procedure and admitted-source inventory |
| G4 | Pilot completed | Not established | Explicitly authorized pilot, complete pilot manifests, deviations, feasibility and variance outputs |
| G5 | SAP frozen and execution authorized | Outstanding | Final endpoint/estimand/method/sample-size/multiplicity/missingness plan; independent approval provenance; digest and explicit authorization |
| G6 | Held-out confirmatory execution | Blocked | Only after G1–G5 closed and explicit authorization; immutable run manifests, full case accounting and frozen data/conditions |
| G7 | Statistical analysis and independent review | Blocked | Reproducible analysis outputs, independent statistical/technical review, deviations and claim audit |
| G8 | Communication and thesis reporting | Partial | Qualified historical reporting now; final claims after G7, limitations and dissemination approvals |

**Stop rule:** G6 must not start while any of G1–G5 remains open, partial or unverified. No CI result, branch merge, artifact digest or repository change can waive this rule.

## 7. Dataset, annotation and endpoint governance

| Control item | Current position | Closure evidence |
|---|---|---|
| IN22-Gen / IN22-Conv | Candidate datasets; not admitted. Current ethics/privacy assessment explicitly does not cover IN22. | Institutional ethics/privacy/data-management determination; access-condition and licence review; exact revision pin; data minimisation; file digests; admission decision |
| OpenAlex | Supplementary metadata source; bounded acquisition tooling exists; source-specific terms/admission must be current and explicit | Acquisition-time terms verification, query/seed record, exact source revision/response and manifest |
| Synthetic fixtures | Available for engineering development | Keep synthetic results explicitly separate from real-source empirical claims |
| Annotation | Provisional codebook and schemas; independent annotators/adjudication not established | Approved codebook; two blind independent annotators; third-person adjudication; identity/role controls; vote provenance and agreement policy |
| Sample size | 40 source-case pilot and separate 60-example detector set are feasibility targets only, not approved final N | Derive final N from pilot variability, paired differences, clustering, missingness, power/precision target and SAP objective |
| H1 endpoint | SF in current public protocol; conflicting historical SL-first SAP report | Approved documented resolution by controlling authority |
| H2 endpoint | Reconciliation failure rate concept; denominator and estimand unresolved | Frozen failure taxonomy, analysis unit, denominator and missingness treatment |
| H3 endpoint | Independent-oracle detection performance concept | Frozen positive-case definition, threshold, metric, CI and label authority |
| H4 endpoint | Provenance continuity concept; B4/B3 comparison | Frozen continuity definition, trust/key lifecycle and matched execution protocol |

No dataset may be treated as admitted because it is public, downloadable or mentioned in a candidate register. No annotation, pilot or confirmatory work is authorized merely because schemas or tooling exist.

## 8. Evidence provenance and repository references

| Artifact | Role | Reference |
|---|---|---|
| Chapter 4 historical evidence ledger | Canonical SCI-10/11/13 evidence narrative and source commit/digest references | `docs/dissertation/chapter-4-evidence-consolidation-v0.1.md` in PR #18 |
| External evidence provenance register | Artifact-level source paths, commits, Git blob IDs, SHA-256 values, bounded outcomes and limitations | `evidence/external/universal-language/lens-evidence-provenance-v1.0.json` |
| Raw-byte verification report | Seven registered artifacts: 7/7 Git blob matches, 7/7 SHA-256 matches, zero mismatches | `evidence/external/universal-language/raw-byte-verification-report-2026-12-27.json` |
| Provenance verifier | Read-only local Git object verifier and tests | `scripts/verify_lens_evidence_provenance.py`; `tests/test_verify_lens_evidence_provenance.py` |
| Protocol readiness | Draft protocol, conditions, candidate endpoints and freeze requirements | `docs/research-protocol-readiness-v0.1.md` on PR #11 branch |
| Research questions/hypotheses | Current public three-RQ/four-hypothesis framing | `docs/research/research-questions.md`; `docs/research/research-hypotheses.md` |
| Correctness/readiness implementation | Correctness hardening, adversarial tests, provisional protocol and acquisition tooling | PR #11 |
| Knowledge-graph checks | Temporal and structural invariant engineering checks | PR #29 |

**Authority boundary:** `semantic-provenance` is the dissertation repository. `universal-language` is a historical technical source for SCI artifacts only. PRs #11, #18 and #29 are open draft PRs at this audit; their code/docs are candidate evidence until merged. PR #18's historical artifact bytes were checked through the recorded raw-byte report, which is not an independent benchmark rerun.

## 9. Chapter 4 drafting and progress accounting

Track at least four independent dimensions; do not collapse them into one percentage:

1. **Drafting completeness:** whether subsection prose, figures and tables exist.
2. **Evidence traceability:** whether each factual claim has immutable source references and denominators.
3. **Analytical completeness:** whether the required calculations, checks and sensitivity analyses are complete.
4. **Scientific closure:** whether required approvals, independent labels, confirmatory execution and review are complete.

| Deliverable | Present assessment | Progress rule |
|---|---|---|
| Historical SCI-10/11/13 narrative | Draftable, qualified | Advance only after source links and case-level analytical checks are complete |
| Historical evidence provenance | Artifact verification 7/7; scientific/label verification still partial | Do not equate digest validation with independent scientific validation |
| Engineering and architecture | Partial | Advance on reviewed integration and exact-head validation, not PR count |
| H1/H2 confirmatory analysis | Blocked | No percentage credit for design or code alone as completed analysis |
| H3 independent detector analysis | Blocked/partial readiness | Credit only after independent oracle labels and authorized held-out execution |
| H4 empirical provenance comparison | Blocked/partial readiness | Credit only after authorized B4/B3 comparison |
| Mixed-methods synthesis | Partial | Advance only when practitioner/qualitative evidence and integration method exist |
| Final hypothesis conclusions | Not started | Only after approved SAP analysis and independent review |

## 10. Controlled closure checklist

### Historical Chapter 4
- [ ] SCI-10 case-level accounting independently recomputed from source result bytes; IND cases retained and binary metrics restricted to the determinate subset.
- [ ] SCI-10 24-case binary confusion matrix recomputed and checked against the source result artifact.
- [ ] SCI-10 prospective holdout/leakage limitations accurately described; no generalization inferred from fixture split labels.
- [ ] SCI-11 endpoint definitions, paired values, bootstrap unit and seed verified; intervals labelled descriptive fixture summaries.
- [ ] SCI-13 B1–B7 case classifications verified; A/D inconclusive and B/C/E bounded as recorded.
- [ ] Every table value linked to source path, immutable commit, Git blob and available SHA-256.
- [ ] Discrepancies between inherited summaries and source artifacts entered into a dated correction log.

### Research authority and confirmatory readiness
- [ ] Approved proposal and version indexed.
- [ ] Six-RQ/five-hypothesis vs three-RQ/four-hypothesis architecture formally reconciled.
- [ ] SF-vs-SL primary endpoint resolved by authorized governance decision.
- [ ] Ethics/privacy/data-management determination covers the exact admitted sources and procedures.
- [ ] IN22 access/licence/revision/ethics review completed before access or processing.
- [ ] Annotation codebook approved and independent annotator/adjudication process established.
- [ ] Final sample size justified from appropriate pilot/precision/power and clustering assumptions.
- [ ] B0–B4 adapters and condition manifests reviewed as a matched executable system.
- [ ] DSRM G1–G5 closed with explicit, traceable authorization before G6.
- [ ] Held-out confirmatory execution completed only under the frozen plan.
- [ ] SAP analysis, sensitivity/missingness/multiplicity handling and independent review completed.
- [ ] Independent replication and final claim-to-evidence audit completed.

## 11. Change control

Every update to this register must record:
- version and UTC/local audit date;
- branch and commit SHA;
- changed rows and rationale;
- source artifacts added/removed or superseded;
- evidence class and status before/after;
- whether any gate status changed and the exact governing approval/evidence;
- reviewer/maintainer decision where applicable.

**No automatic promotion:** CI pass, merge, new repository files, additional graph nodes, successful digest verification, literature growth or code coverage improvement must not automatically change experiment status, DSRM gate status, hypothesis verdicts or Chapter 4 scientific-closure percentage.

## 12. Audit conclusion

The repository now contains a detailed historical evidence ledger and artifact-level provenance trail for SCI-10/11/13. The raw-byte report records 7/7 Git blob matches and 7/7 SHA-256 matches for the seven artifacts in scope. This materially improves the traceability of the historical source bundle.

The historical programmes remain bounded diagnostics. SCI-10's 26/26 agreement is agreement with declared fixture labels, not independently adjudicated ground truth; its perfect binary metrics apply only to the 24 determinate cases. SCI-11 bootstrap intervals are descriptive fixture summaries. SCI-13 retains inconclusive A and D boundary classes and pending measurement-provenance review in the source manifest.

The current confirmatory H1–H4 programme remains unexecuted. E1/E2 need authorized paired B3/B1 data, E3 needs independent held-out oracle labels, and E4 needs an empirical B4/B3 comparison. DSRM G1–G5 remain prerequisites to G6; the endpoint conflict, proposal crosswalk, ethics/data admission, annotation independence and frozen SAP remain material controls.

**Decision:** Chapter 4's historical and engineering portions are draftable with qualifications; full confirmatory analysis and final hypothesis evaluation remain blocked. Progress must be reported separately for drafting, traceability, analytical completion and scientific closure.

---
**Document control:** Chapter 4 Traceability Register v0.1. This is a working control artifact and does not modify the approved proposal, protocol, SAP, ethics decision, dataset admission or execution authorization.

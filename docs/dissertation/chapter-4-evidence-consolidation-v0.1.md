# Chapter 4 Evidence Consolidation Register v0.1

**Audit date:** 2026-12-27  
**Status:** Draft evidence ledger; not a scientific analysis, SAP approval, ethics determination, or authorization to execute experiments.  
**Purpose:** Establish an auditable boundary between historical bounded evidence, engineering verification, and the still-unexecuted confirmatory programme.

## 1. Controlling research architecture

The investigator-designated controlling November 2026 proposal and the current public repository architecture use three research questions and four hypotheses:

- RQ1: semantic preservation.
- RQ2: cryptographic provenance and integrity.
- RQ3: reproducible empirical evaluation.
- H1 (primary): B3 versus B1 semantic fidelity.
- H2 (secondary): B3 versus B1 reconciliation failure.
- H3 (secondary): invariant detection on independent positive semantic-loss cases.
- H4 (secondary): B4 versus B3 provenance continuity.

RQ3 is methodological and has no separate confirmatory hypothesis. Older six-RQ/five-H or eight-RQ/four-H materials remain legacy drafts unless formally amended. The proposal approval/reference record and its exact approval provenance must still be indexed in the central evidence register. This document does not amend the proposal or protocol.

## 2. Evidence classification rules

| Class | What qualifies | What it cannot establish by itself |
|---|---|---|
| Historical bounded empirical/fixture evidence | Versioned cases, recorded outputs and bounded prior evaluation artifacts | Confirmatory support for H1–H4, population-wide generalization, or independent human ground truth |
| Engineering verification | Unit/integration tests, schemas, CI, deterministic software checks, crypto primitive tests | Semantic correctness on the target population or empirical condition effects |
| Confirmatory evidence | Explicitly authorized execution under admitted data, independent labels, frozen conditions and approved SAP | Claims outside the frozen population, task, conditions and estimand |
| Independent replication | Independent operator/environment and reconciled outputs | Broader generalizability without a corresponding sampling and transfer argument |

Absence of an artifact is recorded as missing or unverified, never as a pass. Project-authored labels and detector agreement are not equivalent to external independent human adjudication.

## 3. Historical evidence ledger

### 3.1 SCI-10 v0.2

| Field | Current record | Evidence qualification |
|---|---|---|
| Total cases | 26 | Historical bounded case set |
| Detector/ground-truth agreement | 26/26 reported | Agreement with project baseline labels; independence of label production is not established by this summary |
| Determinate cases | 24: 6 EQ and 18 NEQ | Descriptive class accounting, pending raw-artifact reconciliation |
| Indeterminate cases | 2 IND | Retain in denominator and report separately; do not silently exclude |
| Partition | Conflicting records: 13 pilot + 7 expansion + 6 held-out in the 2026-12-27 sprint register; an earlier audit records 13 pilot + 13 expansion | **UNRESOLVED**. Do not publish subgroup or held-out claims until exact inventory and digests reconcile |
| Known limitations | Earlier 39-case target; balanced benchmark promotion; external human review; closure-level contamination/leakage audit; prospective held-out transformation and representation families | These limitations constrain interpretation |

**Permitted Chapter 4 use now:** describe the 26-case historical bounded detector/label agreement as a prior project result, with the label-independence limitation and partition discrepancy made explicit.

**Not permitted:** call this a new H3 confirmatory result, claim independently adjudicated ground truth, or claim held-out validity until the case-level inventory, benchmark JSON, result JSON, reconciliation audit, source commit and digests are reconciled.

Required source bundle:
1. Exact SCI-10 v0.2 benchmark/case inventory.
2. Exact result/output JSON.
3. Reconciliation audit and label provenance.
4. Source repository commit and immutable digests.
5. Partition membership file and contamination/leakage audit.
6. Independent-review record, if one exists; otherwise record it as absent.

### 3.2 SCI-11 composition evaluation

| Field | Current record | Evidence qualification |
|---|---|---|
| Cases | 11 composition cases | Bounded internal case set |
| Endpoint agreement | 11/11 reported | Internal computational rerun; not external independent replication |
| Bootstrap | 10,000 resamples reported | Descriptive only; source script, seed and resampling unit must be linked |
| Endpoint semantic loss | 0.053; reported 95% interval 0.0076–0.1061 | Preserve as historical descriptive estimate; do not assign a confirmatory interpretation |
| Composition residual | -0.0972; reported 95% interval -0.1528 to -0.0417 | Preserve sign, scale and endpoint definition exactly as in source artifact; verify before thesis publication |

**Permitted Chapter 4 use now:** a bounded historical composition diagnostic, explicitly labelled as internal computational evidence.

**Not permitted:** generalize to E5, treat the rerun as independent replication, or interpret the estimates as H1–H4 evidence.

Required source bundle: case inventory, raw paired outputs, endpoint definition, analysis script/version, resampling unit, seed, bootstrap output and commit/digests.

### 3.3 SCI-13 boundary evaluation

| Boundary class | Current recorded outcome |
|---|---|
| A | Inconclusive |
| B | Confirmed |
| C | Confirmed |
| D | Inconclusive |
| E | Confirmed |

This is bounded diagnostic evidence. The case inventory, operational class definitions, decision thresholds, raw outputs and adjudication basis must be linked before stronger claims are made. Inconclusive classes must remain visible and must not be recoded as negative or positive.

## 4. Engineering and provenance evidence — separate from experiment outcomes

The repository contains implementation candidates for semantic representation, extraction, validation, reconciliation, canonicalization, cryptographic signatures/trust and provenance graphs. PR #11 and PR #12 are engineering candidates and were unmerged at the sprint-register baseline. Their successful CI runs establish only the tested software properties on those candidate commits.

Cryptographic tests and fixture-level continuity checks do not constitute an empirical B4-versus-B3 comparison. Likewise, knowledge-graph visualisation, bitemporal assertions and PROV-O interoperability are architectural/engineering capabilities, not evidence that semantic meaning was preserved in an experimental population.

Relevant engineering review candidates:
- PR #11: https://github.com/XXJanusXX/semantic-provenance/pull/11
- PR #12: https://github.com/XXJanusXX/semantic-provenance/pull/12
- PR #13 sprint register: https://github.com/XXJanusXX/semantic-provenance/pull/13
- PR #14–#16 knowledge-graph enhancements are separate open engineering candidates and do not add empirical outcomes.

## 5. Confirmatory programme status

| Hypothesis / experiment | Required comparison or evidence | Current status |
|---|---|---|
| H1 / E1 | Paired B3 vs B1 semantic-fidelity endpoint under frozen controls and approved SAP | Not executed |
| H2 / E2 | B3 vs B1 reconciliation-failure comparison under approved taxonomy/estimand | Not executed |
| H3 / E3 | Detector outcomes against independent oracle labels on admitted positive semantic-loss cases | Synthetic and historical bounded evidence only; no independent oracle-label evaluation |
| H4 / E4 | B4 vs B3 provenance-continuity comparison with approved trust/key assumptions | Crypto/provenance primitives only; no empirical comparison |
| E5 | Multi-stage/boundary evaluation with stage-level oracle labels | SCI-11/SCI-13 are bounded historical diagnostics, not broad E5 completion |
| E6 | Independent reproducibility and any separately approved practitioner usefulness evaluation | No independent rerun or practitioner evidence |
| E7 | DLT incremental comparison | Deferred |
| E8 | Protocol interoperability | Exploratory/deferred |

All H1–H4 remain untested under the current confirmatory programme.

## 6. Chapter 4 gate status

| Gate | Evidence requirement | Status at this audit |
|---|---|---|
| CH4-G0 readiness | Approved scope, admitted data, independent ground truth, frozen SAP and authorization prerequisites | Blocked / incomplete |
| CH4-G1 implementation verification | Reviewed and integrated implementation; condition-level conformance evidence | Partial engineering evidence |
| CH4-G2 baseline execution | Authorized baseline execution with complete manifests | Not satisfied |
| CH4-G3 LENS execution | Authorized B3 execution with matched controls | Not satisfied |
| CH4-G4 provenance/integrity | End-to-end condition-level provenance evidence | Fixture/software evidence only |
| CH4-G5 DLT extension | Separate approved DLT scope and execution | Deferred |
| CH4-G6 data integrity | Complete case accounting, immutable inputs/outputs and reconciled manifests | Partial historical evidence; current confirmatory data absent |
| CH4-G7 descriptive analysis | Frozen population and endpoint definitions; complete denominators | Partial historical descriptions only |
| CH4-G8 inferential analysis | Approved/frozen SAP, estimands, methods, multiplicity and missingness rules | Blocked |
| CH4-G9 hypothesis evaluation | Results against frozen H1–H4 decision rules | Not started |
| CH4-G10 RQ evaluation | Claim-to-evidence mapping for each RQ | Preliminary only |
| CH4-G11 mixed-methods integration | Approved qualitative/quantitative integration plan and evidence | Not established |
| CH4-G12 reproducibility | Hash-pinned environment and independent rerun | Partial infrastructure; no independent rerun |
| CH4-G13 objectivity | Independent labels/review, deviation and conflict records | Incomplete |
| CH4-G14 empirical closure | All claims, limitations, null/negative findings and evidence audited | Not satisfied |

DSRM G1–G8, dissertation CH1–CH6 and LENS-G0–G20 remain separate gate systems. DSRM G6 confirmatory execution must remain stopped until DSRM G1–G5 are complete and explicitly authorized, with corresponding chapter and LENS gates also satisfied.

## 7. Material blockers that prevent full Chapter 4 completion

1. **SCI-10 partition discrepancy:** reconcile 13+7+6 versus 13+13 using case-level files and digests.
2. **Source-level evidence lineage:** attach immutable artifact references, commit SHAs and digests for SCI-10/11/13.
3. **Ground-truth independence:** qualified independent annotators, approved codebook, blind annotation, adjudication and label provenance are not established.
4. **Dataset admission:** IN22-Gen/IN22-Conv remain candidate primary Dravidian-language datasets, not acquired/admitted data. The current ethics/privacy assessment covers bounded OpenAlex metadata and synthetic fixtures only and explicitly excludes IN22. Institutional review must be updated before IN22 access, download, processing or annotation.
5. **SAP conflict:** public mapping identifies SF as H1 endpoint while historical SAP draft identifies SL as primary and SF/RTE as secondary. Do not select or freeze either endpoint by convenience.
6. **Condition execution:** B0–B4 end-to-end adapters, matched condition controls and complete run manifests are not evidenced.
7. **Authorization:** pilot and confirmatory execution remain not authorized/not ready at the recorded baseline.
8. **Independent replication:** no independent operator/environment rerun is evidenced.

## 8. Chapter 4 drafting boundary

The following can be drafted as historical or engineering-result sections, provided the evidence qualifications above remain explicit:

- Research implementation and software verification.
- SCI-10 bounded historical detector/label agreement.
- SCI-11 bounded composition diagnostic.
- SCI-13 bounded boundary diagnostic.
- Cryptographic/provenance primitive verification and its limitations.
- Reproducibility infrastructure and outstanding gaps.

The following must remain marked **pending experiment / not evaluated** until their gates close:

- H1/E1 semantic-fidelity comparison.
- H2/E2 reconciliation-failure comparison.
- H3/E3 independent-oracle evaluation.
- H4/E4 provenance-continuity comparison.
- Confirmatory inferential analysis, hypothesis decisions and full RQ conclusions.

Do not write results in the past tense for unexecuted experiments. Do not replace missing empirical outcomes with architectural descriptions.

## 9. Release acceptance checklist

- [ ] Exact SCI-10 case inventory and partition reconciled.
- [ ] SCI-10 benchmark, result and reconciliation artifacts linked by commit and digest.
- [ ] SCI-11 raw outputs, script, endpoint and bootstrap specification linked.
- [ ] SCI-13 case inventory, class definitions, thresholds and raw outputs linked.
- [ ] Label provenance and independent-review status explicitly recorded.
- [ ] SF-versus-SL endpoint conflict resolved only through approved SAP governance.
- [ ] Proposal approval/reference record indexed and crosswalk closed.
- [ ] IN22 institutional determination and admission completed before any access/processing.
- [ ] B0–B4 condition capability and manifest evidence independently reviewed.
- [ ] DSRM G1–G5 closed with explicit authorization before any G6 execution.
- [ ] Full denominators, deviations, exclusions, nulls and negative outcomes retained.
- [ ] Independent replication and claim-to-evidence audit completed before empirical closure.

## 10. Audit conclusion

The existing historical records support a technically meaningful, carefully qualified preliminary Chapter 4. They do not support completion of the confirmatory empirical analysis or acceptance of H1–H4. SCI-10/11/13 should be presented as bounded historical diagnostics, not as substitutes for the authorized E1–E4 programme. The next valid action is source-artifact reconciliation and evidence-lineage closure; no confirmatory execution is authorized by this register.

**Document control:** v0.1 is a consolidation ledger derived from the 2026-12-27 LENS sprint register and the previously recorded SCI-10/11/13 audit summaries. All case-level raw artifacts and digests must be attached before this document is promoted from draft ledger to verified evidence release.


## 11. Repository and attachment source audit addendum — 2026-12-27

A source-availability check was performed after the initial ledger was created.

| Source inspected | Finding | Consequence |
|---|---|---|
| Uploaded research ZIP | Contains literature-search/review CSVs and criteria JSONs; no SCI-10/11/13 case inventories or raw result bundles were identified in the archive listing | Treat as literature-review material, not experimental evidence |
| Authoritative repository `main` recursive Git tree | No SCI-10, SCI-11, SCI-13 case-level evidence files or raw result bundles identified; tree contains benchmark contracts/schemas and tests | Repository-side case-level reconciliation cannot be completed from current mainline contents |
| Repository issue search for SCI-10/11/12/13 | No matching issue records returned in the inspected search | No issue-linked source bundle located by this search |
| PR #18 CI | Workflow run 52013320853 completed successfully | Documentation CI passed; this does not validate the historical scientific numbers or source evidence |

**Audit limitation:** This is a bounded search of the uploaded archive and the authoritative repository's current mainline tree, not proof that the evidence does not exist in another private location, historical branch, external repository or local workspace.

**Required next input:** provide or identify the immutable SCI source bundle (case inventory, raw outputs, analysis scripts, reconciliation/adjudication records, source commit and digests). Until then, the numerical summaries in Sections 3.1–3.3 remain inherited historical claims awaiting source-level verification. Do not promote this ledger to a verified empirical release.

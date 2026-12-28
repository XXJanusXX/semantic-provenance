# Chapter 4 Evidence Consolidation Register v0.1

**Audit date:** 2026-12-27  
**Status:** Draft evidence ledger; not a scientific analysis, SAP approval, ethics determination, or authorization to execute experiments.  
**Purpose:** Establish an auditable boundary between historical bounded evidence, engineering verification, and the still-unexecuted confirmatory programme.

## 1. Governing research architecture and dissertation format

The reviewed LENS DBA research proposal submitted on 2 December 2026 is the controlling research-scope reference. It establishes the three-research-question/four-hypothesis architecture:
- RQ1: semantic preservation.
- RQ2: cryptographic provenance and integrity.
- RQ3: reproducible empirical evaluation.
- H1 (sole primary): B3 versus B1 on Semantic Fidelity (SF).
- H2 (secondary): B3 versus B1 on Reconciliation Failure Rate (RFR).
- H3 (secondary): detector performance against an eligible independent reference on prespecified positive semantic-loss boundary cases.
- H4 (secondary): B4 versus B3 on Provenance Continuity (PC).

RQ3 is methodological and has no separate confirmatory hypothesis. Earlier six-question/five-hypothesis formulations are legacy proposal drafts and are not the governing architecture for this dissertation. The proposal identifies SF as the H1 primary endpoint. The controlled SAP must still be reconciled and frozen before confirmatory analysis; any conflicting SL-primary wording remains a blocker and must not be silently substituted.

The institutional dissertation guidelines specify six chapters: Chapter 1 Introduction; Chapter 2 Literature Review; Chapter 3 Research Methodology; Chapter 4 Analysis and Interpretation; Chapter 5 Recommendations; and Chapter 6 Conclusion. The guidelines also require Harvard referencing. The separate Chapter 4 Framework Design and Implementation manuscript is to be integrated as artefact-analysis content within Chapter 4, not treated as a separate institutional chapter.

This evidence register records the research-scope and formatting authority. It does not approve the SAP, dataset use, privacy/ethics applicability, or execution.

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
| Fixture-declared partition | 13 PILOT + 6 EXPANSION + 7 HELD_OUT, derived by counting the 26 `evaluation_split` values in the immutable v0.2 case inventory | **SOURCE INVENTORY RECONCILED**. This resolves the fixture's own tag counts; it does not establish prospective holdout selection, leakage-free independence, or held-out validity. Earlier 13+7+6 and 13+13 summaries are superseded for fixture composition only; retain them in the audit trail as prior inconsistent summaries. |
| Known limitations | Earlier 39-case target; balanced benchmark promotion; external human review; closure-level contamination/leakage audit; prospective held-out transformation and representation families | These limitations constrain interpretation |

**Permitted Chapter 4 use now:** describe the 26-case historical bounded detector/label agreement as a prior project result, with the label-independence limitation and the fixture-declared 13/6/7 partition counts. State explicitly that the `HELD_OUT` tags are fixture metadata only and have not been established as a prospective, contamination-audited holdout.

**Not permitted:** call this a new H3 confirmatory result, claim independently adjudicated ground truth, or claim held-out validity from the fixture tags. The case-level inventory, benchmark JSON, result JSON, source commit and seven recorded artifact digests are now reconciled; external independent review was not performed and is reported as a limitation; a prospective contamination/leakage audit remains outstanding.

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

The source fixture contains seven cases (B1–B7), with 7/7 recorded endpoint agreements and zero mismatches in the bounded execution record. The reconciliation classifies boundary families B (intermediate semantic loss), C (round-trip limitation), and E (integrity/semantic-equivalence distinction) as confirmed within this fixture. Families A (observation-insufficiency completeness) and D (strong scalar masking) remain inconclusive.

These are boundary-family outcomes, not a five-case inventory. This is bounded diagnostic evidence only; it does not establish universal semantic equivalence, invariant completeness, observation sufficiency or scalar-metric validity. The source manifest records partial pre-registration evidence and pending measurement-provenance review. Preserve the distinction between the manifest execution commit and the separately cited reconciliation/package commit.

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

1. **SCI-10 partition interpretation:** source inventory now resolves the fixture tags as 13 PILOT + 6 EXPANSION + 7 HELD_OUT. Historical summaries 13+7+6 and 13+13 are retained as superseded inconsistencies. Prospective holdout selection and contamination/leakage audit remain outstanding.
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


## 12. Source-level reconciliation against `XXJanusXX/universal-language` — 2026-12-27

The earlier Section 11 repository-availability conclusion is superseded. The SCI source records are present in the `universal-language` repository. The records below were inspected through the repository's current source tree and are now the controlling references for this Chapter 4 historical-evidence reconciliation. This addendum does not change the underlying scientific authorization, dataset-admission, SAP, or confirmatory-execution state.

### 12.1 SCI-10 v0.2 — executed and reproducible, bounded scope

**Primary artifacts**

- Benchmark fixture: `fixtures/lens/semantic-integrity-benchmark-v0.2.json` (Git blob `bb8cd4ee5e37da3246532c1dec7f2131cfb95d2c`).
- Result artifact: `fixtures/lens/semantic-integrity-benchmark-v0.2.results.json` (Git blob `3597a659ead6e11e4a2b4548996932a9cf286743`).
- Runner: `scripts/run_sci10_benchmark.py`.
- Measurement manifest: `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI10-v0.2.json` (Git blob `f66040d1fda0789c55bf007e6baff2d03579dd82`).
- Rerun record: `docs/governance/lens/closure/reruns/LENS-SCI10-V02-RERUN-20260930.txt`.
- Contract reconciliation: `docs/governance/lens/closure/LENS-SCI10-CLOSURE-CONTRACT-RECONCILIATION-v0.1.md`.
- Bounded closure contract: `docs/governance/lens/closure/holdout-selection/LENS-SCI10-BOUNDED-CLOSURE-CONTRACT-v0.2.md`.

**Verified source-record facts**

- 26 cases; 13 registered transformation families.
- Detector/declared-ground-truth agreement 26/26; mismatches 0.
- Outcome counts: EQ=6, NEQ=18, IND=2 (24 determinate and 2 indeterminate).
- The measurement manifest records a fresh local rerun and byte-for-byte result match. It binds execution commit `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5`; result SHA-256 `2f3110725c3d523ad0c284910a741f233eae5425977879c3102576fdd341b2b9`; dependency-freeze digest `b8943a81de353318c21a57d87561baac34102178119c951743a50373583b5d81`.
- The diagnostic JSON records, on the 24 determinate cases only, TP=6, TN=18, FP=0, FN=0; sensitivity/specificity/F1=1.0. Its own claim boundary explicitly excludes population-level diagnostic performance and leaves IND outside the binary denominator.
- The original Issue #172 reconciliation remains **OPEN**. The bounded closure contract freezes a narrower thesis-programme claim; it does not rewrite or satisfy the original broader requirements.
- Original-contract limitations remain: the 39-case target not met; unbalanced EQ/NEQ/IND distribution; external human independent review not performed; closure-level contamination/leakage absence not established; prospective held-out transformation and representation generalisation not established. The holdout audit reports (N_T=0), (N_R=0), and no selected holdout. No retrospective holdout claim is admissible.
- SCI-10 v0.3 remains provisional/not frozen with detector execution prohibited in the closure reconciliation. Its computational oracle is not an external human review and cannot be used to retrospectively satisfy the missing controls.

**Corrected Chapter 4 interpretation:** SCI-10 v0.2 is an executed, reproducible, bounded 26-case benchmark with complete agreement against its declared fixture truth under the declared conditions. It is eligible as bounded SCI-12 benchmark authority under the separate contract decision, but it is not confirmatory evidence for current H1–H4 and does not establish population performance, held-out generalisation, universal completeness or external human adjudication. The former split statement (13+7+6 versus 13+13) must be removed as an unverified conflict: the authoritative source fixture and results identify `evaluation_split` per case, and the bounded closure document is explicit that no selected prospective holdout exists. Do not infer independent holdout validity from any legacy split label.

### 12.2 SCI-11 v0.1 — bounded empirical transformation-chain evaluation

**Primary artifacts**

- Fixture: `fixtures/lens/lens-sci11-transformation-chain-v0.1.json`.
- Results: `fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json` (Git blob `f2a4d25e8ea2bbf0e601a0a6ae664ce9c8060963`).
- Derived analysis: `fixtures/lens/lens-sci11-transformation-chain-v0.1.analysis.json` (Git blob `88dc684def8551eddb4694200d07f7fe881eeb9d`).
- Composition residual table: `results/sci11/sci11-composition-residuals.csv`.
- Runner: `scripts/run_sci11_transformation_chain.py`.
- Analysis layer: `analysis/sci11/sci11_statistical_analysis.R`.
- Measurement manifest: `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI11-v0.1.json` (Git blob `09c3e76104d41fb9056fca44daf61db9f99559be`).
- Independent local rerun: `docs/governance/lens/closure/reruns/LENS-SCI11-INDEPENDENT-RERUN-20260928.md`.
- Closure reconciliation: `docs/governance/lens/closure/LENS-SCI11-CLOSURE-RECONCILIATION-v0.1.md`.

**Verified source-record facts**

- 11 controlled cases; endpoint agreement 11/11; mismatches 0.
- Bootstrap: 10,000 case-level resamples; seed `20260927`; 95% percentile intervals are explicitly descriptive summaries over the frozen fixture, not population confidence intervals.
- The residual table records: accumulation endpoint SL 0.1667 vs cumulative transition SL 0.1667 (residual 0); cancellation endpoint SL 0 vs cumulative transition SL 0.1667 (residual -0.1667); overlap endpoint SL 0.0833 vs cumulative transition SL 0.1667 (residual -0.0833); long-chain accumulation endpoint/cumulative 0.25/0.25 (residual 0). Other rows include exact/local/global preservation, round-trip recovery, path dependence and restricted-observation cases.
- The measurement manifest records execution commit `43f945951ac4640aed48a71f0b5a5422a6bc3baf`, capture commit `669c5e8f3e8c580022f31bca45e0f8997aa7781f`, fixture SHA-256 `e35d8798e7918ea5b1d815cfef7102e299706cf0541c5e0f133c2463e8e711da`, result SHA-256 `346707e6f2a41983b0225a9564f77dbed72894e1fda67ea1a3e19a53582a91b6`, analysis SHA-256 `505345254938d5c99645c50cd04eb227333565dd61419a1fb9d007a08e87c284`, bootstrap seed and resample count, plus runtime and pip-freeze records.
- The record calls the rerun an independent end-to-end computational rerun (11/11), not an external independent semantic oracle. The manifest also records limitations: no full project dependency lockfile and incomplete SHA-256 coverage for every non-SCI-11 derived provenance artifact.
- Closure #173 is recorded as **CLOSED — BOUNDED EMPIRICAL EVIDENCE**. It explicitly does not establish adversarial full-contract breadth, interaction completeness, universal/additive composition, universal monotonicity/stability or mathematical novelty.

**Corrected Chapter 4 interpretation:** SCI-11 supports fixture-bounded observations of accumulation, cancellation/recovery, overlap, path-trajectory variation and observation-dependent detectability. It is not H1/H2 confirmatory evidence and must not be generalized to population-level or universal composition behaviour.

### 12.3 SCI-13 v0.1 — executed and reproducible bounded boundary programme

**Primary artifacts**

- Fixture: `fixtures/lens/lens-sci13-boundary-v0.1.json` (Git blob `d0181847699289d5f1625413ef86af2ccd5dad0d`).
- Results: `fixtures/lens/lens-sci13-boundary-v0.1.results.json` (Git blob `0e9b44997c960518fa2ac6db1e8aeaca43973c74`).
- Runner: `scripts/run_sci13_boundary.py`.
- Measurement manifest: `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI13-v0.1.json` (Git blob `228123ea224410a8f3360271a21daea4c3535941`).
- Independent rerun: `docs/governance/lens/closure/reruns/LENS-SCI13-INDEPENDENT-RERUN-20260929.md`.
- Reconciliation: `docs/governance/lens/closure/LENS-SCI13-181-RECONCILIATION-v0.1.md`.

**Verified source-record facts**

- Seven cases (B1–B7); endpoint agreement 7/7; mismatches 0; independent computational rerun reproduced the result artifact.
- Manifest input fixture SHA-256 `2214be10ad40b6235258cbbc355e26fd33907d85edf3ea5740a8083d1092dd02`; result SHA-256 `cb304abf15eaa327fce7de87c6c435c515ae6d3230935f51d8b09ec840fe1feb`; runner commit recorded as `bfd1c936b78f39f4d3de5908e205bbc29a68fb19` in the manifest. The reconciliation cites the execution/provenance package commit `6db53bd`. Preserve this distinction; do not collapse the differing recorded commit references.
- Boundary outcomes: B (intermediate semantic loss) confirmed; C (round-trip limitation) confirmed; E (semantic NEQ despite preserved provenance/integrity) confirmed. A (observation insufficiency family completeness) and D (strong scalar masking) remain inconclusive.
- Pre-registration evidence is partial: explicit pre-execution freeze timestamp not independently established.
- The manifest's status is `PARTIAL_EXECUTION_RECORD` and closure state remains pending final measurement-provenance review, notwithstanding the reconciliation's bounded evidence status. Do not claim all provenance governance is fully closed.

**Corrected Chapter 4 interpretation:** SCI-13 is an executed bounded counterexample/failure-mode programme. It supports the distinction between endpoint recovery and intermediate-stage preservation, and between cryptographic/provenance integrity and semantic equivalence. It does not establish universal theorems, complete observation sufficiency, or the stronger scalar-masking proposition.

### 12.4 Updated historical-evidence status and publication controls

| Programme | Execution / rerun status | Reconciliation | Remaining boundary |
|---|---|---|---|
| SCI-10 v0.2 | 26/26; recorded byte-for-byte rerun PASS | Bounded closure contract frozen; original #172 remains OPEN | Imbalanced outcomes, no external human review, no contamination closure, no prospective holdout; 39-case target unmet |
| SCI-11 v0.1 | 11/11; independent local computational rerun PASS | #173 CLOSED — bounded empirical evidence | Descriptive fixture uncertainty; no adversarial breadth/interaction completeness; no universal composition theorem |
| SCI-13 v0.1 | 7/7; independent local computational rerun PASS | B/C/E confirmed; A/D inconclusive; #181 bounded reconciliation | Preregistration timestamp partial; manifest provenance review pending |

This repository recovery supersedes Section 11's statement that SCI raw source records were not found in the authoritative source tree. Section 11's uploaded-ZIP characterization remains valid, but its repository-tree search conclusion is obsolete and must not be relied upon.

The current confirmatory programme remains separate: H1–H4 / E1–E4 are not established by SCI-10/11/13. The DSRM G1–G5 authorization stop remains in force before G6 confirmatory execution. No applicable privacy/ethics determination, source-eligibility decision, SAP freeze, or execution authorization is created by this documentary reconciliation. External human review was not performed and is not a prescribed two-annotator/third-adjudicator workflow.


## 13. Repository-reference reconciliation against `XXJanusXX/universal-language` — 2026-12-27

The earlier Section 11 conclusion that SCI-10/11/13 case-level sources were not found in the inspected repository tree is superseded for the LENS evidence search. The reference repository `XXJanusXX/universal-language` contains the fixture, result, runner, analysis, measurement-manifest and bounded-closure records listed below. It is used strictly as a technical/historical reference; it does not replace the dissertation repository or alter the approved thesis proposal, research questions, hypotheses, SAP, ethics status or authorization state.

### 13.1 SCI-10 v0.2 — bounded closure, not full original contract closure

**Artifacts inspected in `universal-language`:**
- `fixtures/lens/semantic-integrity-benchmark-v0.2.json`
- `fixtures/lens/semantic-integrity-benchmark-v0.2.results.json`
- `scripts/run_sci10_benchmark.py`
- `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI10-v0.2.json`
- `docs/governance/lens/closure/reruns/LENS-SCI10-V02-RERUN-20260930.txt`
- `docs/governance/lens/closure/reruns/LENS-SCI10-V02-RUNTIME-20260930.json`
- `docs/governance/lens/closure/LENS-SCI10-BOUNDED-CLOSURE-DETERMINATION-v0.1.md`
- `docs/governance/lens/closure/LENS-SCI10-DIAGNOSTIC-ANALYSIS-v0.1.json`
- `docs/governance/lens/closure/LENS-GENUINE-GAP-REGISTER-v0.1.md`

**Recorded facts:** 26 executed cases across 13 registered transformation families; 26/26 agreements with the declared fixture adjudications; 0 mismatches; EQ=6, NEQ=18, IND=2. The determinable binary subset is 24 cases (TP=6, TN=18, FP=0, FN=0); the two IND cases remain outside that binary denominator. The manifest records a fresh local rerun with byte-for-byte result match, execution commit `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5`, result SHA-256 `2f3110725c3d523ad0c284910a741f233eae5425977879c3102576fdd341b2b9`, and dependency-freeze SHA-256 `b8943a81de353318c21a57d87561baac34102178119c951743a50373583b5d81`.

**Status qualification:** the reference repository accepts bounded closure only for the declared 26-case fixture and observation regime. The original #172 contract is explicitly not fully satisfied: the 39-case target and class balance were not met; external independent human review was not performed; closure-level contamination/leakage closure and prospective transformation/representation holdout were not established. The genuine-gap register preserves those as open requirements. No legacy split label is accepted as evidence of prospective untouched holdout.

**Chapter 4 use:** a historical bounded executable/reproducible benchmark result against declared fixture truth. It is not a confirmatory H1–H4 result, not external human adjudication, and not population/generalization evidence.

### 13.2 SCI-11 v0.1 — bounded transformation-chain evaluation

**Artifacts inspected:**
- `fixtures/lens/lens-sci11-transformation-chain-v0.1.json`
- `fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json`
- `fixtures/lens/lens-sci11-transformation-chain-v0.1.analysis.json`
- `results/sci11/sci11-case-level.csv`
- `results/sci11/sci11-composition-residuals.csv`
- `results/sci11/sci11-statistical-summary.json`
- `scripts/run_sci11_transformation_chain.py`
- `analysis/sci11/sci11_statistical_analysis.R`
- `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI11-v0.1.json`
- `docs/governance/lens/closure/reruns/LENS-SCI11-INDEPENDENT-RERUN-20260928.md`
- `docs/governance/lens/closure/LENS-SCI11-CLOSURE-RECONCILIATION-v0.1.md`

**Recorded facts:** 11 controlled cases; endpoint agreement 11/11; 0 mismatches. The statistical protocol records 10,000 case-level bootstrap resamples with seed `20260927`; intervals are descriptive fixture summaries, not population confidence intervals. The measurement manifest binds execution commit `43f945951ac4640aed48a71f0b5a5422a6bc3baf`, provenance-capture commit `669c5e8f3e8c580022f31bca45e0f8997aa7781f`, fixture SHA-256 `e35d8798e7918ea5b1d815cfef7102e299706cf0541c5e0f133c2463e8e711da`, result SHA-256 `346707e6f2a41983b0225a9564f77dbed72894e1fda67ea1a3e19a53582a91b6`, and analysis SHA-256 `505345254938d5c99645c50cd04eb227333565dd61419a1fb9d007a08e87c284`. A recorded independent local computational rerun reproduced 11/11 endpoint agreements.

The reconciliation supports fixture-bounded observations of loss accumulation, cancellation/recovery, overlap, path-trajectory variation and observation-dependent detectability. It expressly does not establish a universal additive composition law, universal monotonicity/stability, interaction completeness, adversarial breadth or mathematical novelty. A local computational rerun is not external human reproduction.

**Chapter 4 use:** bounded historical transformation-chain diagnostics, not confirmatory H1/H2 or generalized E5 completion.

### 13.3 SCI-13 v0.1 — bounded boundary/failure-mode programme

**Artifacts inspected:**
- `fixtures/lens/lens-sci13-boundary-v0.1.json`
- `fixtures/lens/lens-sci13-boundary-v0.1.results.json`
- `scripts/run_sci13_boundary.py`
- `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI13-v0.1.json`
- `docs/governance/lens/closure/reruns/LENS-SCI13-INDEPENDENT-RERUN-20260929.md`
- `docs/governance/lens/closure/LENS-SCI13-181-RECONCILIATION-v0.1.md`

**Recorded facts:** seven cases B1–B7; endpoint agreement 7/7; 0 mismatches; a recorded local reproducibility rerun. The reconciliation classifies intermediate semantic loss (B), round-trip limitation (C), and integrity/semantic-equivalence distinction (E) as confirmed within the fixture; observation-insufficiency completeness (A) and stronger scalar masking (D) remain inconclusive. The manifest records pre-registration evidence as partial and measurement-provenance review as pending. It records fixture SHA-256 `2214be10ad40b6235258cbbc355e26fd33907d85edf3ea5740a8083d1092dd02` and result SHA-256 `cb304abf15eaa327fce7de87c6c435c515ae6d3230935f51d8b09ec840fe1feb`. The manifest execution commit `bfd1c936b78f39f4d3de5908e205bbc29a68fb19` and reconciliation package commit `6db53bd` are distinct references and must not be conflated.

**Chapter 4 use:** bounded boundary and failure-mode observations; not proof of universal semantic equivalence, invariant completeness, observation sufficiency or scalar-metric validity.

### 13.4 Updated source and claim disposition

| Evidence stream | Reference-repository status | Permitted dissertation treatment |
|---|---|---|
| SCI-10 v0.2 | Executed/reproducible; bounded closure accepted; original #172 broader contract not fully satisfied | Historical bounded result with explicit limitations |
| SCI-11 v0.1 | Executed; local computational rerun; #173 bounded empirical reconciliation | Historical fixture-bounded composition/recovery diagnostics |
| SCI-13 v0.1 | Executed; local computational rerun; B/C/E confirmed, A/D inconclusive | Historical bounded failure-mode/boundary evidence |
| H1–H4 / E1–E4 | Not executed under the current dissertation confirmatory programme | Pending; no hypothesis acceptance/rejection |
| DSRM G6 | Authorization prerequisite remains separate from historical diagnostic records | Do not execute until G1–G5 and required institutional/research authorization are satisfied |

The former Section 11 repository-tree search conclusion is obsolete. The uploaded ZIP remains literature-search/review material and does not supply these SCI execution records. The reference-repository inspection does not itself run the code or independently revalidate the recorded executions; it verifies the presence and internal consistency of repository-recorded artifacts and their declared hashes/statuses. The raw artifact bytes, not only summaries, must remain the source for any later recalculation or independent replication.



## 14. Implemented source provenance register — 2026-12-27

A structured, source-preserving provenance register has been added to this dissertation repository:

- `evidence/external/universal-language/README.md`
- `evidence/external/universal-language/lens-evidence-provenance-v1.0.json`

The JSON register records the SCI-10 v0.2, SCI-11 v0.1 and SCI-13 v0.1 source artifact paths, Git blob IDs, available SHA-256 digests, execution/capture commit references, recorded outcomes, evidence status and limitations. The README defines the repository authority boundary and rules for citation and future verification.

The source fixtures, outputs and runners remain unchanged in `XXJanusXX/universal-language`; no duplicate raw evidence was introduced. The register is a provenance index, not an independent reproduction. Before formal archival release or submission, retrieve the raw source bytes at the recorded commits and recompute the listed SHA-256 digests. Preserve Git blob IDs separately from SHA-256 digests.

This implementation does not change the authorization boundary: current dissertation H1-H4/E1-E4 remain unexecuted; no SAP freeze, ethics determination, dataset admission, independent human review or confirmatory authorization is implied.


## 15. Reproducible provenance verifier implementation and raw-byte verification

A read-only verifier has been implemented at `scripts/verify_lens_evidence_provenance.py`, with tests in `tests/test_verify_lens_evidence_provenance.py` and operating instructions in `evidence/external/universal-language/VERIFIER.md`. It reads the provenance register, retrieves Git blob objects from a local source-repository clone, recomputes Git's blob SHA-1 framing and SHA-256 over raw blob bytes, and checks recorded commit/path associations. It emits a machine-readable JSON report and returns a non-zero exit code for missing objects or digest mismatches. It does not check out or modify source files and does not execute benchmark code.

A separate raw-byte verification was completed using immutable GitHub file retrieval at the recorded commit references. Files were requested as base64, decoded to bytes without text re-encoding, and SHA-256 was computed over those bytes. The returned Git blob IDs were also compared with the register. Results are recorded in `evidence/external/universal-language/raw-byte-verification-report-2026-12-27.json`:
- SCI-10 fixture and results: both Git blob identities and SHA-256 digests matched at execution commit `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5`.
- SCI-11 fixture, results and analysis: all three Git blob identities and SHA-256 digests matched at execution commit `43f945951ac4640aed48a71f0b5a5422a6bc3baf`.
- SCI-13 fixture: Git blob identity and SHA-256 digest matched at execution commit `bfd1c936b78f39f4d3de5908e205bbc29a68fb19`.
- SCI-13 results: Git blob identity and SHA-256 digest matched at the separately recorded package/reconciliation commit `6db53bd`, not at the execution commit. The two references remain distinct.

**Raw-byte verification outcome: 7/7 SHA-256 matches; 7/7 Git blob identity matches; zero mismatches.** This verifies the identity and integrity of these seven referenced objects against the register. It does not verify artifacts lacking recorded blob identities, execute benchmark code, or establish benchmark correctness or independent human replication. The local-clone verifier is implemented and its tests are included in CI; the raw-byte report above was generated by direct byte retrieval and digest computation, not by claiming a local-clone invocation of the utility.

No empirical or research authorization status is changed by this engineering and provenance work. No SAP freeze, ethics approval, dataset admission, human-review signoff, pilot authorization or confirmatory execution authorization is implied.


## 16. Sole-researcher and source-eligibility clarification — 2026-12-27

The current study design uses the principal researcher as the sole initial assessor. The protocol does not require two annotators, inter-rater reliability or a third adjudicator. Source-derived researcher assessments are not independent external ground truth. H3 retains its separate independent-reference requirement; any synthetic oracle reference is limited to the deterministic operators and cases it defines and must be admitted by the frozen SAP.

Public dataset use is governed by source licence, access conditions, attribution, exact revision, data handling and the applicability of institutional rules. Institutional ethics review is not presumed mandatory solely because a public licensed dataset is used without external human participants or restricted personal data. Document any applicable determination. No blanket formal dataset-admission requirement is imposed; maintain a source-eligibility and provenance record.

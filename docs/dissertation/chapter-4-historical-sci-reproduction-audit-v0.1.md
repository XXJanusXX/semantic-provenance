# Chapter 4 Historical SCI-10/11/13 Reproduction Audit Record v0.1

**Status:** LOCAL HISTORICAL REPRODUCTION COMPLETED — PROVENANCE RECONCILIATION OPEN  
**Audit date:** 2026-12-27  
**Dissertation repository:** `XXJanusXX/semantic-provenance`  
**Historical execution source:** `XXJanusXX/universal-language`  
**Methodological frame:** Design Science Research Methodology (DSRM)

## 1. Purpose and scope

This record consolidates the local macOS reproduction of the historical SCI-10 v0.2.0, SCI-11 v0.1.0 and SCI-13 v0.1.0 fixture executions. The objective was to execute the historical runners at their pinned source revisions, preserve the pre-execution artifacts, and compare regenerated outputs with the committed historical artifacts.

This is a **historical computational-reproducibility audit**. It is not a new experiment, pilot, prospective benchmark admission, independent ground-truth adjudication, or confirmatory test of H1–H4. It does not authorize data access, recruitment, annotation, E0–E8 execution, or DSRM G6.

## 2. Execution environment and method

The operator executed the commands on an Apple-silicon Mac mini in a dedicated virtual environment under:

- CPython: `3.13.5`
- pip: `26.3.1`
- `jsonschema==4.26.0`
- `rpds-py==2026.6.3`
- `pip check`: passed

The shell prompt displayed both `(.venv)` and `(base)`; the benchmark commands explicitly invoked `$HOME/work/lens-historical-audit/.venv/bin/python`. The local environment capture files were written under `~/work/lens-historical-audit/outputs/`:

- `local-pip-freeze.txt`
- `macos-version.txt`
- `uname.txt`
- `python-version.txt`

The full historical pip-freeze captures contain machine-local Anaconda build URLs and were not blindly installed. The locally resolved transitive dependencies were reported as newer than those in the historical captures. Accordingly, this audit establishes output reproducibility under the recorded local interpreter and pinned direct dependencies; it does not claim bit-identical dependency environments.

The original historical worktrees were checked at the following commits. Each `git status --short` returned no changes:

| Worktree | Pinned commit | Worktree status |
|---|---|---|
| SCI-10 | `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5` | Clean |
| SCI-11 | `43f945951ac4640aed48a71f0b5a5422a6bc3baf` | Clean |
| SCI-13 | `6db53bd6b1051281516122bf7ef7e2b91c9e775f` | Clean |

SCI-11 and SCI-13 were executed from isolated archive copies with pre-execution baselines preserved outside the copies. SCI-10 wrote its reproduced result to a separate output path. Historical source fixtures, schemas and committed results were not overwritten.

## 3. Reproduction outcomes

### 3.1 SCI-10 v0.2.0

**Source commit:** `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5`  
**Runner:** `scripts/run_sci10_benchmark.py`  
**Explicit fixture:** `fixtures/lens/semantic-integrity-benchmark-v0.2.json`  
**Explicit schema:** `schemas/lens/semantic-integrity-benchmark-v0.2.schema.json`  
**Reproduced output:** `outputs/sci10-v02-macos-reproduced.results.json`

The runner's defaults select v0.1. The reproduction explicitly supplied the v0.2 fixture and v0.2 schema, avoiding accidental execution of the wrong benchmark version.

| Output | Value |
|---|---:|
| Cases | 26 |
| Endpoint agreements with declared fixture labels | 26 |
| Endpoint mismatches | 0 |
| EQ | 6 |
| NEQ | 18 |
| IND | 2 |
| Runner status | `COMPLETE` / `PASS` |

SHA-256 identities:

| Artifact | SHA-256 |
|---|---|
| v0.2 fixture | `06a4aa6d6f34daf27018603a8ae45000d5555cc963e1ae20eabb0112d458c1e7` |
| Historical committed result | `2f3110725c3d523ad0c284910a741f233eae5425977879c3102576fdd341b2b9` |
| Mac reproduced result | `2f3110725c3d523ad0c284910a741f233eae5425977879c3102576fdd341b2b9` |
| v0.2 schema | `6f1f340db88e9e040e4f5b664478f5055ed9d48a358dad3475d5ad27d4bfd3da` |

Byte comparisons reported:

- Fixture: BYTE IDENTICAL.
- Historical result versus Mac reproduced result: BYTE IDENTICAL.
- Schema: BYTE IDENTICAL.

**Disposition:** historical SCI-10 v0.2 execution reproduced; 3/3 artifact comparisons passed.

**Interpretation boundary:** 26/26 is agreement with the benchmark's declared fixture labels. Two cases are indeterminate. The binary determinate subset is 24 cases; the two IND cases must not be silently included in binary confusion-matrix denominators. This reproduction does not independently validate the labels or establish population-level performance.

### 3.2 SCI-11 v0.1.0

**Source commit:** `43f945951ac4640aed48a71f0b5a5422a6bc3baf`  
**Runner:** `scripts/run_sci11_transformation_chain.py`

| Output | Value |
|---|---:|
| Cases | 11 |
| Endpoint agreements | 11 |
| Endpoint mismatches | 0 |
| Runner status | `COMPLETE` / `PASS` |

SHA-256 identities:

| Artifact | Historical baseline SHA-256 | Reproduced SHA-256 |
|---|---|---|
| Fixture | `e35d8798e7918ea5b1d815cfef7102e299706cf0541c5e0f133c2463e8e711da` | `e35d8798e7918ea5b1d815cfef7102e299706cf0541c5e0f133c2463e8e711da` |
| Results | `346707e6f2a41983b0225a9564f77dbed72894e1fda67ea1a3e19a53582a91b6` | `346707e6f2a41983b0225a9564f77dbed72894e1fda67ea1a3e19a53582a91b6` |
| Analysis | `505345254938d5c99645c50cd04eb227333565dd61419a1fb9d007a08e87c284` | `505345254938d5c99645c50cd04eb227333565dd61419a1fb9d007a08e87c284` |

All three `cmp` checks reported BYTE IDENTICAL.

**Disposition:** historical SCI-11 execution reproduced; 3/3 artifact comparisons passed.

**Interpretation boundary:** the historical analysis uses 10,000 bootstrap resamples with seed `20260927`. Its intervals describe fixture uncertainty and are not population confidence intervals. The local rerun does not by itself close the measurement-provenance gaps in the historical manifest.

### 3.3 SCI-13 v0.1.0

**Source commit:** `6db53bd6b1051281516122bf7ef7e2b91c9e775f`  
**Runner:** `scripts/run_sci13_boundary.py`

| Output | Value |
|---|---:|
| Cases | 7 |
| Endpoint agreements | 7 |
| Endpoint mismatches | 0 |
| Runner status | `COMPLETE` / `PASS` |

The runner retained the seven declared boundary classifications, including indeterminate observation cases and cases where integrity does not establish semantic equivalence.

SHA-256 identities:

| Artifact | SHA-256 |
|---|---|
| Fixture | `2214be10ad40b6235258cbbc355e26fd33907d85edf3ea5740a8083d1092dd02` |
| Historical committed result | `cb304abf15eaa327fce7de87c6c435c515ae6d3230935f51d8b09ec840fe1feb` |
| Mac reproduced result | `cb304abf15eaa327fce7de87c6c435c515ae6d3230935f51d8b09ec840fe1feb` |
| Input schema | `32f32d53c0037c7712bedf098b902f03d9a76b55158dbee77e83436852ea447d` |
| Results schema | `be3d926f51df963ee331c920ec1e3294c443b9d1e4063d55368e38cacb078fd7` |

All four `cmp` checks reported BYTE IDENTICAL: fixture, result, input schema and results schema.

**Disposition:** historical SCI-13 execution reproduced; 4/4 artifact comparisons passed.

**Interpretation boundary:** the seven classifications remain bounded to the seven declared fixture cases. Reproducibility is not an independent semantic oracle and does not establish a universal semantic-equivalence theorem or semantic-loss composition law.

## 4. Consolidated result

| Programme | Cases | Agreements | Mismatches | Byte-identical comparisons |
|---|---:|---:|---:|---:|
| SCI-10 v0.2.0 | 26 | 26 | 0 | 3/3 |
| SCI-11 v0.1.0 | 11 | 11 | 0 | 3/3 |
| SCI-13 v0.1.0 | 7 | 7 | 0 | 4/4 |
| **Total** | **44** | **44** | **0** | **10/10** |

The aggregate 44/44 is a sum of three separate fixture-level endpoint-agreement results. It is not a pooled estimate of detector accuracy, a population performance measure, or a new independent sample.

## 5. Provenance and authority reconciliation still required

The local reproduction does not erase deficiencies in the historical measurement records.

### 5.1 SCI-10 v0.2 authority

The historical SCI-12 Benchmark Authority Gate states that SCI-10 v0.2 is **NOT YET ELIGIBLE** as the frozen comparative benchmark authority. The gate identifies outstanding SCI-10 closure requirements, including broader balanced benchmark promotion, explicit independent oracle review/signoff, contamination/leakage audit, and remaining held-out transformation/representation coverage.

The v0.2 ground-truth review artifact also records reviewer decisions as pending. The v0.2 historical result and its exact reproduction hash must therefore remain historical/development evidence; they must not be promoted to confirmatory benchmark authority by this audit.

The expected v0.2 execution manifest was not present in the pinned SCI-10 checkout; only the v0.1 manifest was found. The v0.1 manifest is not a substitute for a v0.2 execution manifest. A dedicated v0.2 manifest and formal #172 reconciliation remain outstanding.

### 5.2 SCI-11 measurement provenance

The SCI-11 manifest at the pinned source commit is marked `PARTIAL_EXECUTION_RECORD`. It records 11 cases and 11 endpoint agreements, but lists missing or incomplete items including a complete runtime/environment manifest, complete model/software dependency lock, dedicated measurement evidence-record instance, SHA-256 manifest for every derived artifact, and independent end-to-end rerun record.

The manifest's recorded execution commit is `281706bc45496619bbb1efe025fa5265bd6dc2c4`, which differs from the pinned local reproduction commit `43f945951ac4640aed48a71f0b5a5422a6bc3baf`. The present audit adds a local reproduction at the latter commit; it does not silently rewrite the historical manifest's execution identity or close all of its provenance dependencies.

### 5.3 SCI-13 measurement provenance

The SCI-13 manifest is marked `PARTIAL_EXECUTION_RECORD` and its closure state is `EVIDENCED — PENDING FINAL MEASUREMENT-PROVENANCE REVIEW`. Its recorded execution commit is `bfd1c936b78f39f4d3de5908e205bbc29a68fb19`, while this local reproduction used `6db53bd6b1051281516122bf7ef7e2b91c9e775f`. The runner blob and fixture/schema/result hashes match the historical artifact identities recorded in the manifest. The new reproduction does not replace the manifest's execution identity or close the pending review.

## 6. Evidence limitations

1. The local environment used the pinned direct dependencies, but transitive dependency versions differed from historical captures. This is an environment difference, not evidence of an output discrepancy.
2. The shell displayed both the virtual environment and Conda base environment as active. The commands invoked the explicit virtual-environment Python executable; the shell context should remain disclosed.
3. The terminal outputs were supplied as an execution transcript. The commands were not consistently wrapped in `tee` to create standalone per-run stdout log files. Preserve the transcript and the machine-generated environment captures with the local evidence package.
4. This audit records aggregate runner output and artifact hashes. It does not add a new independent human review of every ground-truth case.
5. The local Mac rerun is computational reproduction by the same research operator, not an independent-operator replication.
6. Exact artifact identity cannot resolve whether the benchmark design, ground truth, split independence, metric estimand or statistical protocol is scientifically adequate.

## 7. Chapter 4 and DSRM disposition

This audit can support closure of the **historical SCI-10/11/13 recalculation and byte-reconciliation subtask** in Chapter 4, subject to review and acceptance of this record and preservation of the referenced local evidence files.

It does not close E1–E4 or any prospective comparative evaluation. It does not resolve:

- the approved proposal versus current RQ/H architecture discrepancy;
- the authority conflict between SF and SL for the H1 primary endpoint;
- final SAP freeze and analysis-unit/estimand decisions;
- independent annotation and adjudication;
- candidate dataset eligibility, licensing, privacy and ethics clearance;
- SCI-10 v0.2 benchmark-authority closure;
- the outstanding SCI-11 and SCI-13 measurement-provenance reviews.

Under the approved DSRM, this record is evidence for the evaluation/reporting work on historical artifacts only. It is not evidence that DSRM G1–G5 are closed, and it does not authorize G6. G6 remains prohibited until G1–G5 are formally closed and explicit authorization is documented.

## 8. Local evidence package and retention

Retain the following local material under `~/work/lens-historical-audit/`:

- environment captures in `outputs/`;
- SCI-10 preserved baselines under `baseline/sci10/`;
- SCI-11 preserved baselines under `baseline/sci11/`;
- SCI-13 preserved baselines under `baseline/sci13/`;
- SCI-10 reproduced result under `outputs/sci10-v02-macos-reproduced.results.json`;
- the isolated SCI-11 and SCI-13 reproduction copies and their baseline directories;
- the terminal transcript containing runner outputs, hashes and byte-comparison outcomes.

Before attaching any machine-generated files to the repository, inspect them for usernames, absolute home-directory paths, environment secrets and unrelated local configuration. Do not commit raw full pip-freeze files if they disclose machine-local package URLs or other unnecessary machine-specific details.

## 9. Source references

Historical source identities are in `XXJanusXX/universal-language` at the immutable commits listed above. Key authority/provenance records include:

- `docs/governance/lens/thesis-control/LENS-SCI12-BENCHMARK-AUTHORITY-v0.1.md` at SCI-10 commit `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5`.
- `docs/governance/lens/thesis-control/LENS-SCI-10-V02-GROUND-TRUTH-REVIEW-v0.1.md` at the SCI-10 commit.
- `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI11-v0.1.json` at SCI-11 commit `43f945951ac4640aed48a71f0b5a5422a6bc3baf`.
- `docs/governance/lens/closure/LENS-MEASUREMENT-RUN-MANIFEST-SCI13-v0.1.json` at SCI-13 commit `6db53bd6b1051281516122bf7ef7e2b91c9e775f`.

The dissertation source of truth remains `XXJanusXX/semantic-provenance`. The historical `universal-language` repository is referenced here only for immutable execution artifacts and their authority records.

---

**Audit conclusion:** SCI-10 v0.2.0, SCI-11 v0.1.0 and SCI-13 v0.1.0 were successfully rerun at their pinned historical source revisions. All 44 fixture cases agreed with their declared expected endpoint labels, with zero reported mismatches. All 10 applicable artifact comparisons were byte-identical. The result is a successful historical computational-reproduction audit, with benchmark authority, independent ground-truth review and final measurement-provenance reconciliation explicitly remaining open.

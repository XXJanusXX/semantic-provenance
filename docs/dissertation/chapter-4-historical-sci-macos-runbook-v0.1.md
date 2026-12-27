# Chapter 4 Historical SCI-10/11/13 Recalculation — Local macOS Runbook v0.1

**Status:** EXECUTION PLAN — NOT YET RUN IN THE CURRENT MAC ENVIRONMENT  
**Purpose:** Reproduce the already-recorded historical SCI-10, SCI-11 and SCI-13 fixture executions on an Apple-silicon macOS machine, compare regenerated outputs byte-for-byte with the committed results, and capture a new local execution record.  
**Dissertation repository:** `XXJanusXX/semantic-provenance`  
**Historical source repository:** `XXJanusXX/universal-language` (read-only evidence source for this task)

---

## 1. Scope and safeguards

This runbook is limited to historical, deterministic fixture reproduction. It does not authorize or initiate E0–E8, a pilot, recruitment, annotation, candidate-dataset access, or confirmatory G6 execution.

The three benchmark packages must be executed at their **original execution commits**, not against the latest `universal-language` main branch. The later repository state contains subsequent implementation and research-authority changes; silently using it would confound reproduction with software migration.

| Programme | Immutable execution commit | Benchmark cases | Historical result SHA-256 | Purpose |
|---|---|---:|---|---|
| SCI-10 v0.2.0 | `82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5` | 26 | `2f3110725c3d523ad0c284910a741f233eae5425977879c3102576fdd341b2b9` | Semantic-integrity fixture; 24 determinate and 2 IND |
| SCI-11 v0.1.0 | `43f945951ac4640aed48a71f0b5a5422a6bc3baf` | 11 | `346707e6f2a41983b0225a9564f77dbed72894e1fda67ea1a3e19a53582a91b6` | Transformation-chain and descriptive statistical analysis |
| SCI-13 v0.1.0 | `6db53bd6b1051281516122bf7ef7e2b91c9e775f` | 7 | `cb304abf15eaa327fce7de87c6c435c515ae6d3230935f51d8b09ec840fe1feb` | Boundary and failure-mode fixture |

The SCI-10 v0.2 fixture is explicitly historical/development evidence in the later research authority. Do not promote it to a prospective confirmatory population. The SCI-11 bootstrap intervals are descriptive fixture uncertainty, not population confidence intervals. SCI-13 boundary classifications remain bounded to the seven executed cases.

The source commit, fixture, runner, validator and result artifacts are not to be edited. All regenerated files and logs must be written to a separate audit output directory. The source repository must finish with a clean working tree.

## 2. Exact source artifact identities

Git blob IDs identify the committed files; SHA-256 values identify the raw file bytes. Record both. Do not confuse a Git blob ID with a SHA-256 digest.

### SCI-10 v0.2.0

- Fixture: `fixtures/lens/semantic-integrity-benchmark-v0.2.json`
  - Git blob: `bb8cd4ee5e37da3246532c1dec7f2131cfb95d2c`
  - SHA-256: `06a4aa6d6f34daf27018603a8ae45000d5555cc963e1ae20eabb0112d458c1e7`
- Committed result: `fixtures/lens/semantic-integrity-benchmark-v0.2.results.json`
  - Git blob: `3597a659ead6e11e4a2b4548996932a9cf286743`
  - SHA-256: `2f3110725c3d523ad0c284910a741f233eae5425977879c3102576fdd341b2b9`
- Runner: `scripts/run_sci10_benchmark.py`
  - Git blob: `73acf333f312fe1a1d9441fea9c7a55270725ae7`
  - SHA-256 in the SCI-10 v0.2 measurement manifest: `8865fb47f27905ba13f74d4fb515b11398bb3c11e2448b01c213831f756c4d44`
- Validator: `scripts/lens_invariants.py`
  - Git blob: `3febe42ce26025436ed56a5426e2e756b34e8db5`
- Benchmark schema: `schemas/lens/semantic-integrity-benchmark-v0.2.schema.json`
  - Git blob: `d6c92e2e169d36d420788dbcdb0d84f7b5172e4d`

### SCI-11 v0.1.0

- Fixture: `fixtures/lens/lens-sci11-transformation-chain-v0.1.json`
  - Git blob: `da58a90ae01f91657809ffba41da53f62b788c42`
  - SHA-256: `e35d8798e7918ea5b1d815cfef7102e299706cf0541c5e0f133c2463e8e711da`
- Committed result: `fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json`
  - Git blob: `f2a4d25e8ea2bbf0e601a0a6ae664ce9c8060963`
  - SHA-256: `346707e6f2a41983b0225a9564f77dbed72894e1fda67ea1a3e19a53582a91b6`
- Runner: `scripts/run_sci11_transformation_chain.py`
  - Git blob at the execution commit: `a70fe88c1b9bc113989c3aad80f724ec4ef013b9`
- Validator: `scripts/lens_invariants.py`
  - Git blob: `3febe42ce26025436ed56a5426e2e756b34e8db5`
- Benchmark schema: `schemas/lens/lens-sci11-transformation-chain.schema.json`
  - Git blob: `c14a0a83be8eb3cad70b8d8fc73f51d6bf7ffc6d`
- Statistical contract: 10,000 bootstrap resamples, seed `20260927`; intervals are descriptive fixture summaries only.

### SCI-13 v0.1.0

- Fixture: `fixtures/lens/lens-sci13-boundary-v0.1.json`
  - Git blob: `d0181847699289d5f1625413ef86af2ccd5dad0d`
  - SHA-256: `2214be10ad40b6235258cbbc355e26fd33907d85edf3ea5740a8083d1092dd02`
- Committed result: `fixtures/lens/lens-sci13-boundary-v0.1.results.json`
  - Git blob: `0e9b44997c960518fa2ac6db1e8aeaca43973c74`
  - SHA-256: `cb304abf15eaa327fce7de87c6c435c515ae6d3230935f51d8b09ec840fe1feb`
- Runner: `scripts/run_sci13_boundary.py`
  - Git blob: `ddce3346e05c131cf60cd6a64b54ccc9262db6e6`
- Validator: `scripts/lens_invariants.py`
  - Git blob: `3febe42ce26025436ed56a5426e2e756b34e8db5`
- Schemas:
  - `schemas/lens/lens-sci13-boundary.schema.json` — Git blob `3e34d52447a652837499fce1b9ad2826e4b1a8a0`
  - `schemas/lens/lens-sci13-boundary-results.schema.json` — Git blob `43d614abf86e25d0ddcb122b5e9d61b4a6422a31`

## 3. macOS / Apple-silicon environment

Target environment: Apple-silicon Mac mini, macOS, CPython 3.13.5 (the previously captured SCI-11 runtime used CPython 3.13.5 on Darwin arm64).

Use a dedicated virtual environment. The three historical dependency captures all record `jsonschema==4.26.0` and `rpds-py==2026.6.3`. Their full pip-freeze files contain machine-local Anaconda build URLs and should be retained as provenance references, not blindly installed on a different machine.

Minimum runner environment:

- CPython 3.13.5 (record the actual version; do not silently claim a match if different).
- `jsonschema==4.26.0`
- `rpds-py==2026.6.3`

Create the environment outside the source worktrees:

```bash
mkdir -p "$HOME/work/lens-historical-audit"/{outputs,logs}
cd "$HOME/work/lens-historical-audit"

python3.13 --version
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "jsonschema==4.26.0" "rpds-py==2026.6.3"
python -m pip check
python -m pip freeze > outputs/local-pip-freeze.txt
sw_vers > outputs/macos-version.txt
uname -a > outputs/uname.txt
python --version > outputs/python-version.txt
```

If the machine does not have Python 3.13.5, stop and record the mismatch before deciding whether to install that exact interpreter. Do not alter the historical fixture, runner or validator to accommodate a local environment.

## 4. Clone and create immutable worktrees

```bash
cd "$HOME/work/lens-historical-audit"
git clone https://github.com/XXJanusXX/universal-language.git source
cd source
git fetch origin --prune

git fetch origin 82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5
git fetch origin 43f945951ac4640aed48a71f0b5a5422a6bc3baf
git fetch origin 6db53bd6b1051281516122bf7ef7e2b91c9e775f

git worktree add --detach ../sci10 82e2a4d748f8a0f5f020595eb70c019f2ddbfbf5
git worktree add --detach ../sci11 43f945951ac4640aed48a71f0b5a5422a6bc3baf
git worktree add --detach ../sci13 6db53bd6b1051281516122bf7ef7e2b91c9e775f

git -C ../sci10 status --short
git -C ../sci11 status --short
git -C ../sci13 status --short
```

All three status commands must be empty before execution. Verify each checkout:

```bash
git -C ../sci10 rev-parse HEAD
git -C ../sci11 rev-parse HEAD
git -C ../sci13 rev-parse HEAD
```

The output must match the three full commit IDs in Section 1.

## 5. Execute SCI-10 v0.2.0

Run the original SCI-10 runner with explicit v0.2 fixture and schema paths. The runner's default fixture path is v0.1, so omitting these arguments would execute the wrong benchmark version.

```bash
cd "$HOME/work/lens-historical-audit/sci10"
source "$HOME/work/lens-historical-audit/.venv/bin/activate"

python -m scripts.run_sci10_benchmark \
  fixtures/lens/semantic-integrity-benchmark-v0.2.json \
  --schema schemas/lens/semantic-integrity-benchmark-v0.2.schema.json \
  --output "$HOME/work/lens-historical-audit/outputs/sci10-recalculated.results.json" \
  2>&1 | tee "$HOME/work/lens-historical-audit/logs/sci10-run.log"

cmp fixtures/lens/semantic-integrity-benchmark-v0.2.results.json \
  "$HOME/work/lens-historical-audit/outputs/sci10-recalculated.results.json"

shasum -a 256 fixtures/lens/semantic-integrity-benchmark-v0.2.json
shasum -a 256 fixtures/lens/semantic-integrity-benchmark-v0.2.results.json
shasum -a 256 "$HOME/work/lens-historical-audit/outputs/sci10-recalculated.results.json"
git hash-object fixtures/lens/semantic-integrity-benchmark-v0.2.json
git hash-object fixtures/lens/semantic-integrity-benchmark-v0.2.results.json
git hash-object scripts/run_sci10_benchmark.py
git hash-object scripts/lens_invariants.py
```

Expected: 26 cases; detector counts EQ=6, NEQ=18, IND=2; 26 agreements; zero mismatches; regenerated output byte-for-byte identical to the committed result. The binary determinate subset is 24 cases only; do not include IND cases in binary confusion-matrix denominators.

## 6. Execute SCI-11 v0.1.0

The SCI-11 runner writes its result and analysis files inside the worktree. Preserve the committed files first; the worktree is disposable and must not be pushed.

```bash
cd "$HOME/work/lens-historical-audit/sci11"
source "$HOME/work/lens-historical-audit/.venv/bin/activate"

cp fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json \
  "$HOME/work/lens-historical-audit/outputs/sci11-committed.results.json"
cp fixtures/lens/lens-sci11-transformation-chain-v0.1.analysis.json \
  "$HOME/work/lens-historical-audit/outputs/sci11-committed.analysis.json"

python scripts/run_sci11_transformation_chain.py \
  2>&1 | tee "$HOME/work/lens-historical-audit/logs/sci11-run.log"

cmp "$HOME/work/lens-historical-audit/outputs/sci11-committed.results.json" \
  fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json
cmp "$HOME/work/lens-historical-audit/outputs/sci11-committed.analysis.json" \
  fixtures/lens/lens-sci11-transformation-chain-v0.1.analysis.json

shasum -a 256 fixtures/lens/lens-sci11-transformation-chain-v0.1.json
shasum -a 256 fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json
shasum -a 256 fixtures/lens/lens-sci11-transformation-chain-v0.1.analysis.json
git hash-object fixtures/lens/lens-sci11-transformation-chain-v0.1.json
git hash-object fixtures/lens/lens-sci11-transformation-chain-v0.1.results.json
git hash-object scripts/run_sci11_transformation_chain.py
git hash-object scripts/lens_invariants.py
```

Expected: 11 cases; 11 endpoint agreements; zero mismatches; result and analysis outputs byte-for-byte identical to their committed artifacts. Preserve the stage-level invariant vectors and descriptive statistics. Do not interpret bootstrap intervals as population confidence intervals.

If the analysis file is absent at the pinned commit, stop and inspect the exact commit tree rather than silently generating a replacement protocol. Record the discrepancy for reconciliation.

## 7. Execute SCI-13 v0.1.0

```bash
cd "$HOME/work/lens-historical-audit/sci13"
source "$HOME/work/lens-historical-audit/.venv/bin/activate"

cp fixtures/lens/lens-sci13-boundary-v0.1.results.json \
  "$HOME/work/lens-historical-audit/outputs/sci13-committed.results.json"

python -m scripts.run_sci13_boundary \
  2>&1 | tee "$HOME/work/lens-historical-audit/logs/sci13-run.log"

cmp "$HOME/work/lens-historical-audit/outputs/sci13-committed.results.json" \
  fixtures/lens/lens-sci13-boundary-v0.1.results.json

shasum -a 256 fixtures/lens/lens-sci13-boundary-v0.1.json
shasum -a 256 fixtures/lens/lens-sci13-boundary-v0.1.results.json
git hash-object fixtures/lens/lens-sci13-boundary-v0.1.json
git hash-object fixtures/lens/lens-sci13-boundary-v0.1.results.json
git hash-object scripts/run_sci13_boundary.py
git hash-object scripts/lens_invariants.py
```

Expected: 7 cases; 7 endpoint agreements; zero mismatches; regenerated result byte-for-byte identical to the committed artifact. Preserve all boundary classes, including inconclusive classifications. Do not infer a universal theorem from the fixture.

## 8. Reconciliation and report generation

Only classify a programme as **REPRODUCED** if all applicable checks pass:

1. Correct immutable execution commit checked out.
2. Fixture, runner, validator and schema Git blob IDs match the identities above.
3. Raw fixture SHA-256 matches the recorded manifest.
4. Original runner completes successfully.
5. Regenerated output matches the committed output byte-for-byte (`cmp` exit code 0).
6. Regenerated output SHA-256 matches the recorded historical value.
7. Case IDs and denominators reconcile exactly; no case is dropped, duplicated or silently recoded.
8. The source worktree is clean except for expected generated outputs in the two runner worktrees; no changes are pushed.

If a byte comparison fails, retain both outputs and logs. Do not overwrite the committed result, edit the runner, adjust the expected values, or declare success. Classify the difference as environment, dependency, source-identity, serialization, nondeterminism or unexplained, and investigate before interpreting metrics.

The final report should contain, for each programme:

- exact execution commit and source artifact identities;
- machine/runtime/dependency capture;
- command and exit status;
- committed and regenerated result hashes;
- byte-comparison result;
- case-level reconciliation table (case ID, truth, expected adjudication, detector adjudication, agreement, split/boundary class);
- recomputed descriptive counts and metrics;
- deviations, limitations and unresolved provenance gaps.

A successful rerun proves computational reproducibility of the declared historical fixture under the recorded execution path. It does **not** establish independent human ground truth, prospective holdout independence, population validity, causal effect, or confirmatory H1–H4 results.

## 9. Final local evidence package

Store outputs outside the source repository:

```text
~/work/lens-historical-audit/
  outputs/
    local-pip-freeze.txt
    macos-version.txt
    uname.txt
    python-version.txt
    sci10-recalculated.results.json
    sci11-committed.results.json
    sci11-committed.analysis.json
    sci13-committed.results.json
    sha256-manifest.txt
    historical-sci-recalculation-report.md
  logs/
    sci10-run.log
    sci11-run.log
    sci13-run.log
  source/
  sci10/
  sci11/
  sci13/
```

The completed report and machine-generated evidence package should be reviewed before adding them to `semantic-provenance`. Record the local machine identity only at the level required for reproducibility; do not commit usernames, home-directory paths, tokens, or unrelated environment secrets.

---

## 10. Chapter 4 interpretation boundary

This work can close the **historical SCI evidence recalculation** portion of Chapter 4 if the local reruns and case-level reconciliation succeed. It does not close E1–E4, does not resolve the SF-versus-SL primary endpoint authority conflict, does not resolve the approved-proposal versus current RQ/H architecture discrepancy, and does not satisfy DSRM G1–G5.

The next step after this local run is a reviewed, case-level reconciliation report in `semantic-provenance`, followed by the separately gated authority and protocol work. No G6 execution is permitted until G1–G5 and explicit authorization are documented.

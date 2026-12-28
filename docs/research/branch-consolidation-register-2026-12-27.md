# Branch Consolidation Register — 2026-12-27

**Repository:** `XXJanusXX/semantic-provenance`  
**Integration target:** `main`  
**Audited main SHA:** `ac298b1b711063d233495a451b4eeebe727fe955`  
**Register branch base:** `main` at the audited SHA  
**Status:** audit and disposition proposal; no source PR merged, closed, rebased, or force-pushed by this register.

## 1. Consolidation policy

1. Preserve the approved three-RQ/four-hypothesis structure and DSRM as the overarching methodology.
2. Keep engineering verification separate from empirical findings and authorization.
3. Do not merge a stacked PR before its base is integrated or otherwise reconciled.
4. Preserve the original source branches, commit SHAs, PR discussion and CI evidence.
5. Resolve overlapping implementations by retaining one canonical module/API and porting non-duplicate improvements with tests.
6. Re-run CI on the exact post-rebase/post-integration head. Earlier successful CI is historical evidence, not validation of a changed SHA.
7. Do not interpret GitHub's mergeable flag as technical approval, independent review, or research authorization.

## 2. Immediate correctness/readiness consolidation set

| PR | Head branch | Base | Head SHA | Scope | Recorded CI | Disposition |
|---|---|---|---|---|---|---|
| #11 | `research/correctness-hardening-and-research-readiness-20261226` | `main` | `a3a991b66152f70a1f6e66ed7aded941aaa18daf` | Correctness hardening, protocol/readiness, adapters, source register and tests; 89 files | PR workflow #837 passed | Primary integration candidate; complete independent technical review before merge |
| #30 | `fix/acquisition-preflight-adversarial-coverage-20261227` | PR #11 branch | `3d325d8ea92aa8d338830bd5b6c7a4153dacf7dc` | OpenAlex acquisition and replication-preflight adversarial tests | PR description records exact-head push and PR workflows passed | Stacked child; integrate after #11, then rerun CI |
| #36 | `feat/rq1-wp1-semantic-contract-hardening-20261227` | `main` | `32a8999e3eb137cb809d9f821cc32b6ae1e1e946` | Semantic path extraction and cross-record validation | PR workflow #831 passed | Do not merge directly; selectively port improvements into #11 canonical path/validation modules |
| #37 | `feat/rq2-wp1-signature-adversarial-coverage-20261227` | `main` | `109521571219afadb385c70be879c78e791daf40` | Ed25519 negative-test coverage | PR workflow #845 passed | Focused RQ2 candidate; review test coverage against #11 crypto implementation, then integrate and rerun CI |
| #38 | `feat/rq3-wp1-manifest-verification-hardening-20261227` | `main` | `b0f93f58e276f93380f070a7b8f0911eb5a7af3a` | Dataset manifest schema-version verification | PR workflow #849 passed | Port the schema-version equality check and regression test into #11 benchmark contract; do not merge its old-base file wholesale |
| #39 | `docs/execution-readiness-matrix-v0.1-20261227` | PR #11 branch | `d45ce05f0355d32d2b3a2b6a059a1e82aed3adbe` | RQ/H/condition/dataset/SAP/DSRM readiness matrix | PR workflow #850 passed | Stacked documentation child; integrate after #11 and reconcile its claims with controlling approved artifacts |
| #40 | `feat/rq1-wp2-invariant-registry-reconciliation-20261227` | `main` | `23997e8f573d59680da913750c539aa51a798bb7` | Applicability decisions, reconciliation findings and registry schema | PR workflow #857 passed | Do not merge directly; port distinct contracts into existing #11 modules after resolving schema compatibility issues |

### 2.1 PR #36 — RQ1 WP1 overlap findings

The #11 branch already contains:
- `semantic_paths.py`: typed path parsing/resolution, including quoted properties, array indexes and missing-versus-null state.
- `semantic_validation.py`: cross-record validation, globally unique identifiers, reference checks and applicability evaluation.
- `semantic_extraction.py`: the earlier structured extraction API, currently using its own simpler dotted-path parser.

PR #36 adds a second path parser inside `semantic_extraction.py`, a second `semantic_validation.py` implementation with different report types and issue codes, and related tests.

**Required reconciliation:**
- Make `semantic_paths.py` the single parser/resolver used by extraction, registry validation and other consumers.
- Port PR #36's typed path and missing/null regression cases into the canonical extraction API without maintaining a second grammar.
- Retain the #11 `semantic_validation.py` contract as canonical. Compare PR #36's additional malformed-member and reference cases and port any missing cases into that module.
- Do not replace the #11 validation report/API with PR #36's incompatible report types.
- Reconcile package metadata and test coverage, then run the complete suite.

### 2.2 PR #38 — RQ3 WP1 overlap findings

PR #11's `benchmark_contract.py` has already evolved beyond the version on `main`: it includes source references, source-register digest binding and source admission checks. PR #38 was created against the older `main` version.

**Required reconciliation:** port the check that rebuilt manifest `schema_version` equals the supplied manifest's `schema_version`, and port the regression test, into the #11 version of `benchmark_contract.py`. Preserve all source-register and provenance checks from #11. Do not replace the evolved file with PR #38's older-base version.

### 2.3 PR #40 — RQ1 WP2 overlap and compatibility findings

The #11 branch already contains:
- `semantic_reconciliation.py`: structural change taxonomy, duplicate-ID rejection, Decimal-based unit comparison and deterministic record reconciliation.
- `invariant_registry.py`: schema validation, semantic path validation, duplicate invariant checks, finite/non-negative tolerance checks and registry digesting.
- `schemas/invariant-registry.schema.json`: the existing versioned registry contract.

PR #40 adds valuable distinct concepts: explicit applicability decisions, UNKNOWN for unresolved contextual applicability, evidence-bearing reconciliation findings, controlled failure-mode metadata and stricter comparator/tolerance consistency.

**Blocking compatibility findings:**
- PR #40 introduces `minItems: 1` for the invariant array. The #11 baseline intentionally permits an empty array under the existing schema; its test fixture was corrected to test an actually invalid schema version rather than changing this contract. Do not introduce the new minimum without an approved protocol/schema decision and migration plan.
- PR #40's `pyproject.toml` is based on `main` and replaces the extended #11 `py-modules` inventory with a short legacy list. This would unregister numerous existing modules. Reconcile by adding only the new module to the #11 package inventory, if a separate module is retained.
- Both #11 and #40 define `semantic_reconciliation.py` with different public APIs and responsibilities. Do not overwrite the #11 structural reconciler. Prefer integrating applicability and evidence-bearing finding types into the canonical module or selecting a separately named module with explicit API ownership.
- Preserve #11's registry digest and supplied-schema validation boundary.
- Preserve the distinction between software-contract tests and empirical/confirmatory evidence.

## 3. Knowledge-graph enhancement chain

The following PRs form a sequential dependency chain; merge in dependency order only after reviewing the combined diff and exact-head CI:

| Order | PR | Branch | Base dependency | Disposition |
|---:|---:|---|---|---|
| 1 | #15 | `feat/knowledge-graph-revisions-v0.1` | `research/lens-24h-execution-20261227` | Review as first runtime increment; its base register PR #13 is not yet integrated |
| 2 | #16 | `feat/evidence-temporal-assertions-v0.1` | #15 branch | Stacked; integrate after #15 |
| 3 | #17 | `feat/prov-o-interoperability-v0.1` | #16 branch | Stacked; integrate after #16 |
| 4 | #19 | `feat/ontology-constraints-v0.1` | #17 branch | Stacked; integrate after #17 |
| 5 | #20 | `feat/reversible-entity-resolution-v0.1` | #19 branch | Stacked; integrate after #19 |
| 6 | #21 | `feat/conflict-adjudication-ledger-v0.1` | #20 branch | Stacked; integrate after #20 |
| 7 | #22 | `feat/graph-query-interoperability-v0.1` | #21 branch | Stacked; integrate after #21 |
| 8 | #23 | `feat/semantic-graph-diff-audit-v0.1` | #22 branch | Stacked; audit as test/CI increment |
| 9 | #24 | `feat/citation-answerability-checks-v0.1` | #23 branch | Stacked; integrate after #23 |
| 10 | #25 | `feat/research-execution-explainability-v0.1` | #24 branch | Stacked; integrate after #24 |
| 11 | #26 | `feat/deterministic-repository-intelligence-v0.1` | #25 branch | Stacked; integrate after #25 |
| 12 | #27 | `feat/incremental-knowledge-graph-build-v0.1` | #26 branch | Stacked; integrate after #26 |
| 13 | #28 | `feat/knowledge-graph-navigation-visualization-v0.1` | #27 branch | Stacked; integrate after #27 |
| 14 | #29 | `feat/temporal-structural-invariant-checks-v0.1` | #28 branch | Stacked; integrate after #28 |

PR #14 (`architecture/lens-knowledge-graph-enhancement-v0.1`) is a documentation/architecture proposal based on `main`; review it independently and reconcile it with the actual KGE implementation before adopting it. PR #12 (`feat/knowledge-graph-visualization-v0.1`) is also based on `main` and overlaps CI/package metadata; hold until its graph projection and workflow changes are reconciled with the integrated runtime chain.

PR #13 (`research/lens-24h-execution-20261227`) is the base of #15 and currently reports non-mergeable against its #11 parent. Resolve #11 first, then reconcile #13 and revalidate the dependent chain.

## 4. Chapter 4 evidence and dissertation documentation chain

| Order | PR | Branch | Base dependency | Disposition |
|---:|---:|---|---|---|
| 1 | #18 | `research/ch4-evidence-consolidation-20261227` | `main` | Review historical evidence ledger, byte-verification artifacts and provenance register |
| 2 | #31 | `research/ch4-traceability-register-20261227` | #18 branch | Stacked documentation child |
| 3 | #32 | `research/ch4-experiment-execution-plan-20261227` | #31 branch | Stacked DSRM-gated experiment plan |
| 4 | #33 | `research/ch4-historical-sci-macos-runbook-20261227` | #32 branch | Stacked historical reproduction runbook |
| 5 | #34 | `research/ch4-historical-sci-reproduction-audit-20261227` | #33 branch | Stacked historical reproduction audit |
| 6 | #35 | `research/ch3-ch4-completion-execution-plan-20261227` | #34 branch | Stacked Chapter 3/4 completion plan |

Preserve source evidence byte identity and the distinction between historical diagnostic evidence, engineering verification and prospective confirmatory evidence. Documentation must not imply that planned or historical work authorizes new experiments.

## 5. Three research workstream branches

The named branches `research/rq1-semantic-preservation`, `research/rq2-cryptographic-provenance` and `research/rq3-reproducible-evaluation` are historical workstream branches. Their current comparisons to `main` are divergent (respectively 50/5, 59/5 and 74/5 ahead/behind at audit time). Do not merge these branch tips wholesale.

The corresponding `integration/rq1-mainline-reconstruction-20261226`, `integration/rq2-mainline-reconstruction-20261226` and `integration/rq3-mainline-reconstruction-20261226` branches are also divergent from `main`. Treat them as reconstruction evidence and cherry-pick/port only after file-level ownership, ancestry and duplicate-code reconciliation. Do not use them as direct merge candidates.

## 6. CI evidence snapshot

Exact PR-head workflow runs observed successful during this audit:

| PR | Workflow run | Head SHA |
|---|---:|---|
| #11 | #837 | `a3a991b66152f70a1f6e66ed7aded941aaa18daf` |
| #12 | #485 | `f85dab76d09df615be6410eb2207808ea1b1a521` |
| #15 | #506 | `2b05a1c0866fe3d8a61918b8dc9d962425c403ac` |
| #18 | #637 | `2a18db0759e50f5ca2a992ab5249473409f87697` |
| #36 | #831 | `32a8999e3eb137cb809d9f821cc32b6ae1e1e946` |
| #37 | #845 | `109521571219afadb385c70be879c78e791daf40` |
| #38 | #849 | `b0f93f58e276f93380f070a7b8f0911eb5a7af3a` |
| #39 | #850 | `d45ce05f0355d32d2b3a2b6a059a1e82aed3adbe` |
| #40 | #857 | `23997e8f573d59680da913750c539aa51a798bb7` |

PR #30's description records successful exact-head push and pull-request workflows on `3d325d8ea92aa8d338830bd5b6c7a4153dacf7dc`. Re-check the actual workflow status when preparing its post-rebase integration.

## 7. Mainline integration gates

A PR is eligible for mainline integration only after:
- its dependency/base chain is integrated or explicitly reconciled;
- its changed files have been reviewed against the current mainline;
- duplicate modules, schema changes and packaging metadata are resolved;
- independent technical review is recorded;
- CI passes on the exact proposed integration head;
- DSRM/research traceability and evidence classification are preserved;
- no SAP, RQ, hypothesis, endpoint, condition, ground-truth or authorization change is introduced without its own approval process.

## 8. Immediate execution order

1. Complete independent review of PR #11 as the foundational correctness/readiness candidate.
2. Prepare an RQ1 reconciliation patch: use #11's `semantic_paths.py` and `semantic_validation.py` as canonical; port only the missing #36 cases; integrate #40's distinct applicability/finding contracts without breaking the registry contract.
3. Port PR #38's manifest schema-version check and regression test into the #11 benchmark implementation.
4. Reconcile #30 and #39 on top of the accepted #11 base.
5. Integrate #37 as an isolated RQ2 test increment after reviewing its test assumptions against the final crypto implementation.
6. Only then begin sequential KGE and Chapter 4 documentation-chain integration.

**No merge is authorized by this register.** The next implementation PR should contain only the reconciled RQ1/RQ3 deltas with explicit source-PR provenance and exact-head CI evidence.

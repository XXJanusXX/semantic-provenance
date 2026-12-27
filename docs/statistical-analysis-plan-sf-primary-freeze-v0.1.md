# Statistical Analysis Plan — SF Primary Endpoint Freeze Record v0.1

**Decision status:** User-approved freeze direction recorded 2026-12-27.  
**Controlling source:** Approved LENS DBA research proposal.  
**Primary endpoint:** Semantic Fidelity (SF).  
**Primary hypothesis:** H1.  
**Primary comparison:** B3 versus B1.  
**Methodology:** Design Science Research Methodology (DSRM).

## 1. Controlling decision

The approved proposal identifies **Semantic Fidelity (SF)** as the primary endpoint for H1. This record resolves the prior documentation conflict in which historical SAP material treated Semantic Loss (SL) as the primary outcome.

From this freeze record forward:

- SF is the sole primary endpoint for H1.
- SL is the complementary/derived measurement and may be reported descriptively or as a secondary supporting quantity.
- No document, analysis script, table or dissertation section may describe SL as the primary endpoint.
- The primary H1 comparison is B3 (LENS-governed transformation) versus B1 (direct Ollama-mediated baseline).
- H2, H3 and H4 remain secondary hypotheses.
- RQ3 remains methodological and has no additional confirmatory hypothesis.
- B0 and B2 remain diagnostic/supporting conditions; B5 remains deferred/exploratory.

This is an endpoint-alignment decision, not a claim that H1 has been tested or supported.

## 2. Primary estimand and metric orientation

The primary estimand is the paired difference in case-level semantic fidelity:

`Delta_SF_i = SF_B3,i - SF_B1,i`

The primary summary is the mean paired case-level difference over the SAP-eligible, matched benchmark cases. Positive values favour B3. The benchmark case, not the individual invariant, is the resampling and inferential unit unless a separately approved hierarchical method is frozen before execution.

The metric specification v0.2 defines:

- `SF = 1 - SL`;
- `SL` as mean normalized loss across applicable invariants;
- SF and SL on the bounded interval [0, 1], with higher SF and lower SL representing better preservation;
- equal weighting across applicable, determinately evaluated invariants for the primary SF/SL calculation;
- invariant criticality as a governance/triage attribute, not a primary statistical weight;
- criticality-weighted and alternative aggregation/missingness treatments as sensitivity analyses only.

The exact executable implementation must be tested against the approved metric specification and frozen before confirmatory execution. UNKNOWN and NOT_APPLICABLE handling, introduced information, case-level aggregation, missingness and denominator rules must follow the frozen metric specification and be represented in tests. Do not infer or invent a denominator from this summary if the controlling metric specification is more specific.

## 3. Primary comparison and paired structure

B1 and B3 must operate on the same frozen source-case inventory. Preserve case-level pairing by stable case ID. Keep model version, task, input, schema, runtime environment, permitted resources and other controls constant where the design allows; record unavoidable differences, retries, tokens, latency, manual repair and failures.

For each eligible case, retain:

- source case ID and source-group ID;
- B1 and B3 condition manifest identifiers;
- raw and normalized input digests;
- output digests;
- invariant-registry and metric-specification versions;
- case-level SF and SL;
- applicable/determinate invariant counts;
- UNKNOWN, NOT_APPLICABLE, missing and invalid outcome counts;
- exclusions with predeclared reason;
- execution and analysis provenance.

Do not pool historical SCI-10, SCI-11 or SCI-13 cases as though they were one prospectively sampled, independent H1 dataset.

## 4. Inferential procedure and uncertainty

The historical SCI-12 statistical implementation notes specify a paired sign-flip randomization procedure and case-level bootstrap for a bounded fixture. Those historical settings are not automatically a frozen confirmatory SAP for the new admitted dataset.

Before confirmatory execution, the final SAP implementation must explicitly freeze and test:

1. the two-sided paired sign-flip/randomization test for the mean paired SF difference, if retained;
2. alpha level and any multiplicity treatment;
3. Monte Carlo assignment count and seed, or complete enumeration rule;
4. bootstrap resample count, seed, case-level resampling unit and interval construction;
5. sample-size/precision rationale and treatment of small sample sizes;
6. assumptions, ties, missing pairs and non-evaluable cases;
7. sensitivity analyses and reporting format.

Do not carry forward an SL-oriented test expression without transforming its sign and interpretation consistently. Since SF = 1 - SL under the approved metric relationship, `Delta_SF = -Delta_SL` for matched case-level values where that relationship holds. The primary interpretation must remain in SF units and positive values must consistently favour B3.

The current approval authorizes freezing the SAP around SF. The executable freeze is complete only when the exact test settings, seeds, uncertainty procedure, missingness/exclusion rules and multiplicity policy are captured in the versioned SAP and validated against the analysis code. No missing parameter is to be silently guessed.

## 5. Secondary hypotheses

| Hypothesis | Comparison / reference | Endpoint | Status in inferential hierarchy |
|---|---|---|---|
| H2 | B3 versus B1 | Reconciliation Failure Rate (RFR) | Secondary |
| H3 | Detector versus eligible independent reference on prespecified positive semantic-loss boundary cases | Detection performance | Secondary; independent-reference eligibility must be explicitly specified |
| H4 | B4 versus B3 | Provenance Continuity (PC) | Secondary |

Secondary outcomes must not displace H1 or be presented as co-primary. Their tests, uncertainty estimates, multiplicity handling and eligible populations must be specified before confirmatory execution. If the approved proposal/SAP does not support confirmatory testing of a secondary outcome, report it as descriptive or exploratory.

## 6. Researcher and supervisory review sequence

### Stage A — sole-researcher execution and initial analysis

The principal researcher conducts dataset acquisition, admission, case construction, sole-researcher reference assessment, controlled execution, data cleaning under frozen rules, primary analysis and Chapter 4 analysis/discussion. Reference assessments are blinded to detector predictions and condition outcomes and are frozen before unblinding.

### Stage B — supervisor-led post-analysis review

After the initial analysis and discussion are complete, and before the dissertation conclusion is finalized, the supervisor reviews the validation material involving two independent annotators and third-person adjudication. This review is recorded as a separate post-analysis supervisory validation stage.

The post-analysis review does not retroactively make the initial sole-researcher labels independently adjudicated, and it must not overwrite the frozen analysis ledger. Any changed labels, revised interpretations or requested reruns are documented as versioned amendments and reported transparently. If the review results are to be used for confirmatory H3 or to alter the primary H1 analysis, the supervisor must approve a prospective protocol/SAP amendment and the affected analysis must be rerun with clear separation from the original results.

## 7. Freeze checklist

- [x] Proposal-level primary endpoint confirmed as SF.
- [x] H1 identified as the sole primary hypothesis.
- [x] Primary contrast identified as B3 versus B1.
- [x] SL demoted to complementary/derived supporting measure, not primary.
- [x] User approval to freeze the SAP with SF recorded.
- [ ] Exact approved proposal and metric specification versions/hash attached to the freeze record.
- [ ] Executable SF implementation verified against metric specification and unit tests.
- [ ] Exact test family, alpha, seeds, resampling count and interval construction frozen.
- [ ] Sample-size/precision rationale frozen.
- [ ] Missingness, exclusions, UNKNOWN and NOT_APPLICABLE rules frozen.
- [ ] Secondary-outcome multiplicity/reporting policy frozen.
- [ ] SAP version, approval date, approver and SHA-256 recorded.
- [x] Principal-researcher confirmatory execution authorization recorded separately (2026-12-28); execution remains blocked pending completion of all executable SAP and pre-execution gates.

## 8. Freeze boundary

This record resolves endpoint priority and records the user's approval direction. It does not certify that every technical SAP parameter, dataset, metric implementation, benchmark, sample size or execution authorization is already frozen. The final SAP must be internally consistent with the approved proposal, metric specification, benchmark manifest and analysis code before confirmatory execution.

No confirmatory results are claimed by this record.


## 9. Confirmatory execution authorization — 2026-12-28

The principal researcher explicitly granted confirmatory execution authorization on 2026-12-28. The authorization is recorded as `confirmatory_execution_authorized: true` in the IN22-Gen admission record.

This approval does not certify completion of the executable SAP. The freeze checklist above remains authoritative: exact test family, alpha, randomization/bootstrap settings and seeds, sample-size/precision rationale, missingness/exclusion/UNKNOWN/NOT_APPLICABLE rules, multiplicity, metric implementation verification, proposal/metric version hashes and SAP hash must be completed and validated before any confirmatory execution. The matched B1/B3 case inventory, condition manifests, source-group/partition policy and applicable governance controls must also be frozen.

**Authorization:** GRANTED.  
**Execution readiness:** BLOCKED_PENDING_SAP_AND_PRE-EXECUTION_GATES.  
**Approver:** Principal researcher (sole researcher).  
**Approval date:** 2026-12-28.


## 10. Executable readiness audit — 2026-12-28

The metric implementation and SAP readiness were reviewed in `docs/research/sf-sap-executable-readiness-audit-v0.1.md`. Executable conformance coverage was added in `tests/test_sf_metric_conformance.py`. The arithmetic evaluator is provisionally consistent with the Metric Specification v0.2 PASS/FAIL ratio and equal-weight policy. A status-convention conflict remains between Metric Specification v0.2 and RQ1 semantic contract v0.3 for non-applicable invariants. The exact inferential settings, multiplicity, precision rationale, language/source-group analysis structure and remaining pre-execution controls are also not frozen.

**Readiness:** `BLOCKED_PENDING_SAP_PARAMETER_FREEZE_AND_STATUS_CONVENTION`.  
**Authorization:** Granted separately; not rescinded.  
**Execution:** Not started.  


## 11. Metric status mapping clarification — 2026-12-28

The status convention is resolved by `docs/research/metric-status-mapping-decision-v0.1.md`. The semantic layer may retain `NOT_APPLICABLE` as a typed internal diagnostic state. At the metric-reporting boundary, it is included in the metric-level UNKNOWN count and separately reported as a non-applicable diagnostic subcount. The metric-level count is `unknown + not_applicable`. Neither state enters the PASS/FAIL denominator or is converted to PASS/FAIL. This is an implementation clarification of Metric Specification v0.2 and does not change the SF/SL arithmetic.

The remaining statistical and pre-execution parameters listed in the freeze checklist remain open. No confirmatory execution is yet authorized operationally until those gates are completed, notwithstanding the principal researcher's prospective authorization.

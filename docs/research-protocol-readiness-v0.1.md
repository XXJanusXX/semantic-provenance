# Research Protocol Readiness v0.1 — DRAFT

**Status:** Draft for investigator and institutional review. This document is not an approved protocol, frozen SAP, or authorization to execute human-subject, pilot, or confirmatory research.

## 1. Research questions and objectives

- **RQ1 — Semantic preservation:** To what extent can structured semantic-preservation measures detect and quantify preservation or loss of task-relevant semantic information across AI-driven transformations?
- **RQ2 — Cryptographic provenance and integrity:** To what extent can canonicalization, content addressing, digital signatures and provenance verification provide reproducible evidence of integrity and traceability across semantic transformation workflows?
- **RQ3 — Reproducible empirical evaluation:** How can reproducible datasets, benchmark protocols and experimental procedures be designed to evaluate effectiveness, reliability and limitations of semantic-preservation and provenance mechanisms?

## 2. Hypothesis-to-endpoint mapping (provisional)

| Hypothesis | Role | Proposed endpoint concept | Decisions still required |
|---|---|---|---|
| H1 — Explicit semantic governance improves semantic fidelity versus direct transformation baseline | Primary | Paired difference in semantic-fidelity outcome | Operational definition, scale, estimand, analysis population, missingness and test |
| H2 — Explicit semantic governance reduces reconciliation failure rate | Secondary | Difference in reconciliation failure rate | Failure definition, denominator, estimand and analysis method |
| H3 — Invariant detection achieves prespecified performance on positive semantic-loss boundary cases | Secondary | Detection performance on adjudicated positive cases | Metric, threshold, confidence interval and sample-size rationale |
| H4 — Cryptographic provenance improves provenance continuity versus condition without those mechanisms | Secondary | Provenance continuity / verification outcome | Operational definition, comparison, estimand and analysis method |

RQ3 is methodological and does not have a separate confirmatory hypothesis in the current research framing.

No statistical test, threshold, sample size, effect size, alpha allocation, multiplicity family, or missing-data method is selected by this draft. These must be justified and approved before freezing the SAP.

## 3. Annotation protocol (provisional)

### 3.1 Unit of annotation
The proposed annotation unit is a case-by-invariant assessment of whether a task-relevant semantic invariant is preserved in a transformed representation. The final codebook must define case boundaries, invariant applicability, evidence spans, permissible context and label definitions.

### 3.2 Independent review
- Two annotators independently assess the same predeclared item inventory.
- Annotators must not see one another's labels before submitting their own.
- Annotator identities, codebook version, case inventory digest and annotation timestamps must be recorded.
- Disagreements are retained and explicitly adjudicated by a third person who did not provide either original annotation.
- The adjudicator records the final decision and rationale; majority voting is not assumed.

### 3.3 Agreement
Cohen's kappa is available in the implementation for two annotators. The protocol must specify how missing labels, prevalence imbalance, category definitions and degenerate cases are handled. No acceptable-kappa threshold is declared here.

### 3.4 Label codebook
The existing invariant status vocabulary is reused. The codebook must define operational criteria and examples for each permitted status, including when an invariant is not applicable or cannot be determined. No annotation exercise is authorized by this draft.

## 4. Dataset eligibility and governance

A dataset may be admitted only after documenting:
- provenance and authoritative source;
- license and permitted research, modification, redistribution and publication uses;
- access conditions, attribution and citation requirements;
- privacy, consent and ethics requirements where applicable;
- representativeness, known limitations and potential leakage;
- stable versioning, case identifiers and integrity digests;
- annotation rights and reproducible access for independent reviewers.

Dataset selection and licensing evidence must be recorded in the dataset eligibility register. A public download does not itself establish permission to redistribute or use data for every research purpose.

### Primary multilingual/Dravidian benchmark candidate — pending admission

AI4Bharat IN22-Gen and IN22-Conv are identified as the primary candidate resources for operationalising the proposal's Dravidian-language emphasis. Candidate language configurations are Kannada (`kan_Knda`), Malayalam (`mal_Mlym`), Tamil (`tam_Taml`) and Telugu (`tel_Telu`). The dataset cards report CC-BY-4.0 and require acceptance of Hugging Face access conditions and sharing account information. No data has been downloaded or admitted.

This candidate decision does not establish institutional permission. The current ethics/privacy/data-management assessment covers OpenAlex and synthetic fixtures only; obtain an updated institutional determination before accessing, downloading, processing or annotating IN22. Pin the exact dataset revision and record file digests at admission.

IN22 is a machine-translation evaluation benchmark, not independently adjudicated ground truth for LENS semantic invariants. The approved codebook, two independent annotators and third-person adjudication remain necessary. Keep aligned language variants in the same partition; for IN22-Conv, group all turns by `doc_id`. OpenAlex remains a supplementary scholarly-metadata benchmark. Enterprise-style synthetic/anonymized cases are a separate supporting layer and do not follow automatically from IN22 findings.

Sources: [IN22-Gen](https://huggingface.co/datasets/ai4bharat/IN22-Gen), [IN22-Conv](https://huggingface.co/datasets/ai4bharat/IN22-Conv), [AI4Bharat IndicTrans2](https://github.com/AI4Bharat/IndicTrans2). Accessed 2026-12-27.

## 5. Experimental design and controls

The final protocol must define the baseline and governed conditions, transformation systems and versions, input/output capture, randomization or deterministic controls, seeds, repeated-run policy, exclusions, failure accounting, blinding where feasible, and stopping rules.

The current software repository does not authorize execution of LENS/SCI-12 conditions. Any such execution remains subject to the separate governing protocol, SAP and explicit authorization process.

## 6. Statistical Analysis Plan freeze requirements

Before any confirmatory execution, the SAP must specify:
1. primary and secondary endpoints, estimands and populations;
2. comparison groups and analysis units;
3. sample-size rationale and minimum detectable effect, where applicable;
4. statistical methods, assumptions and diagnostics;
5. confidence intervals, effect sizes and alpha/multiplicity handling;
6. missing, invalid and non-evaluable outcome handling;
7. exclusions, sensitivity analyses and deviations;
8. software implementation identifiers and versioned method registrations;
9. independent approval reference and freeze timestamp;
10. cryptographic digest of the final SAP.

The repository's SAP freeze function checks that an approval reference is supplied. It cannot authenticate the approving authority. Approval evidence must be verified and retained outside the software contract before freezing.

## 7. Release gates

| Gate | Required evidence | Current status |
|---|---|---|
| Protocol approval | Signed/recorded institutional or investigator approval, as applicable | Pending |
| Annotation readiness | Approved codebook, trained independent annotators, frozen item inventory | Pending |
| Dataset readiness | Eligibility register, license evidence, stable dataset manifest | Pending |
| SAP readiness | Complete, reviewed and approved SAP with verified digest | Pending |
| Pilot/confirmatory authorization | Explicit authorization under governing research process | Pending |
| Replication readiness | Lockfile, immutable image, manifests and independent rerun | Pending |

**Freeze rule:** This draft must not be represented as a finalized or approved protocol. Replace provisional entries only after the relevant research decisions and approvals are documented.

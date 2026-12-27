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
| H3 — Invariant detection achieves prespecified performance on positive semantic-loss boundary cases | Secondary | Detection performance against prespecified reference labels on positive cases | Reference-label source (synthetic oracle and/or researcher-assigned), metric, threshold, confidence interval and sample-size rationale |
| H4 — Cryptographic provenance improves provenance continuity versus condition without those mechanisms | Secondary | Provenance continuity / verification outcome | Operational definition, comparison, estimand and analysis method |

RQ3 is methodological and does not have a separate confirmatory hypothesis in the current research framing.

No statistical test, threshold, sample size, effect size, alpha allocation, multiplicity family, or missing-data method is selected by this draft. These must be justified and approved before freezing the SAP.

## 3. Approved experimental conditions and comparison mapping

The approved proposal defines six conditions:

| Condition | Definition | Role |
|---|---|---|
| B0 | Direct transformation | Reference/diagnostic |
| B1 | Ollama-mediated direct transformation | Baseline for H1/H2; `ollama_adapter.py` implemented, local runtime and model digest verification pending |
| B2 | Semantic/ontological mediation | Diagnostic/supporting comparator |
| B3 | Ollama with LENS contract and semantic validation | Governed condition for H1/H2; end-to-end orchestration and matched-run validation pending |
| B4 | B3 plus conventional integrity and provenance | Comparison for H4 |
| B5 | B4 plus DLT | Optional/deferred; outside core confirmatory design |

Confirmatory mappings: H1 (primary), B3 versus B1 on SF; H2 (secondary), B3 versus B1 on RFR; H3 (secondary), detector versus prespecified reference labels on positive semantic-loss boundary cases (synthetic oracle labels and/or researcher-assigned, source-supported labels, with the analysis population fixed in the SAP); H4 (secondary), B4 versus B3 on PC. B0 and B2 are diagnostic/supporting. B5 is exploratory/deferred and does not create an H5. RQ3 is assessed through reproducibility criteria, not a separate hypothesis.

For B1/B3, hold model version, task, input, schema, environment and permitted resources constant where possible. Record any extra calls, retries, tokens, latency and human repair in B3. B0 is the direct condition as named in the proposal; do not assume deterministic behavior without evidence.

## 4. Annotation protocol (provisional)

### 4.1 Unit of annotation
The annotation unit is one case-by-invariant assessment of whether a task-relevant invariant is preserved in a transformed representation. The codebook defines case boundaries, applicability, evidence spans, permitted context and labels.

### 4.2 Researcher-led annotation
The principal researcher is the designated annotator and may complete the annotation exercise as a sole researcher. A second annotator, third-party adjudicator or external expert is not a mandatory design requirement unless the approved proposal, institutional determination or a later approved protocol expressly requires one.

- Freeze the codebook, invariant registry, decision rules and case inventory before annotation.
- Keep detector outputs, automated predictions and condition-level results concealed while assigning reference labels. Reveal them only after the labels and annotation record have been frozen.
- Record case ID, invariant ID, label, evidence references/spans, rationale, applicability decision, uncertainty, codebook version, inventory digest and annotation timestamp.
- Mark unresolved or insufficiently evidenced cases `UNKNOWN`; do not force a decision or invent an adjudicator.
- Preserve an append-only history of corrections, including the original label, revised label, reason and timestamp.

### 4.3 Reference-label authority and safeguards
- **Controlled synthetic cases:** where the transformation operator, source record and expected semantic effect are specified by construction, derive an oracle label deterministically from the generator/operator specification. Record generator version, seed, operator, source and target digests, and expected invariant outcome. Keep the oracle manifest inaccessible to the detector/evaluator until prediction outputs are committed.
- **Source-derived or real-world cases:** the researcher assigns reference labels by applying the frozen codebook to the source and transformed evidence. These are researcher-assigned, source-supported reference labels; do not describe them as independently adjudicated or independent ground truth.
- **External review:** an independent expert review may be added as an optional robustness check if feasible and justified. It is not a prerequisite for the researcher's annotation or for execution by default.

### 4.4 Intra-rater consistency
Predefine a subset for repeat assessment after a documented washout interval, without access to the original labels or detector outputs. Report exact agreement and a label-transition table, together with the subset selection and interval. Do not require Cohen's kappa; use it only if a suitable design and statistical justification are approved in the SAP. A consistency check measures repeatability, not independent validity.

### 4.5 Label codebook
The codebook must define operational criteria and examples for every permitted label, including applicability and uncertainty. This draft does not authorize annotation or experimentation.

## 5. Dataset eligibility and governance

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

IN22 is a machine-translation evaluation benchmark, not reference labels for LENS semantic invariants. The researcher must apply the frozen codebook to selected source/transformed cases and retain evidence and rationale. Such labels are researcher-assigned, source-supported reference labels, not independently adjudicated ground truth. A second annotator or third-person adjudicator is optional, not mandatory. Keep aligned language variants in the same partition; for IN22-Conv, group all turns by `doc_id`. OpenAlex remains a supplementary scholarly-metadata benchmark. Enterprise-style synthetic/anonymized cases are a separate supporting layer and do not follow automatically from IN22 findings.

Sources: [IN22-Gen](https://huggingface.co/datasets/ai4bharat/IN22-Gen), [IN22-Conv](https://huggingface.co/datasets/ai4bharat/IN22-Conv), [AI4Bharat IndicTrans2](https://github.com/AI4Bharat/IndicTrans2). Accessed 2026-12-27.

## 6. Experimental design and controls

The final protocol must define the baseline and governed conditions, transformation systems and versions, input/output capture, randomization or deterministic controls, seeds, repeated-run policy, exclusions, failure accounting, blinding where feasible, and stopping rules.

The current software repository does not authorize execution of LENS/SCI-12 conditions. Any such execution remains subject to the separate governing protocol, SAP and explicit authorization process.

## 7. Statistical Analysis Plan freeze requirements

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

## 8. Release gates

| Gate | Required evidence | Current status |
|---|---|---|
| Protocol approval | Signed/recorded institutional or investigator approval, as applicable | Pending |
| Annotation readiness | Approved/frozen codebook, researcher-led annotation record, frozen item inventory, detector-output blinding and predeclared repeat-assessment subset | Pending |
| Dataset readiness | Eligibility register, license evidence, stable dataset manifest | Pending |
| SAP readiness | Complete, reviewed and approved SAP with verified digest | Pending |
| Pilot/confirmatory authorization | Explicit authorization under governing research process | Pending |
| Replication readiness | Lockfile, immutable image, manifests and independent rerun | Pending |

**Freeze rule:** This draft must not be represented as a finalized or approved protocol. Replace provisional entries only after the relevant research decisions and approvals are documented.

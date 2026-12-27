# Chapter 4 Dataset Admission Record — IN22-Gen v0.1

**Status:** ADMITTED FOR LIMITED RQ1 DIAGNOSTIC SOURCE-EVIDENCE WORK — not admitted as a confirmatory benchmark.  
**Research owner:** Principal researcher (sole researcher).  
**Purpose:** Chapter 4 empirical dataset admission for the LENS dissertation.  
**Controlling research design:** Approved LENS DBA proposal; DSRM; three RQs and four hypotheses.  
**Primary endpoint:** Semantic Fidelity (SF), H1, B3 versus B1.

## 1. Candidate identity

| Field | Current record |
|---|---|
| Dataset | AI4Bharat IN22-Gen |
| Provider | AI4Bharat / Hugging Face |
| Official dataset page | https://huggingface.co/datasets/ai4bharat/IN22-Gen |
| Task | Multilingual, multi-domain machine-translation evaluation |
| Published size | 1,024 aligned sentences across 22 Indic languages |
| Languages relevant to initial Dravidian subset | Tamil (tam_Taml), Telugu (tel_Telu), Kannada (kan_Knda), Malayalam (mal_Mlym) |
| Published licence identifier | CC-BY-4.0 |
| Access | Gated; account holder must review and accept provider conditions, including sharing contact information |
| Candidate revision observed during desk review | f2d0950d1deef76be51566f37346db7fff8e0ba0 |
| Actual acquired revision | NOT YET VERIFIED |
| Acquisition timestamp (UTC) | NOT YET RECORDED |
| Raw file inventory and SHA-256 | NOT YET RECORDED |
| Admission decision | PENDING |

The candidate revision above is a publicly visible repository revision used to identify the reviewed dataset card. It is not asserted to be the latest revision or the acquired revision. Once access is granted, resolve and record the exact commit actually downloaded. Do not silently substitute a moving `main` reference.

## 2. Admission rationale and scope

IN22-Gen is selected as a candidate because it provides aligned multilingual sentence material and includes the four listed Dravidian-language configurations. Its published design spans multiple domains and provides stable sentence identifiers and contextual fields.

The dataset is a translation evaluation resource. It is **not** a ready-made LENS semantic-invariant ground-truth dataset, and its translations must not automatically be treated as gold labels for semantic fidelity. The researcher's case-by-invariant reference assessments will be made under the frozen codebook using the permitted source, target and context evidence. These source-derived labels are identified as sole-researcher source-assessed labels and are not independent ground truth for H3.

Initial admission scope is limited to IN22-Gen. IN22-Conv is not automatically included. It requires a separate admission record and justification.

## 3. Mandatory admission evidence

The dataset remains inadmissible for empirical analysis until all applicable items below are complete.

| Gate | Required evidence | Status |
|---|---|---|
| A1 — Provider access | Account holder acceptance of current gated access conditions | BLOCKED — user action |
| A2 — Rights | Saved copy or immutable record of licence and access terms; attribution obligations | PENDING |
| A3 — Revision | Exact resolved dataset commit SHA and retrieval timestamp | PENDING |
| A4 — Files | Complete list of acquired files, sizes and formats | PENDING |
| A5 — Integrity | SHA-256 for each raw file; acquisition manifest | PENDING |
| A6 — Scope | Frozen language configurations, domains, fields and unit of analysis | PENDING |
| A7 — Data quality | Schema validation, encoding, missingness, duplicate and alignment checks | PENDING |
| A8 — Leakage | Grouping rule keeping all aligned variants of a source sentence in one partition | PENDING |
| A9 — Research governance | Documented applicability of institutional privacy/ethics/data-management requirements | PENDING |
| A10 — Reproducibility | Acquisition script/commands, environment, manifest and reconstruction instructions | PENDING |
| A11 — Research approval | Codebook, invariant registry, case inventory and analysis protocol frozen before outcome inspection | PENDING |
| A12 — Admission decision | Signed/dated sole-researcher admission decision and supervisor review status | PENDING |

A1 is a human-controlled provider action. The researcher must personally review the terms and decide whether to accept them. Do not infer consent or acceptance from public visibility of the dataset page.

## 4. Data minimisation and Chapter 4 use

- Begin with the four Dravidian configurations listed above, subject to actual provider availability and the approved research scope.
- Retain the English source and only the selected target-language fields needed for the defined comparison.
- Retain stable dataset sentence ID, context, source, domain, bucket, and relevant language-specific sentence fields where permitted and necessary.
- Do not acquire or publish unnecessary fields.
- Preserve the original provider files separately from normalized research copies.
- Do not commit gated or licensed dataset payloads to the public repository unless the licence and provider terms expressly permit redistribution. Prefer scripts, manifests, hashes, schemas and reproducible acquisition instructions.
- Attribute AI4Bharat and cite the dataset's associated research publication in the dissertation and any released documentation.

## 5. Unit of analysis and partitioning

The source unit is one IN22-Gen aligned sentence ID. A derived benchmark case is one source unit × one declared transformation × one invariant assessment. Multiple invariant assessments derived from one sentence are not automatically independent statistical observations.

All aligned language variants and all transformed variants of the same source sentence must remain in one partition. Partitioning occurs at the source-sentence group level, never by individual language row or transformed case. Partition names, ratios and counts must be frozen before confirmatory analysis; do not choose them after observing results.

## 6. Sole-researcher assessment and later supervisory review

### Stage A — initial research execution

The principal researcher is the sole initial assessor and conducts the initial reference assessment. Assessment is blinded, as far as practicable, to detector predictions, condition identity, model identifiers, outcome metrics and hypothesis results. The researcher records evidence paths, rationale, uncertainty and codebook/registry versions in a separate append-only ledger, then freezes and hashes that ledger before unblinding.

### Stage B — post-analysis supervisory review

After the initial analysis and discussion are complete, and before the dissertation conclusion is finalized, the supervisor will review the validation material involving two independent annotators and third-person adjudication. This is a later supervisory review stage; it does not change the fact that the principal researcher conducts the research and initial analysis as the sole researcher.

The later review must be recorded separately, including reviewer identities/roles, instructions, materials supplied, blinding status, review date, disagreements, adjudication rationale, supervisor comments and any resulting amendments. It must not overwrite the initial frozen ledger or silently alter already reported results.

Because this review occurs after the initial analysis, it is a post-analysis robustness/supervisory review unless the protocol and SAP explicitly establish an appropriate pre-analysis role for its outputs. It cannot be retrospectively represented as the pre-unblinding independent ground-truth basis for confirmatory H3. Any substantive label changes require a versioned amendment, a documented deviation, and a clearly identified rerun or sensitivity analysis. The original analysis remains preserved.

## 7. Data protection and institutional applicability

The public dataset's published licence does not remove the need to comply with gated access conditions, attribution and applicable institutional data-management rules. Do not assume institutional ethics review is automatically required solely because the dataset is multilingual or publicly licensed. Record a reasoned applicability decision based on the actual data, access conditions, intended use and Rushford requirements. If institutional rules require a determination, obtain it before the affected activity.

## 8. Initial desk-review decision (historical)

**Decision as at 2026-12-27: NOT ADMITTED.** This was the correct status at the time of the initial desk review, before gated acquisition and local selection-inventory generation. It is superseded for the limited diagnostic scope by the dated admission amendment in §10. The historical decision is retained for audit traceability.

## 9. Source records

- Dataset card: https://huggingface.co/datasets/ai4bharat/IN22-Gen
- Candidate revision card: https://huggingface.co/datasets/ai4bharat/IN22-Gen/blob/f2d0950d1deef76be51566f37346db7fff8e0ba0/README.md
- Associated publication: Gala et al. (2023), *IndicTrans2: Towards High-Quality and Accessible Machine Translation Models for all 22 Scheduled Indian Languages*, Transactions on Machine Learning Research. https://openreview.net/forum?id=vfT4YuzAYA

**Desk-review date:** 2026-12-27.  
**Acquisition status:** No dataset files downloaded or admitted in this change.


## 10. Researcher admission amendment — 2026-12-28

**Decision:** ADMITTED for the bounded RQ1 diagnostic source-evidence work described below.

**Approving authority:** Principal researcher (sole researcher).  
**Decision date:** 2026-12-28.  
**Dataset:** `ai4bharat/IN22-Gen`.  
**Pinned provider revision:** `e042ab3d3063110b1a85efa0a59bdbf8553bb928`.  
**Provider split:** `test`.  
**Admitted selection:** census of 512 eligible `wiki` source rows, grouped into 410 exact-raw-URL groups, with English–Tamil, English–Malayalam, English–Telugu and English–Kannada pair views (2,048 pair observations).  
**Selection inventory SHA-256:** `18c8cea7ad53a0fe8db25542c718403da5399c7a51490edbada3b6b4b9c992e5`.  
**Referenced acquisition-manifest SHA-256:** `9f530eb757509fa849a527acc1ab8c0f69d388160d0199da9e2871ebbc9de334`.

### Admission basis

The principal researcher reviewed and approved the selection inventory following structural and provenance checks. The inventory checksum was independently recomputed from the submitted file and matched the checksum reported by the local execution. The JSON structure was valid. The selected rows had unique provider row indices, non-empty raw URLs, all four selected target-language fields, no exclusions, and internally consistent group and language-pair counts. The 410 source groups comprise 337 singleton groups and 73 repeated groups. Exact raw URLs are retained as grouping keys; no alias resolution or canonical-document identity is claimed.

### Scope and limitations of this admission

This admission authorizes use of the selected corpus for **RQ1 diagnostic source-evidence assessment and, subject to the pre-execution controls below, the planned confirmatory research workflow**. It does not:

- admit the dataset as independent semantic ground truth or as a ready-made invariant-labelled benchmark;
- permit confirmatory execution before the executable SAP, metric verification, matched case inventory, condition manifests and other pre-execution controls are complete;
- waive the requirement to freeze confirmatory partitions, case/group eligibility and condition controls before execution;
- establish that raw URL groups are canonical document identities or that distinct groups are statistically independent;
- convert the 2,048 language-pair observations into 2,048 independent source cases;
- authorize redistribution of the provider dataset payload.

The inferential/source unit remains the source row/source group as appropriate to the frozen research protocol. The four language-pair views share source-row and group identities and must not be treated as independent replications. The provider's `test` split is not, by itself, evidence of independence or a dissertation test partition.

The 512 `web` rows remain outside this source-group-aware selection because the acquired fields lack a usable URL or source-document identifier. They are excluded from this admitted selection, not declared malformed. The 17 Wikivoyage rows remain identified as outside the exact Wikipedia URL-normalizer scope where applicable; they are not silently removed or merged. Raw URL grouping is a leakage-control proxy, not verified canonical identity.

### Controls that remain open

The following remain prerequisites for later activities, not reasons to reverse this limited diagnostic admission:

1. Freeze the diagnostic codebook, invariant registry, case-level assessment rules and source-evidence recording procedure before assessment outcomes are inspected.
2. Preserve an append-only sole-researcher assessment ledger with evidence paths, rationale, uncertainty and version identifiers; freeze and hash it before any unblinding.
3. Complete and document the applicability assessment for institutional data-management/privacy/ethics requirements before any activity for which those requirements apply.
4. Complete the executable SAP, including test family, alpha, randomization/bootstrap settings and seeds, missingness/exclusion rules, multiplicity, sample-size/precision rationale and metric verification, before confirmatory execution.
5. Explicit confirmatory execution authorization was granted by the principal researcher on 2026-12-28. This authorization is prospective and conditional: no confirmatory run may begin until the executable SAP, metric verification, matched B1/B3 case inventory, condition manifests, eligibility/partition rules and all applicable governance controls are complete and frozen.
6. Retain provider attribution and licence/access-term compliance; do not publish the gated/licensed payload unless redistribution is expressly permitted.

**Admission status:** `ADMITTED_FOR_RQ1_DIAGNOSTIC_SOURCE_EVIDENCE_ONLY`.  
**Confirmatory execution authorization:** `true` (principal researcher approval recorded 2026-12-28; execution remains gated by the prerequisites above).  
**Supersession:** This amendment supersedes the initial pending/not-admitted decision in §8 only for the limited scope stated here. It does not waive the remaining research-protocol, SAP, governance or execution controls.


## 11. Confirmatory execution authorization amendment — 2026-12-28

The principal researcher explicitly approved confirmatory execution authorization on 2026-12-28 and directed that `confirmatory_execution_authorized` be recorded as `true`.

This is an authorization decision, not a declaration that the experiment is currently execution-ready. It does not waive the remaining pre-execution requirements. Confirmatory execution must remain blocked until the executable SAP is fully frozen and validated, the metric implementation is verified against the controlling metric specification, the eligible/matched case inventory and source-group/partition policy are frozen, B1 and B3 condition manifests are complete, applicable governance requirements are documented, and the execution environment/provenance controls are verified. No unresolved parameter may be guessed or silently defaulted.

The authorization covers the planned confirmatory workflow within the approved dissertation design; H1 remains the sole primary hypothesis (B3 versus B1, Semantic Fidelity), while H2–H4 retain their approved secondary status. It does not authorize changing the approved hypotheses, endpoint hierarchy, dataset revision, selection inventory, or inferential unit. H3 remains subject to its separate independent-reference eligibility requirement; this approval does not convert sole-researcher labels or provider translations into independent ground truth.

**Decision field:** `confirmatory_execution_authorized: true`.  
**Execution readiness:** `BLOCKED_PENDING_SAP_AND_PRE-EXECUTION_GATES`.  
**Approver:** Principal researcher (sole researcher).  
**Approval date:** 2026-12-28.

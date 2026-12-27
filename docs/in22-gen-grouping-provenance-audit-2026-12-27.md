# IN22-Gen Grouping and Provenance Audit — 2026-12-27

## Status

**Diagnostic audit completed; dataset admission remains pending.** This report records the output of the read-only grouping audit against the locally acquired IN22-Gen revision:

- Dataset: `ai4bharat/IN22-Gen`
- Resolved revision: `e042ab3d3063110b1a85efa0a59bdbf8553bb928`
- Rows: 1,024
- Split observed: `test` only
- Audit: `scripts/audit_in22_gen_groups.py`
- Execution: successful; no partitions, labels, exclusions, or admission decision were created.

## 1. URL provenance

| Source | Rows | URL missing | URL present |
|---|---:|---:|---:|
| web | 512 | 512 | 0 |
| wiki | 512 | 0 | 512 |

Every domain has the same source-proportional URL pattern: for each domain with 80 rows, 40 URLs are missing and 40 are present; `news` has 64 rows, split 32/32.

**Interpretation:** URL missingness is perfectly associated with the `web` source label in this acquired snapshot. URL absence must not be used as an automatic exclusion rule. The source field and URL field must be interpreted together, and the meaning of the `web` source label and its missing URL values must be documented from authoritative dataset/provider metadata before admission.

## 2. Context grouping

- Unique non-empty context groups: 885
- Group-size distribution: 757 singleton groups, 117 groups of size 2, and 11 groups of size 3
- Multi-row groups: 128
- Multi-row groups crossing source: 0
- Multi-row groups crossing domain: 22
- Multi-row groups with multiple non-empty URLs: 2
- Multi-row groups with partial URL missingness: 0

**Interpretation:** context is a useful related-record diagnostic, but it is not a safe standalone partition key: 22 multi-row groups cross domain labels, and two groups contain multiple non-empty URLs. The examples also show multiple distinct English sentence segments sharing one context value. The available output does not establish that context is a verified source-document identifier.

**Decision:** do not partition on context alone. Do not create train/validation/test partitions or declare independent sampling units from these results. First inspect the 22 cross-domain groups and two multiple-URL groups against the dataset card and source metadata. Determine whether a stable source-document or source-passage identifier exists. If no authoritative identifier exists, define and justify a conservative grouping rule in the frozen protocol before partitioning.

## 3. Segment and language duplicates

All 23 text columns (English plus 22 Indic language columns) have 1,024 unique non-empty values except `tam_Taml`, which has 1,023 unique values, one repeated value, and duplicate excess of one.

**Action:** locate and inspect the repeated Tamil value and its row indices, associated English segment, context, source, domain, and URL metadata. Do not remove or merge it automatically. Record the disposition in a versioned data-quality log.

## 4. Word-count diagnostic

- `num_words`: 1,024 populated values; minimum 4, maximum 79, median 22
- Exact matches against English whitespace-token counts: 1,023/1,024
- Median absolute difference: 0
- Maximum absolute difference: 1

This is a consistency diagnostic only. It does not establish the provider's formal definition of `num_words` and is not an eligibility or exclusion rule.

## 5. Research and admission implications

1. IN22-Gen remains **NOT ADMITTED** for confirmatory RQ1 evaluation.
2. URL absence is not, by itself, a basis for excluding the 512 `web` rows.
3. Context alone must not be used as a partition key or asserted to be a document identifier.
4. The 22 cross-domain groups, two multiple-URL groups, and repeated Tamil value require targeted inspection and documented disposition.
5. The single observed `test` split must not be described as a full train/validation/test corpus. Do not randomly split rows before group identity and leakage controls are approved.
6. Translation alignment and uniqueness do not establish independent human semantic ground truth for Semantic Fidelity.
7. No confirmatory hypothesis test, RQ1 performance estimate, ground-truth label, or dataset admission decision follows from this diagnostic audit.

## 6. Next controlled steps

- Inspect the 22 cross-domain context groups and two multiple-URL groups.
- Locate the repeated Tamil value and inspect the corresponding records.
- Consult the authoritative dataset card/provider metadata for source, context, URL, and document/passage identity semantics.
- Update the dataset eligibility and grouping protocol with explicit decisions, exclusions (if any), and rationale.
- Freeze the grouping/partition procedure before generating partitions or examining evaluation outcomes.
- Keep the raw gated dataset local; commit only permitted documentation, scripts, and non-sensitive integrity metadata.

## Reproducibility

The audit is read-only and was run locally against the revision stated above. The console output reported:

`AUDIT COMPLETE — read-only; no partitions or admission decision created.`


## 7. Targeted inspection results (local execution)

The expanded read-only audit inspected all 22 cross-domain context groups, both multiple-URL groups, and the repeated Tamil value.

### 7.1 Cross-domain context groups

All 22 groups are included in the captured console output. The examples demonstrate that a shared context hash can occur across different domain labels and candidate English sentences. Examples include Mangal Pandey records across culture/education, Bagh Caves across culture/tourism, and multiple government/news records.

This is not evidence that the rows share a source document. The provider's dataset card defines `context` as a **three-sentence context window**, typically including one sentence before and one after the candidate sentence. Therefore, context is a contextual text field, not a documented document identifier. It must not be used as the source-document key. The observed cross-domain collisions further reinforce that decision.

### 7.2 Multiple-URL groups

Two groups were reported:

- Rows 562 and 803 share `https://en.wikipedia.org/wiki/Banking_in_India` but have different context windows and domains. This is consistent with multiple candidate sentences being extracted from one article.
- Rows 607 and 841 use two spellings of the Wikipedia maintenance-template page URL (`Maintainance` versus `Maintenance`). These may be aliases or distinct page paths; canonical equivalence has not been established. Preserve both raw URLs and verify redirects/canonical page identity before grouping them together.

A second example of a shared URL across domains is rows 572 and 718 (Banking Regulation Act, 1949); other shared-URL examples are present in the targeted output. This supports URL/article identity as a useful Wikipedia grouping signal, but it does not establish a complete source-level key for web records.

### 7.3 Repeated Tamil value

Rows 302 and 325 contain exactly the same Tamil string, while their English candidate sentences differ materially:

- Row 302 English: “This has brought focused attention of all concerned towards chemical-free farming, including organic farming, and techniques that recover, revitalize, and restore the soil and the environment.”
- Row 325 English: “It is submitted that thereafter the elections to the State Assembly were held on 11.04.2019 and Shri Y. Jaganmohan Reddy became the Chief Minister and took oath on 30.05.2019.”

The Tamil value in both rows describes the latter political/election sentence, not the former agriculture sentence. This is a strong **candidate alignment anomaly** for row 302. It is not yet a formally adjudicated translation error: retain the raw record, flag it in a data-quality issue register, and seek corroboration from the provider's source/parallel data. Do not silently correct it, remove it, or use it as a reference label.

## 8. Authoritative provider metadata reconciliation

The AI4Bharat Hugging Face dataset card states:

- IN22-Gen is a 1,024-sentence evaluation subset drawn from Wikipedia and web sources, distributed across 22 Indic languages and 506 translation directions.
- The `context` field is a three-sentence context window, typically one sentence before and one after the candidate.
- The `url` field is the English article URL and is available only for Wikipedia-sourced candidates.
- The dataset card's source/domain distribution is balanced exactly as observed in this local audit (512 web, 512 Wikipedia; 40 per source/domain cell, except 32 per source in news).
- The dataset card identifies CC-BY-4.0 and requires agreement to gated access conditions to access files.

Consequently, the 512 blank URLs for `source=web` are **expected by the published schema**, not missingness defects. The prior requirement to investigate their absence as a possible provenance defect is superseded. Web-source article identity remains unexposed in the published fields, however, and is still a limitation for document-level leakage control.

The dataset card points to Appendix E of the IndicTrans2 preprint for detailed curation, annotation, and quality-control procedures. That appendix should be reviewed and cited in the dissertation before making claims about the independence or nature of translation references. Dataset card alignment and the CC-BY-4.0 label do not by themselves establish independent ground truth for LENS Semantic Fidelity.

## 9. Updated grouping assessment

- **Context:** not a document identifier; do not use alone as a partition key.
- **Wikipedia:** raw article URL is the strongest currently exposed document-level grouping signal. Preserve raw values; canonicalize only after deterministic redirect/alias verification. Rows sharing the same verified canonical article URL must remain in one partition.
- **Web:** the dataset card confirms URLs are intentionally unavailable. No provider-exposed web document identifier is present in the inspected schema. Document-level leakage cannot currently be ruled out for these rows using the available metadata.
- **Context overlap:** retain as an additional related-record diagnostic, not a substitute for source-document identity. If a validated source ID becomes available, use it; otherwise group exact/near-duplicate contexts conservatively only as an explicitly labelled proxy and disclose the limitation. Do not claim this resolves document-level leakage.
- **Tamil row 302:** flag as a suspected alignment anomaly pending corroboration; preserve original content and maintain a separate issue record.
- **Admission:** remains **NOT ADMITTED** for confirmatory RQ1. The dataset may still be useful for a constrained diagnostic or descriptive study if the approved protocol defines its role and limitations, but it cannot yet support an unqualified confirmatory RQ1 claim.

## 10. External source

AI4Bharat, *IN22-Gen dataset card*, Hugging Face. The card defines the context and URL fields, source/domain distribution, evaluation scope, access gate, and points to the paper's Appendix E:
https://huggingface.co/datasets/ai4bharat/IN22-Gen

The card cites Gala et al. (2023), *IndicTrans2: Towards High-Quality and Accessible Machine Translation Models for all 22 Scheduled Indian Languages*, Transactions on Machine Learning Research, and links the preprint (arXiv:2305.16307). Review Appendix E before finalizing claims about reference construction and quality control.


## 11. Review of the cited paper (Gala et al., 2023)

The cited paper, *IndicTrans2: Towards High-Quality and Accessible Machine Translation Models for all 22 Scheduled Indian Languages*, was reviewed, including Sections 3.2.1–3.2.3 and Appendix E.1.

The paper clarifies several points material to this audit:

- IN22-Gen comprises two 512-sentence subsets: IN22-Wiki and IN22-Web.
- The Web Sources subset was mainly sourced from PDFs and sources not accessible or crawlable on the web. This was intended to reduce the likelihood that the sentences were already present in mined data. This explains why a web article URL is not provided in the dataset schema; blank web URLs are expected.
- For Wikipedia, candidate sentences were selected from article pages and given a three-sentence context block. One sentence was translated; the other sentences provided disambiguating context. The paper explicitly notes that not all sentences in the context block were translated.
- For Web Sources, Government of India websites and digital libraries were used, with a similar candidate-selection procedure. The paper says PDFs were used to identify sentences likely absent from public crawls.
- The paper describes the IN22 benchmark as a manually created n-way parallel test set. Its translation workflow included source verification, translation, and review by experienced translators. For the test-set workflow, machine-translation outputs were disabled in Shoonya; a comparison procedure against widely available MT systems was used to detect suspicious overlap, with reassignment to a new annotator where indicated.
- The published workflow provides evidence that the language references were intentionally human-produced and quality-controlled. It does not establish that every individual row in the acquired snapshot is error-free, as demonstrated by the Tamil alignment anomaly flagged above.

**Research consequence:** the 512 missing web URLs are not a defect. The lack of an exposed document identifier for those web/PDF sources remains a genuine limitation for document-level leakage control. The three-sentence context window is not a document key and the paper explains why only one sentence from each context block is translated. Therefore, identical context windows should be treated as a candidate overlap signal requiring review, not as proof of document identity.

The paper's quality-control description strengthens the provenance of the translation references as human-produced benchmark translations. It does not convert those translations into independent ground truth for LENS Semantic Fidelity: they are references for translation quality, whereas LENS evaluates semantic preservation under its own defined transformations and invariants. Any use as an RQ1 reference standard must be justified in the frozen protocol, with the row-level anomaly retained and handled transparently.

Primary paper source: Gala et al. (2023), *Transactions on Machine Learning Research*, arXiv:2305.16307, Sections 3.2.1–3.2.3 and Appendix E.1:
https://arxiv.org/abs/2305.16307

## 12. Wikipedia article-URL grouping profile (latest local execution)

The expanded script reports the following profile for the 512 Wikipedia-sourced rows:

- Unique raw Wikipedia URLs: **410**
- URL group-size distribution: **337 singleton articles, 51 groups of 2 rows, 16 groups of 3, 5 groups of 4, and 1 group of 5**.
- Therefore, 73 raw-URL groups contain more than one row (175 rows in those repeated-URL groups).

The inspection output includes the row indices, domains, context-group counts, and English segments for each repeated raw URL. Examples include multiple candidate sentences from the same article (e.g., *Banking in India*, *Chilika Lake*, and *Bangalore*), sometimes across domain labels. This reinforces that raw article URL is a stronger currently exposed grouping signal than context or domain for the Wikipedia subset.

**Protocol implication:** before any partition is generated, preserve each raw URL and establish a deterministic canonicalization procedure (including URL decoding/normalization and redirect/alias verification) that is specified and frozen in advance. All rows sharing a verified canonical article identity must be assigned to the same partition. Do not merge the two maintenance-template URLs merely because their spellings are similar; verify their canonical identity first. Do not infer article identity for Web rows from this Wiki profile.

The profile is descriptive evidence only. It does not create partitions, prove that the 410 raw URL values are 410 distinct canonical documents, resolve the Web-source identity limitation, or change the current **NOT ADMITTED** status for confirmatory RQ1 evaluation.

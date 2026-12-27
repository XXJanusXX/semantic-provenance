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

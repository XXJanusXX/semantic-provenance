# IN22-Gen Type-Aware Profile Rerun — 2026-12-27

**Status:** Successful local execution; dataset admission remains **PENDING**.  
**Dataset revision:** `e042ab3d3063110b1a85efa0a59bdbf8553bb928`  
**Profiler commit executed:** `72013929c158a582417e6340430583b4ea5e3b52`

## Verified observations

- Split: `test` only; 1,024 rows; 29 columns.
- Language text fields: English plus 22 Indic language columns; all 23 fields are populated for all 1,024 rows.
- Type-aware missingness: `num_words` has 0 missing values; numeric summary is min 4, max 79, median 22.
- `url`: 512 missing values and 512 non-missing values.
- `source`: 512 `web`, 512 `wiki`.
- `domain`: 12 domains with 80 rows each and `news` with 64 rows.
- `context`: 885 unique non-empty values; 128 values repeat. Group sizes: 757 singleton groups, 117 two-row groups and 11 three-row groups.
- `eng_Latn`: 1,024 unique non-empty values; no repeated values in the initial exact-string profile.
- Exact duplicate rows: 0.

## Interpretation limits

1. A single `test` split is not a complete corpus partition. Do not create train/validation/test claims from this asset.
2. Repeated context strings are candidate grouping indicators, not yet validated source-document identifiers. They should not be used as definitive partition keys until consistency against source/domain/URL metadata is examined.
3. URL missingness is substantial. It must be cross-tabulated against source and domain before any eligibility rule is considered.
4. The numeric `num_words` field is complete, but its semantic definition has not yet been verified. A comparison with English whitespace token counts is diagnostic only and must not be treated as a validity criterion without provider documentation.
5. Translation columns establish aligned multilingual text in the dataset; they do not by themselves establish independent human semantic ground truth for the LENS Semantic Fidelity endpoint.

## Next audit

Run `scripts/audit_in22_gen_groups.py` to inspect source/domain URL coverage, context-group consistency, duplicate profiles across language columns, and the relationship between `num_words` and English whitespace token counts. This is a read-only diagnostic. It does not assign labels, create partitions, or admit the dataset.

**Decision:** IN22-Gen remains a candidate dataset, **NOT ADMITTED** for confirmatory RQ1 evaluation at this stage.

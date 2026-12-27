# IN22-Gen Initial Acquisition Profile — v0.1

**Status:** Preliminary researcher inspection; dataset admission remains **PENDING**.  
**Dataset:** `ai4bharat/IN22-Gen`  
**Resolved revision acquired locally:** `e042ab3d3063110b1a85efa0a59bdbf8553bb928`  
**Acquisition timestamp (manifest):** `2026-12-27T14:12:38.477539+00:00`  
**Profile source:** Researcher-executed read-only inspection on the local acquired copy.

## 1. Observed structure

- One split is present: `test`.
- The split contains 1,024 rows and 29 columns.
- The fields include `context`, `source`, `url`, `domain`, `num_words`, `bucket`, English (`eng_Latn`) and 22 Indic-language columns.
- The 22 Indic language fields include Tamil (`tam_Taml`), Telugu (`tel_Telu`), Kannada (`kan_Knda`) and Malayalam (`mal_Mlym`).
- The initial text-coverage report showed all 23 language text columns populated for all 1,024 rows.
- Metadata distribution reported 512 `web` and 512 `wiki` values in `source`; 12 domains have 80 rows each and `news` has 64; `bucket` values are also populated.

## 2. Duplication and grouping observations

- No exact duplicate rows were detected by the initial profiler.
- All 1,024 `eng_Latn` values were unique in the initial profile.
- The `context` field had 885 unique non-empty values.
- 128 distinct context values occurred more than once: 117 occurred twice and 11 occurred three times.
- The observed context group-size distribution was 757 singleton contexts, 117 two-row groups and 11 three-row groups.
- Examples show multiple distinct English segments associated with the same context value. This is a grouping signal requiring examination; `context` must not yet be treated as a validated document identifier or definitive partition key.

## 3. URL observations

- 512 rows had a non-empty URL and 512 rows had an empty/null URL in the initial output.
- The missing URL values appear to coexist with both `web` and `wiki` source records; the relationship must be profiled before deciding whether URL absence is an exclusion criterion.

## 4. Important profiler correction

The first profiler implementation treated every non-string value as empty. Consequently, its result of 1,024/1,024 empty values for `num_words` is invalid: the check classified integer-valued records as empty merely because they were not strings. No conclusion about `num_words` missingness or validity can be drawn from that output.

A corrected type-aware profiler has been committed to `scripts/profile_in22_gen.py` and must be run against the local dataset before recording numeric-field missingness or summaries. The corrected script treats nulls and blank strings as missing, while retaining non-null numeric values as populated.

## 5. Research implications and restrictions

1. The acquired copy contains only a `test` split. It must not be described as a complete train/validation/test corpus.
2. Repeated `context` values may represent segments originating from the same larger source context. Potentially related rows must be kept together in any later partitioning design if that grouping relationship is verified.
3. The dataset does not yet provide demonstrated independent human semantic ground truth for the LENS Semantic Fidelity endpoint. Parallel translation columns alone do not establish such ground truth.
4. No confirmatory hypothesis testing, model evaluation, or claim of semantic-fidelity performance is authorized by this profile.
5. No raw dataset payload is to be committed to Git. Keep the acquired copy local and preserve the acquisition manifest and hashes separately.

## 6. Admission checklist — current state

| Check | Status |
|---|---|
| Dataset identifier and immutable revision recorded | Observed in acquisition manifest |
| Local split and schema inspected | Completed provisionally |
| Language text population | Observed in initial profile |
| Type-aware missingness and numeric-field validation | Pending corrected profiler execution |
| Duplicate and repeated-context assessment | Initial profile completed; interpretation pending |
| Source-document identity / grouping validation | Pending |
| URL provenance and missing-URL treatment | Pending |
| Translation alignment and semantic quality assessment | Pending |
| Dataset licence and access terms review | Pending researcher verification |
| Partitioning and leakage protocol | Pending |
| Final dataset admission decision | **PENDING — NOT ADMITTED** |

## 7. Next action

Run:

```bash
python -m py_compile scripts/profile_in22_gen.py
python scripts/profile_in22_gen.py
```

Append the corrected output and a dated decision record after execution. Do not overwrite the original acquired data or retroactively change the recorded revision.

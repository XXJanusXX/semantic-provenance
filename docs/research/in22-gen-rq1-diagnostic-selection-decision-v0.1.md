# IN22-Gen RQ1 diagnostic selection decision record v0.1

**Decision status:** Researcher-selected scope recorded; execution remains pending  
**Decision date:** 2026-12-28  
**Protocol:** `docs/research/in22-gen-rq1-diagnostic-protocol-v0.1.md`  
**Dataset:** `ai4bharat/IN22-Gen`  
**Pinned revision:** `e042ab3d3063110b1a85efa0a59bdbf8553bb928`  
**Split:** `test`  
**Admission state:** `PENDING_RESEARCHER_REVIEW`

## 1. Researcher decision

The researcher selected all four Dravidian language columns for the initial RQ1 diagnostic:

| Language | Dataset column |
|---|---|
| Tamil | `tam_Taml` |
| Malayalam | `mal_Mlym` |
| Telugu | `tel_Telu` |
| Kannada | `kan_Knda` |

English (`eng_Latn`) is the common source-language segment. Each selected target-language column is paired with English within the same original provider row.

The four language pairs are assessed as separate language-pair observations. They are not treated as four independent source cases. The source row and source-group identity remain the common clustering/provenance references.

## 2. Source stratum and selection scope

The initial source-group-aware diagnostic is restricted to the provider `wiki` stratum.

- Include all 512 `wiki` rows in the pinned `test` split, subject to the protocol's non-empty-text eligibility rule.
- The prior eligibility audit reported all four selected language columns populated for all 1,024 rows, including the 512 `wiki` rows. Verify this again against the local pinned acquisition before generating the final selected-row inventory.
- The prior audit identified 410 distinct raw Wikipedia URLs among the 512 rows.
- Preserve every original provider row index.
- Include all rows belonging to each raw URL group; do not split groups.
- Use the exact raw URL as the initial group key. Do not merge URL groups through lexical normalization, redirect resolution or alias assumptions.
- The 17 Wikivoyage rows are not part of the exact `en.wikipedia.org` URL normalizer scope. They remain in the acquired dataset. If present in the `wiki` source stratum, retain them in this diagnostic under their exact raw URL grouping and mark their normalizer scope as out-of-scope; do not silently drop them.
- Exclude the 512 `web` rows from this source-group-aware selection because the acquired metadata does not provide URL or document identifiers. This is a scope limitation, not a claim that those records are malformed. A separate descriptive web-stratum analysis would require a separate decision record.

This is a census of the eligible Wikipedia source stratum, not a random sample. No random seed or random selection procedure is required. This avoids an arbitrary sample-size choice and preserves all repeated raw-URL groups within the selected source stratum.

## 3. Planned diagnostic volume

Before eligibility filtering:

- Source rows: 512
- Raw URL groups: 410
- English–Tamil pair observations: 512
- English–Malayalam pair observations: 512
- English–Telugu pair observations: 512
- English–Kannada pair observations: 512
- Total planned language-pair observations: 2,048

These are planning counts based on the prior corpus audit, not newly generated selection output. The final selected-row inventory must report actual counts and any eligibility exclusions. If counts differ, preserve the observed result and investigate; do not force the inventory to match these planning figures.

## 4. Deterministic selection procedure

The selection script or notebook must:

1. Load only the locally preserved acquisition corresponding to the exact pinned revision and `test` split.
2. Verify the resolved revision against the acquisition manifest.
3. Enumerate the split in provider order, retaining each original zero-based row index.
4. Select rows whose `source` value is exactly `wiki`.
5. Apply the protocol's non-empty English and four target-language text requirements. Record each failure with row index and reason; do not silently omit it.
6. Retain the exact raw URL and assign a group key equal to that raw URL. Missing or empty URLs must be flagged as a protocol deviation and excluded from source-group-aware selection pending review.
7. Retain all selected rows for every raw URL group.
8. Sort the final inventory by original row index; do not sort or renumber the provider dataset itself.
9. Produce one language-pair observation per selected row per target language, linked to the same source-row ID and raw-URL group key.
10. Write a machine-readable selection manifest and human-readable summary, each with SHA-256 digests. Record script commit, runtime/dependencies, command, timestamp and source acquisition-manifest digest.

The deterministic output must be reproducible from the same pinned decoded dataset and script version. No network lookup, redirect resolution, content rewriting, semantic correction or partition assignment is part of selection.

## 5. Prespecified handling of known issues

- Preserve and flag the reported Tamil repeated-value anomaly at provider rows 302 and 325 if it appears in the selected source stratum. Do not correct, remove or classify it as a confirmed translation error during selection.
- Keep the two suspected Wikipedia maintenance-template URL variants distinct unless canonical identity is verified and a separately documented amendment is approved.
- Do not use context strings or context hashes as document IDs.
- Treat `num_words` as provider metadata; whitespace token counts are descriptive only.
- Preserve raw source text and metadata unchanged.

## 6. Assessment blinding and freeze

The sole-researcher assessment must be conducted under the blinding procedure in the diagnostic protocol. The selected-row inventory and its digest must be frozen before semantic reference assessment begins. The reference-assessment ledger must be frozen and hashed before detector predictions, condition outputs or SF/SL results are exposed.

No condition execution is authorized by this selection decision. If detector/condition outputs have already been exposed for any selected case, record the exposure and do not describe that case's assessment as blinded.

## 7. Boundaries

This selection decision:

- does not admit IN22-Gen as a confirmatory benchmark;
- does not authorize H1 B3-versus-B1 testing or H3 evaluation;
- does not establish independent ground truth;
- does not create train/validation/test partitions;
- does not authorize a random row-level split;
- does not complete or amend the executable SAP;
- does not change either acquisition manifest's `PENDING_RESEARCHER_REVIEW` status.

**Current state:** Four language pairs and the Wikipedia source stratum are selected for the planned diagnostic inventory. Actual inventory generation and sole-researcher assessment remain pending.

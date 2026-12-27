# IN22-Gen acquisition reproducibility record — 2026-12-28

## Purpose and scope

This record documents the controlled reacquisition and local manifest comparison of
`ai4bharat/IN22-Gen`. It records technical acquisition and serialization evidence only.
It does not admit the dataset for confirmatory RQ1 evaluation, validate translation
quality, establish independent ground truth, or establish document-level leakage control.

## Pinned source

- Dataset: `ai4bharat/IN22-Gen`
- Hugging Face revision: `e042ab3d3063110b1a85efa0a59bdbf8553bb928`
- Original acquisition: `data/external/in22_gen/`
- Reacquisition: `data/external/in22_gen_reacquisition_20261228/`
- Both manifests report the same resolved revision.
- Both report one `test` split containing 1,024 rows.

## Reacquisition inventory

The reacquisition manifest records separate SHA-256 inventories:

| Representation | Files | Bytes |
|---|---:|---:|
| Provider snapshot | 15 | 7,710,072 |
| Decoded `datasets.save_to_disk` representation | 4 | 9,890,582 |

The reacquisition run completed and every listed file had a 64-character SHA-256 digest.

## Local comparison outcome

The original acquisition predates the split inventory schema.

- The original manifest contains no `provider_snapshot` inventory. Provider snapshot byte-level reproducibility is therefore **not comparable**.
- The original manifest contains no `decoded_dataset` inventory. The comparison utility computed SHA-256 hashes from the original local `dataset/` directory. These computed hashes are reconstructed comparison evidence and were not recorded in the original manifest at acquisition time.
- After normalizing manifest paths relative to their respective representation directories, the decoded dataset comparison reported 4 original files, 4 reacquired files, 4 identical files, 0 changed files, 0 added files and 0 removed files.
- Both decoded representations therefore match byte-for-byte for the four inventoried files on the local machine.
- Both manifests report the same source revision, split names, row counts and `PENDING_RESEARCHER_REVIEW` admission status.

## Interpretation

The evidence supports the following limited conclusion:

> The decoded IN22-Gen representation was reproduced byte-for-byte across the two local acquisitions at the same pinned Hugging Face revision, based on hashes computed from the original local decoded directory and compared with hashes recorded for the reacquisition.

This does not establish provider-snapshot reproducibility because the original provider snapshot was not preserved in the original manifest. It also does not demonstrate reproducibility across a different machine, operating system, Python environment or dependency set.

The comparison utility's overall status remains `DIFFERENCES FOUND` by design because the provider snapshot inventories are not comparable. This status must not be interpreted as a decoded dataset mismatch.

## Runtime environment recorded by the researcher

- Python: `3.13.5`
- `datasets`: `5.2.0`
- `huggingface_hub`: `2.8.0`
- `pyarrow`: `27.0.0`
- OS/kernel: Darwin `27.2.0`
- Architecture: `arm64`

The runtime details above were reported from the local acquisition environment. They do not constitute a cross-machine replication.

## Limitations and outstanding checks

1. Preserve both acquisition directories and both manifests unchanged.
2. Re-run JSON report generation after the comparison utility's JSON-output correction, validate it with `python -m json.tool`, and record the final file's path, size and SHA-256.
3. A future acquisition should preserve provider snapshot inventory from the outset. Do not retrofit or imply a historical provider inventory for the original acquisition.
4. Dataset eligibility, URL-grouping policy, source/document leakage limitations, translation/reference suitability, and the approved statistical analysis plan remain separate research decisions.

## Final local comparison report integrity

After the comparison utility's JSON-mode correction, the researcher regenerated
`data/external/in22_gen_acquisition_comparison.json` and successfully validated
it with `python -m json.tool`.

- JSON validation: passed (exit status 0).
- SHA-256: `6990515c6573a3020c23b206d07a9ad58afb790980a8825bd0833da4c582c20f`
- Local report path: `data/external/in22_gen_acquisition_comparison.json`

The JSON report was generated after the corrected utility was fetched and executed
locally. The hash above is the value reported by the researcher.

## Admission state

`PENDING_RESEARCHER_REVIEW`

Technical acquisition success and byte-identical decoded serialization do not constitute final dataset admission or authorisation for confirmatory evaluation.

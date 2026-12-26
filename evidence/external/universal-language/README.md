# External LENS Evidence Provenance — `universal-language`

**Register:** `lens-evidence-provenance-v1.0.json`  
**Purpose:** Preserve source lineage for historical LENS experiment records used as reference evidence in the dissertation.  
**Status:** Reference provenance only; not an authorization or independent reproduction record.

## Source-of-truth boundary

- Dissertation repository: [XXJanusXX/semantic-provenance](https://github.com/XXJanusXX/semantic-provenance).
- Historical technical reference: [XXJanusXX/universal-language](https://github.com/XXJanusXX/universal-language).

The original fixtures, result files, scripts and run manifests remain in `universal-language`. This repository records their paths, Git blob IDs, recorded SHA-256 digests, execution/capture commits, bounded outcomes and limitations. It does not copy or mutate the source experiment files.

## Evidence index

| Evidence ID | Reference benchmark | Recorded scope | Bounded disposition |
|---|---|---:|---|
| SCI10-V02 | UL-LENS-SCI-10 v0.2.0 | 26 cases | Executed/reproducible; bounded closure only; original broader #172 contract not fully satisfied |
| SCI11-V01 | UL-LENS-SCI-11 v0.1.0 | 11 cases | Executed; bounded empirical transformation-chain evidence |
| SCI13-V01 | UL-LENS-SCI-13 v0.1.0 | 7 cases | Executed; bounded boundary evidence; provenance review pending |

See the JSON register for the complete artifact-level inventory and digests.

## Required handling

1. Cite the original `universal-language` artifact path, not only this summary.
2. Preserve exact commit IDs, Git blob IDs and SHA-256 values when transferring evidence into thesis tables.
3. Do not treat a Git blob ID as a SHA-256 digest; they are distinct identifiers.
4. Do not infer prospective holdout, independent human adjudication, population generalisation or scientific novelty from detector agreement.
5. Keep SCI-10/11/13 separate from the current dissertation confirmatory H1-H4 / E1-E4 programme.
6. Treat local computational reruns as reproducibility records, not external human replication.
7. Recompute digests from retrieved raw bytes before any formal archival release or external submission.

## Provenance limitations

The register is a transcription of repository-recorded provenance and status. It does not independently execute the benchmark runners or verify all digest values against newly downloaded raw bytes. SCI-13 retains two distinct commit references (manifest execution commit and reconciliation package commit); they are deliberately recorded separately. SCI-10's bounded closure does not satisfy its original broader acceptance contract. SCI-11 does not establish a universal composition law. SCI-13's observation-completeness and stronger scalar-masking classes remain inconclusive.

No ethics determination, SAP freeze, dataset admission, human-review sign-off, pilot authorization or confirmatory execution authorization is created by this register.

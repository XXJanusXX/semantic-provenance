# RQ3 reproducible evaluation increment v0.1.0

## Purpose

This increment defines reproducible benchmark inputs, dataset/experiment manifests and a sequential deterministic runner. It is methodological infrastructure for evaluating RQ1 and RQ2; it does not itself execute or authorise the controlled LENS/SCI-12 programme.

## Implemented contracts

### Benchmark case

A case contains:

- stable case and condition identifiers;
- an explicit DEVELOPMENT, VALIDATION or HELD_OUT split;
- source and transformed structured records;
- reference labels with explicit authority metadata (synthetic oracle specification or researcher-assigned source-supported label record), evidence references and codebook/version identifiers;
- metadata.

The evaluator callback receives only the source and transformed records. Ground-truth labels are retained separately and compared only after the evaluator returns. This is an interface-level separation; external evaluator implementations must still be audited for indirect leakage.

### Dataset manifest

Every benchmark case must carry `metadata.source_reference` with a registered `source_id`, provider/local `record_id` and exact registered citation. `build_dataset_manifest` resolves each reference against the supplied source-register document and fails closed for missing, unregistered, candidate, excluded or citation-mismatched sources. The only non-admitted status accepted is `synthetic-fixture`, explicitly limited to software tests and never treated as empirical evidence.

The dataset manifest records sorted source references, exact source citations and a digest of the complete source-register document, alongside dataset identity/version, licence identifier, sorted case inventory and per-case SHA-256 digests. Cases and source references are sorted before hashing. `verify_dataset_manifest` and `run_benchmark` revalidate source references against the supplied register, so changing register metadata or substituting an unregistered source invalidates verification. The dataset-manifest schema requires these provenance fields.

This is a traceability and consistency control; it does not itself establish that a licence is valid, that a dataset is lawfully usable, or that provider metadata is factually correct.

### Experiment manifest

The experiment manifest binds protocol and SAP version labels, code revision, dataset digest, condition ID, environment metadata, random seed and timestamp. Its digest is recomputed before execution. The seed is recorded but this generic runner does not control randomness inside an evaluator; adapters must implement and report their own deterministic seeding behavior.

### Deterministic runner

The runner executes sequentially in case-ID order, rejects duplicate IDs and condition/dataset mismatches, separates ground truth from evaluator arguments, and records failed cases rather than silently dropping them. Missing predictions are retained as non-evaluable/missing detector outcomes against the frozen reference-label inventory; they are not silently treated as disagreements unless the SAP defines that treatment. The run output is hashed.

## Important methodological limits

- This is a runner contract, not a full benchmark programme.
- No licensed external dataset is bundled or acquired by this increment.
- Reference labels are supplied by the caller; the runner does not itself perform researcher annotation, derive synthetic oracle labels or verify the substantive authority of a reference label.
- The runner does not generate transformations, call LLMs or define experimental conditions.
- No statistical tests, confidence intervals, multiplicity adjustment or SAP endpoint calculations are implemented.
- A reproducible run is not necessarily scientifically valid; construct validity, ground-truth quality, protocol compliance and independent replication remain separate requirements.
- No SCI-12 pilot or confirmatory execution is performed or authorised by this code.

## Validation

Synthetic tests cover stable dataset digests, content tampering, experiment manifest tampering, deterministic case ordering, ground-truth separation at the callback boundary, failed-case accounting and missing predictions. All RQ3 JSON schemas are checked as Draft 2020-12 schemas.

## IN22 candidate adapter increment

`in22_adapter.py` normalizes already-acquired IN22-Gen and IN22-Conv rows into a version-pinned, language-configured record contract. It retains source identifiers, domains and conversation grouping, produces the source-register citation reference, rejects missing paired-language fields and duplicate record IDs, and detects partition leakage across aligned source sentences or conversation `doc_id` groups. The adapter performs no network access, downloads no gated files, creates no semantic ground truth, assigns no experiment split and does not authorize execution. Its tests use synthetic fixtures only.

The IN22 dataset remains a candidate and is not admitted. The current institutional ethics/privacy assessment does not yet cover IN22; update the institutional determination and verify the Hugging Face access conditions before any download or annotation.

## Remaining RQ3 work

- Licensed dataset acquisition and source-level licence review.
- Synthetic case generation with explicit semantic-loss categories.
- Approved researcher-led reference-label protocol, synthetic oracle separation, intra-rater consistency procedure and optional external review policy.
- Frozen B0–B4 condition manifests and protocol/SAP reconciliation.
- Environment/container digest capture and adapter-specific seed controls.
- Statistical analysis implementation strictly from the approved frozen SAP.
- Replication package, reporting tables and independent rerun procedures.


## M4 annotation and synthetic boundary dataset increment

The validation-sequence branch contains optional multi-reviewer annotation vote and adjudication contracts, including two-rater agreement utilities. These are optional software capabilities, not protocol requirements. The approved provisional research design is single-researcher annotation, with deterministic synthetic oracle labels where the transformation specification supplies an unambiguous expected outcome, source-supported researcher-assigned labels for real-world cases, detector-output blinding, and a predeclared intra-rater consistency check. A deterministic synthetic boundary generator covers preservation, omission, introduction, substitution, polarity reversal, relation changes, temporal shifts, modality changes, unit conversion/error and a limited constraint contradiction pattern. Generated cases remain engineering fixtures until their oracle manifests are frozen and they are admitted under the research protocol.

## M5 SAP-governed analysis orchestration increment

`sap_contract.py` adds endpoint specifications, draft/frozen SAP states, approval-reference gating, plan digest verification, method-pluggable endpoint execution and NONE/BONFERRONI/HOLM p-value adjustment within declared multiplicity families. It deliberately does not select tests, estimands, thresholds, populations or missing-data policies. Statistical methods must be registered and named in an externally approved frozen SAP. No live LENS/SCI-12 experiment is launched by this module.

## M6 replication preflight scaffold

`replication_preflight.py` verifies dataset and experiment manifest digests, exact source-register digest, every source ID/record ID/citation reference and admission status, dataset linkage, exact code revision, frozen SAP status, a non-empty dependency lock and immutable container image reference. `replication/` documents the lock-generation and container-build process. A complete release still requires the generated hash-pinned lock, verified base-image digest, licensed dataset and externally approved frozen SAP.

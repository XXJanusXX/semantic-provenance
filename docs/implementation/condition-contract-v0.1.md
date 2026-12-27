# LENS condition contract v0.1

## Authority

This contract operationalises the six conditions and four-hypothesis mapping in the investigator-designated reviewed DBA proposal. It does not amend the proposal, authorize an experiment, or imply that a condition has been executed.

## Condition definitions

| Condition | Approved definition | Contract treatment |
|---|---|---|
| B0 | Direct transformation | Common execution manifest only; no unsupported assumption that it is deterministic |
| B1 | Ollama-mediated direct transformation | Requires model identity/digest, task/source digests, seed and generation options |
| B2 | Semantic/ontological mediation | Requires a named ontology/version, mapping-rules digest and adapter identity |
| B3 | Ollama with LENS contract and semantic validation | Requires B1 model controls plus semantic-contract, invariant-registry, validator and reconciliation versions |
| B4 | B3 plus conventional integrity and provenance | Requires B3 controls plus canonicalization, digest algorithm, provenance schema and trust-store digest |
| B5 | B4 plus DLT | Optional/deferred; manifest is structurally valid only when explicitly non-confirmatory |

## Confirmatory comparisons

- H1 (primary): B3 versus B1 on SF.
- H2 (secondary): B3 versus B1 on RFR.
- H3 (secondary): detector versus independent ground truth on prespecified positive semantic-loss boundary cases.
- H4 (secondary): B4 versus B3 on PC.
- RQ3: reproducibility criteria; no separate confirmatory hypothesis.

## Matched controls

`validate_b1_b3_pair` requires the same case, comparison-pair ID, source revision, dataset manifest, environment, model ID and digest, task-instruction digest, source-input digest, seed and generation settings. The LENS-specific system context and contract digests may differ because those are part of the B3 treatment.

`validate_b3_b4_pair` requires the B3 and B4 executions to match on source, environment, model, task, input, generation settings and LENS contract/registry/validator versions. B4 adds the conventional cryptographic/provenance evidence.

H3 evidence requires a positive-case-set digest, independent ground-truth digest, annotator-set digest and adjudication-record digest, plus an explicit assertion that ground truth is independent of detector output.

## Evidence boundary

The validators check manifest completeness and matched design controls. They do not establish semantic correctness, ground-truth validity, ethics approval, SAP approval, dataset admission, statistical support or execution authorization. Missing external approvals remain blockers.

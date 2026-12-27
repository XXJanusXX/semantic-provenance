# Condition execution evidence envelope v0.2

## Purpose and compatibility

This is a proposed, versioned evidence-envelope schema for engineering validation of LENS condition-run records. It supplements rather than edits the existing `condition_contract.py` and v0.1 condition manifest contract. Existing v0.1 records remain governed by their original schema and validator.

The envelope is a structural record format. Schema validity does not authorize execution, approve a SAP or dataset, admit evidence, establish scientific validity, or certify that a referenced artifact is accessible or authentic.

## Status semantics

- `COMPLETED`: requires a completion timestamp and at least one artifact reference. Model-mediated conditions additionally require request, response and output artifact roles.
- `FAILED`: requires a completion timestamp and structured error code/category/message. Partial artifacts may be retained; failure evidence is not discarded.
- `NOT_RUN`: requires a reason, prohibits a completion timestamp/error object, and permits no output artifacts.

Every artifact reference records a stable ID, role, SHA-256 digest, media type and locator. A schema check cannot verify the bytes at that locator or establish their source support.

## Condition-specific bindings

- B0 retains common runner, source, dataset, environment and configuration identity without asserting determinism.
- B1/B3/B4/B5 bind model identity, model digest, instruction digest and generation settings; request/response/output artifacts are required for model-mediated records.
- B2 binds ontology identity/version, source reference, optional license reference and mapping-rules digest. The schema does not select or approve an ontology authority.
- B3/B4/B5 bind the LENS contract, invariant registry, validator and reconciliation versions.
- B4/B5 record provenance-chain digest/count separately from signature verification and signer-identity status. Chain integrity must not be represented as signer authentication.
- B5 remains non-confirmatory and requires a ledger descriptor.

## Retry lineage

Attempt 1 cannot declare a retry parent. Attempts after 1 require a parent execution ID and reason. This records lineage only; a consumer must separately verify that attempts preserve the frozen case/configuration and do not overwrite prior records. The schema cannot enforce cross-record immutability.

## Explicit non-goals

This schema does not encode or grant ethics/SAP authorization, dataset eligibility, evidence admission, human-review completion, statistical endpoints, or hypothesis decisions. It does not change RQs, hypotheses, metrics, B0–B5 definitions, ground-truth rules, or the frozen SAP. All fixtures are synthetic engineering examples; no live runner, acquisition, pilot or confirmatory execution is included.

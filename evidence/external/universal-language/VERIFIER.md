# LENS evidence provenance verifier

This read-only utility checks the evidence objects referenced by
`lens-evidence-provenance-v1.0.json` against a local clone of
`XXJanusXX/universal-language`.

## Run

From the root of this repository:

```bash
python -m scripts.verify_lens_evidence_provenance \
  --source-repo /path/to/universal-language \
  --register evidence/external/universal-language/lens-evidence-provenance-v1.0.json \
  --output evidence/external/universal-language/verification-report.json
```

It uses only the Python standard library and Git. It does not check out or modify
source files, execute benchmark code, or change the source repository.

## Verification semantics

- `VERIFIED`: expected Git blob object exists, Git's blob SHA-1 recomputes,
  recorded SHA-256 matches raw blob bytes, and a recorded candidate commit
  resolves the expected path to that blob.
- `BLOB_VERIFIED_PATH_REF_UNCONFIRMED`: object identity and SHA-256 match,
  but none of the record's explicitly listed commit refs resolves the path.
- `MISSING_GIT_OBJECT`, `GIT_BLOB_MISMATCH`, `SHA256_MISMATCH`: hard failures.
- `NO_RECORDED_BLOB_SHA`: artifact is listed for traceability but has no
  expected blob identity, so this utility cannot verify its bytes.

The tool uses only commit references already recorded in the provenance register.
It does not infer missing commits or digest values. For SCI-13, the execution
commit and reconciliation/package commit remain separate candidates.

A successful run verifies the identity and bytes of the listed Git objects. It
does not establish benchmark correctness, independent human replication,
confirmatory status, ethics approval, SAP freeze, dataset admission, or research
execution authorization. Historical SCI-10/11/13 evidence remains bounded and
non-confirmatory for current dissertation H1-H4.

## Tests

```bash
python -m pytest tests/test_verify_lens_evidence_provenance.py
```

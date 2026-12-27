# B1 Ollama execution evidence binding v0.1

## Scope

This helper binds an already completed Ollama adapter result to the B1 section
of the versioned condition execution envelope. It does not execute a model call;
the caller must explicitly invoke the existing adapter.

## Bound fields

- Resolved model identifier and model artifact digest.
- Prompt, task-instruction, system-instruction and source-input digests.
- Exact request, response and output digests.
- Seed, temperature, top-p and maximum generated-token setting.
- Three artifact references whose SHA-256 values must match the corresponding
  digests in the model evidence object.

The artifact locators use `urn:sha256:` content-addressed identifiers. They
identify the digest but do not prove that bytes are durably stored, accessible,
licensed or independently inspected.

## Safeguards

The helper rejects missing or mismatched model identity, incomplete calls and
malformed digests. It uses the existing Ollama adapter and model-identity types;
it adds no transport, retry, cryptographic or trust-store implementation.

Tests use a synthetic fake transport only. This is engineering validation,
not B1 empirical execution, dataset admission, authorization or hypothesis
testing. Frozen protocol and SAP artifacts remain unchanged.

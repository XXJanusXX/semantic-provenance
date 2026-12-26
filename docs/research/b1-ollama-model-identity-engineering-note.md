# B1 model identity probe — engineering note

Status: implemented on the PR #11 research branch; development-only. This note does not authorize a pilot, held-out run, or confirmatory experiment.

## Purpose

`ollama_model_identity.py` resolves an exact installed model name against the local Ollama `/api/tags` inventory and requires exactly one matching entry, a syntactically valid SHA-256 digest, and a positive model size. It performs a read-only GET; it does not pull models, resolve aliases, retry, or fall back.

The resulting `OllamaModelIdentity` evidence includes the exact requested/resolved tag, Ollama-reported digest (without the `sha256:` prefix for compatibility with the condition manifest's 64-hex digest field), model size, resolution timestamp, endpoint and an explicit evidence-scope marker.

## Required use in a development runner

1. Resolve the identity before invoking `OllamaChatAdapter.transform()`.
2. Bind the returned `model_digest` to the B1/B3 condition manifest; do not populate that field from a model tag string or a manually typed placeholder.
3. Retain the full `to_evidence_dict()` output with the run evidence.
4. Resolve again if the local model inventory changes; a changed digest is a different model artifact for comparison purposes.
5. Preserve separate runtime/environment identity evidence (Ollama version, host/container image digest, relevant runtime configuration). The tags digest alone does not identify the runtime or prove the server actually executed the reported weights.

## Evidentiary limitation

The digest is reported by the local Ollama service. This probe establishes what that service reports in its local model inventory; it is not an independently signed attestation, trusted-hardware measurement, proof of server integrity, or proof that the inference request used the same model bytes. Do not describe it as independent model attestation.

## Validation boundary

The accompanying tests use synthetic HTTP responses and exercise exact-match, duplicate, absent, malformed-digest, invalid-size and alias rejection. They are software tests only. They do not call a live Ollama service, acquire data, execute a LENS condition, or generate research observations.

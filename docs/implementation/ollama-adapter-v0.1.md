# Ollama transformation adapter v0.1

## Purpose

Provide a controlled, auditable, non-streaming Ollama chat call for the B1 direct Ollama-mediated transformation baseline and as the model-call component reused by B3. This is an adapter increment, not an executed experiment.

## Implemented behaviour

- Explicit model identifier, base URL, seed, temperature, top-p, token limit, timeout and keep-alive.
- Non-streaming `/api/chat` requests; no automatic retries or model fallbacks.
- Captures requested and returned model identifiers, creation timestamp, completion state, token counts and duration fields when supplied by Ollama.
- Computes prompt, request, response and output SHA-256 digests.
- Fails closed on HTTP errors, server errors, malformed responses, missing message content, missing model identity or invalid response metrics.
- Uses a transport protocol so tests can inject a deterministic fake; importing the module performs no network access.

## Condition mapping

- **B1:** use this adapter for the direct Ollama-mediated transformation; retain task prompt, model tag, seed, generation options, source input digest, output digest and run manifest.
- **B3:** reuse the same model-call configuration as B1, then apply the LENS semantic contract, invariant validation, reconciliation and required evidence capture. The adapter does not itself implement the full B3 orchestration.
- **B0:** remains the direct transformation reference condition; its concrete execution adapter must be specified in the controlled protocol and must not be guessed from B1.
- **B2:** semantic/ontological mediation remains dependent on a named ontology, mapping rules and adapter; none is selected by this increment.
- **B4:** cryptographic and provenance primitives exist, but the end-to-end B4 execution wrapper and trust/identity evidence still require integration.
- **B5:** DLT remains optional and deferred.

## Reproducibility requirements before local execution

1. Record the exact Ollama model name and immutable model digest/manifest; a mutable tag alone is insufficient.
2. Record Ollama version, operating environment, model quantization, hardware/runtime, prompt template and generation options.
3. Record exact input and output artifacts, request/response digests, run timestamps, errors and failed attempts.
4. Preserve model load/evaluation metrics where available.
5. Keep B1 and B3 model, prompt/task, input, schema and environment matched; record all extra B3 validation, retry or repair overhead.
6. Do not treat a successful model response, schema pass, digest or signature as semantic correctness.

## Validation boundary

Unit tests use an injected fake transport and synthetic text only. No live Ollama server was contacted in CI, no dataset was acquired, and no B1/B3 experiment was executed or authorized by this document.

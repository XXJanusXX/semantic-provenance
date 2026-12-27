# Semantic Provenance

**Semantic Preservation, Cryptographic Provenance and Reproducible Evaluation in AI-Driven Information Transformations**

This repository is the public research and software home for investigating how task-relevant meaning can be measured across AI-driven information transformations, how transformation evidence can be made verifiable, and how these mechanisms can be evaluated reproducibly.

## Research questions

- **RQ1 — Semantic preservation:** To what extent can structured semantic-preservation measures detect and quantify preservation or loss of task-relevant information across AI-driven transformations?
- **RQ2 — Cryptographic provenance and integrity:** To what extent can canonicalization, content addressing, digital signatures and provenance verification provide reproducible evidence of integrity and traceability across semantic transformation workflows?
- **RQ3 — Reproducible evaluation:** How can reproducible datasets, benchmark protocols and experimental procedures evaluate the effectiveness, reliability and limitations of semantic-preservation and provenance mechanisms?

## Research hypotheses

H1 is the sole primary hypothesis (semantic fidelity). H2–H4 are secondary hypotheses (reconciliation failure rate, detection performance on positive semantic-loss boundary cases, and provenance continuity). RQ3 is methodological and has no separate confirmatory hypothesis. These statements are research propositions, not established findings.

## Research workstreams

Implementation is separated into three dedicated branches:

- [RQ1 — Semantic preservation](https://github.com/XXJanusXX/semantic-provenance/tree/research/rq1-semantic-preservation)
- [RQ2 — Cryptographic provenance](https://github.com/XXJanusXX/semantic-provenance/tree/research/rq2-cryptographic-provenance)
- [RQ3 — Reproducible evaluation](https://github.com/XXJanusXX/semantic-provenance/tree/research/rq3-reproducible-evaluation)

Each workstream is delivered through its own pull request. The PR dependency chain is stacked where shared contracts are required. `main` is reserved for reviewed, validated and explicitly approved integrated implementation. See [workstream architecture and integration policy](docs/architecture/research-workstream-architecture.md).

## Research status

An initial executable software prototype is available as `semantic_provenance.py`. It provides invariant-level semantic evaluation, a constrained canonical JSON profile, SHA-256 digesting and hash-linked transformation provenance. RQ1 now also defines a versioned semantic representation, invariant registry and model-neutral extraction adapter contract. These are initial engineering contracts, not a complete semantic understanding system.

Implementation and tests are software-engineering evidence only; they do not establish empirical performance, hypothesis support, confirmatory findings or generalisability. Confirmatory evaluation remains subject to the controlled protocol, benchmark, a sole-researcher independent reference assessment, with decisions grounded in frozen source evidence and made blind to detector and condition outcomes, the H3 performance criteria in the statistical analysis plan and explicit execution authorisation. Independence is from detector outputs and outcome leakage; it does not require a second annotator, inter-rater adjudication or external replication.

The canonicalization profile is constrained and is not claimed as full RFC 8785/JCS compliance. Digital-signature authenticity is not yet implemented. A successful integrity or provenance check does not establish semantic correctness.

## Repository map

- [Research objectives](docs/research/research-objectives.md)
- [Research questions](docs/research/research-questions.md)
- [Research hypotheses](docs/research/research-hypotheses.md)
- [Research contributions](docs/research/research-contributions.md)
- [Research boundaries and limitations](docs/research/research-boundaries.md)
- [Sole-researcher reference validation protocol v0.1](docs/rq1-sole-researcher-reference-validation-protocol-v0.1.md)
- [H3 ground-truth and SAP reconciliation v0.1](docs/h3-ground-truth-and-sap-reconciliation-v0.1.md)
- [Core prototype notes](docs/implementation/core-prototype-v0.1.md)
- [RQ1 semantic contract increment v0.3](docs/implementation/rq1-semantic-contracts-v0.3.md)
- [RQ2 cryptographic provenance increment v0.1](docs/implementation/rq2-cryptographic-provenance-v0.1.md)
- [RQ3 reproducible evaluation increment v0.1](docs/implementation/rq3-reproducible-evaluation-v0.1.md)
- [Semantic representation schema](schemas/semantic-representation.schema.json)
- [Invariant registry schema](schemas/invariant-registry.schema.json)
- [LENS architecture](docs/architecture/figure-1-lens-high-level-architecture.mmd)
- [Experimental design](docs/architecture/figure-2-experimental-conditions-hypothesis-mapping.mmd)

## Development

Install with `python -m pip install -e '.[dev]'` and run `python -m pytest`. Tests use synthetic data only. CI validates Python compilation, Ruff, pytest coverage and all JSON schemas.

## Licensing and citation

Original code and documentation are licensed under Apache-2.0, subject to rights and licence terms for third-party materials. Cite using [CITATION.cff](CITATION.cff).

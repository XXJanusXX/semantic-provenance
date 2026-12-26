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

Implementation is organised into three research workstreams:

- [RQ1 — Semantic preservation](https://github.com/XXJanusXX/semantic-provenance/tree/research/rq1-semantic-preservation)
- [RQ2 — Cryptographic provenance](https://github.com/XXJanusXX/semantic-provenance/tree/research/rq2-cryptographic-provenance)
- [RQ3 — Reproducible evaluation](https://github.com/XXJanusXX/semantic-provenance/tree/research/rq3-reproducible-evaluation)

The integrated research workstreams are maintained on `main`; subsequent validation milestones are developed on dedicated branches and reviewed through pull requests. See [workstream architecture and integration policy](docs/architecture/research-workstream-architecture.md).

## Research status

An initial executable software prototype is available as `semantic_provenance.py`. It provides invariant-level semantic evaluation, a constrained canonical JSON profile, SHA-256 digesting and hash-linked transformation provenance. RQ1 now also defines a versioned semantic representation, invariant registry and model-neutral extraction adapter contract. These are initial engineering contracts, not a complete semantic understanding system. The validation-sequence branch adds cross-record reference validation, typed semantic paths, contextual applicability and a structured reconciliation taxonomy; these additions remain subject to review before integration.

Implementation and tests are software-engineering evidence only; they do not establish empirical performance, hypothesis support, confirmatory findings or generalisability. Confirmatory evaluation remains subject to the controlled protocol, benchmark and independent ground-truth requirements, statistical analysis plan and explicit execution authorisation.

The initial constrained canonical JSON profile remains available for compatibility. An explicit RFC 8785/JCS canonicalization API and cross-language test vectors are provided separately; provenance record versioning must identify the canonicalization profile before interoperability claims are made. Ed25519 signing and verification are implemented. A caller-managed in-memory trust-store lifecycle primitive supports rotation, expiry, revocation and compromise status, while durable authenticated storage, KMS/HSM integration and organizational identity proofing remain external responsibilities. A successful integrity or provenance check does not establish semantic correctness.

## Repository map

- [Research objectives](docs/research/research-objectives.md)
- [Research questions](docs/research/research-questions.md)
- [Research hypotheses](docs/research/research-hypotheses.md)
- [Research contributions](docs/research/research-contributions.md)
- [Research boundaries and limitations](docs/research/research-boundaries.md)
- [Core prototype notes](docs/implementation/core-prototype-v0.1.md)
- [RQ1 semantic contract increment v0.3](docs/implementation/rq1-semantic-contracts-v0.3.md)
- [RQ2 cryptographic provenance increment v0.1](docs/implementation/rq2-cryptographic-provenance-v0.1.md)
- [RQ3 reproducible evaluation increment v0.1](docs/implementation/rq3-reproducible-evaluation-v0.1.md)
- [IN22 Dravidian-language adapter](in22_adapter.py)
- [Replication package instructions](replication/README.md)
- [Scientific metadata benchmark design](docs/benchmark-design-scientific-metadata-v0.1.md)
- [Dataset eligibility register](docs/dataset-eligibility-register-v0.1.md)
- [Research source citation and provenance policy](docs/research-source-citation-and-provenance-policy-v0.1.md)
- [Preliminary ethics, privacy and data-management assessment](docs/ethics-privacy-data-management-assessment-v0.1.md)
- [Machine-readable research source register](research/source-register.json)
- [Research source register schema](schemas/research-source-register.schema.json)
- [IN22 candidate source register entry](research/source-register.json)
- [OpenAlex acquisition utility](openalex_acquisition.py)
- [OpenAlex acquisition workflow](docs/implementation/openalex-acquisition-v0.1.md)
- [OpenAlex source and API review (2026-12-26)](docs/implementation/openalex-source-review-2026-12-26.md)
- [Research readiness and evidence matrix v0.3](docs/research-readiness-evidence-matrix-v0.1.md)
- [Dissertation traceability matrix v0.2 — approved-proposal aligned](docs/dissertation-traceability-matrix-v0.1.md)
- [M1 semantic validation and reconciliation](docs/implementation/rq1-semantic-contracts-v0.3.md)
- [M2/M3 canonicalization, trust lifecycle and provenance DAG](docs/implementation/rq2-cryptographic-provenance-v0.1.md)
- [M4/M5/M6 annotation, SAP orchestration and replication preflight](docs/implementation/rq3-reproducible-evaluation-v0.1.md)
- [Semantic representation schema](schemas/semantic-representation.schema.json)
- [Invariant registry schema](schemas/invariant-registry.schema.json)
- [LENS architecture](docs/architecture/figure-1-lens-high-level-architecture.mmd)
- [Experimental design](docs/architecture/figure-2-experimental-conditions-hypothesis-mapping.mmd)

## Development

Install with `python -m pip install -e '.[dev]'` and run `python -m pytest`. Tests use synthetic data only. CI validates Python compilation, Ruff, pytest coverage, JSON schemas, the machine-readable source register, and fail-closed benchmark source/citation references.

## Licensing and citation

Original code and documentation are licensed under Apache-2.0, subject to rights and licence terms for third-party materials. Cite using [CITATION.cff](CITATION.cff). External research sources must also be registered and cited under the [source citation and provenance policy](docs/research-source-citation-and-provenance-policy-v0.1.md).

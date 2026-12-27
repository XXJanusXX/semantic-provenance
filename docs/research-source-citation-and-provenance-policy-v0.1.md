# Research source citation and provenance policy v0.1 — DRAFT

**Status:** Mandatory project-level documentation control, subject to investigator and institutional review. This policy does not approve a dataset, grant a licence, or authorize research execution.

## 1. Governing rule

Every external data source used to construct a research dataset, benchmark, analysis, table, figure or reported result must have a traceable source record and an appropriate citation. Citations are required at both the dissertation level (in-text citation and APA 7 reference where applicable) and the machine-readable research-evidence level (source register and acquisition/experiment manifests).

A citation is not a substitute for licence permission, privacy/ethics review, consent, access authorization or institutional approval.

## 2. Source-register requirements

Each source must have a stable source_id and a record in research/source-register.json that validates against schemas/research-source-register.schema.json. Required fields include source type, title, creator, publisher, canonical URL, access date, citation, licence assessment, research role and status. A source with status candidate, excluded or reference-only cannot be used to construct a benchmark dataset. Benchmark use requires status admitted; synthetic-fixture is permitted only for explicitly labelled software fixtures, never empirical analysis.

For sources that are datasets or APIs, retain a record-identifier field. API-derived releases must additionally capture the exact endpoint, query/filter parameters, selected fields, sample seed, pagination, retrieval timestamp, response metadata and raw-response digest in the acquisition manifest. Do not put credentials or access tokens in the register, query manifest, logs or committed files.

## 3. Record-level provenance

Every benchmark case must contain `metadata.source_reference` with the source-register ID, provider or stable local record identifier, and citation copied exactly from the register. Dataset manifests must contain the deduplicated source references, matching citation inventory and a digest of the complete source-register document. Manifest construction and replication preflight must fail closed for missing, unregistered, non-admitted or citation-mismatched references.

Every acquired record must retain, where supplied by the provider:
- provider/source ID and canonical record URL;
- DOI or other persistent identifier;
- dataset/release identifier and version;
- retrieval timestamp (UTC);
- source-register source_id;
- applicable licence/rights metadata;
- raw source-response or source-record digest;
- inclusion/exclusion decision and reason.

If a provider supplies no persistent identifier or canonical record URL, document that limitation and use a stable local record key without representing it as a provider identifier.

## 4. Citation practice

- Cite scholarly works in the dissertation using APA 7 author-date citations and complete reference-list entries, including DOI URLs when available.
- Cite datasets using the provider's recommended dataset citation; include release/version, persistent identifier and access date when the provider's citation guidance calls for it.
- Cite API documentation and API-derived data separately: documentation explains the interface; the acquisition manifest identifies the actual retrieved data.
- Cite software, packages and standards by their authoritative publication or project reference and exact version/release.
- Cite figures, tables and derived analyses to the underlying source records or dataset release; state when data are transformed, aggregated or generated.
- Label synthetic data explicitly and cite the generator/code version, seed and transformation specification. Synthetic fixtures are not empirical observations or independent ground truth.
- Cite every externally sourced value, claim, dataset and method at the point of use. Do not rely solely on a general bibliography entry where a specific source can be identified.

## 5. Rights and eligibility separation

The source register records a source-level assessment, not a legal conclusion. Check the licence of the specific release and, where relevant, the rights attached to underlying content or locations. Public accessibility does not itself establish permission to reproduce or redistribute. Do not include abstracts, full text, PDFs or other third-party content unless separately cleared.

## 6. Release and validation gates

Before a dataset is admitted:
1. every source has a valid register entry;
2. every acquired record links to a registered source and retains its provider identifier;
3. the acquisition manifest records query, retrieval and digest evidence;
4. the licence and institutional privacy/ethics decisions are recorded;
5. the dataset manifest references the source IDs and human-readable citations;
6. dissertation citations and reference-list entries are reconciled;
7. independent reconstruction instructions identify the source version and access conditions.

A release must fail validation when a required source citation, source ID, record identifier or acquisition provenance field is missing, when a citation differs from its registered citation, when the source is not admitted, or when the source-register digest does not match. Exceptions must be explicitly documented and approved; do not silently substitute inferred metadata.

## 7. Current scope and limitations

The initial register lists candidate sources only. It does not claim that OpenAlex, Crossref or S2ORC records have been acquired, admitted or used in empirical analysis. Source-level licence statements are provisional and must be checked against the precise release at acquisition. No empirical data acquisition or experiment is authorized by this policy.

## 8. Maintenance

Update the source register whenever a source is added, removed, replaced, versioned or newly accessed. Preserve prior register versions with the corresponding Git commit and dataset manifest. Record corrections as changes rather than silently rewriting the provenance history.

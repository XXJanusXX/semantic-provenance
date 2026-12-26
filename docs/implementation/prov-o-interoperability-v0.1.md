# PROV-O interoperability adapter v0.1

## Scope

This increment implements KGE-02 as a deterministic export adapter from existing LENS provenance and assertion lifecycle records to PROV-O-aligned JSON-LD. It is an interchange representation, not a second provenance store, cryptographic subsystem, or scientific evidence authority.

## Mapping: provenance records

- A LENS `ProvenanceRecord` is represented as a `prov:Activity`.
- Input and output digests are represented as `prov:Entity` resources identified by `urn:sha256:{digest}`.
- The activity uses its input entity and generates its output entity.
- The existing agent string is represented as a `prov:Agent` and linked with `prov:wasAssociatedWith`.
- A prior record digest is mapped to `prov:wasInformedBy`.
- LENS-specific record identifiers, digests and metadata are retained as `lens:` properties.

This maps the existing record semantics without changing the source record or signature format.

## Mapping: evidence-bearing assertion lifecycle

- A semantic assertion is represented as a `prov:Entity`.
- Its source locators are linked using `prov:wasDerivedFrom` and `prov:hadPrimarySource`.
- A temporal lifecycle event is represented as a `prov:Activity` that generates the assertion entity.
- Recorded time uses PROV-O `prov:startedAtTime`; valid-time boundaries remain explicit LENS vocabulary properties because they describe domain validity, not PROV transaction time.
- Extraction state, adjudication state, subject, predicate, object, qualifiers and supersession references remain explicit LENS vocabulary properties.

The adapter does not infer truth, evidence sufficiency, currentness, priority, authorization or benchmark admission. It requires every referenced evidence locator to resolve in the supplied locator inventory.

## API

- `export_provenance_jsonld(records)`
- `export_assertion_ledger_jsonld(events, evidence_locators)`
- `jsonld_digest(document)`

Exports sort graph nodes by IRI, reject invalid provenance record digests, reject unresolved locator references and reject conflicting descriptions for the same resource. The JSON-LD document uses the PROV namespace and a versioned LENS vocabulary namespace. The repository's supported canonical JSON profile is used to compute a deterministic export digest; this digest is not a signature.

## Validation

Tests use synthetic fixtures and verify PROV-O type/relation mapping, stable export output, record digest rejection, locator closure and shared-source de-duplication. No production source ingestion or research experiment is performed.

## Conformance boundary

This is a bounded PROV-O-aligned JSON-LD mapping, not a claim of complete PROV-O conformance or a complete RDF implementation. It does not include RDF serialization formats, SHACL, ontology reasoning, SPARQL, or external validator certification. Those remain separate implementation and validation tasks.

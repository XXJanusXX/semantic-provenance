import pytest

from knowledge_graph_query import (
    RDFTriple,
    TriplePattern,
    jsonld_to_triples,
    query_triples,
)


def _document():
    return {
        "@context": {
            "prov": "http://www.w3.org/ns/prov#",
            "lens": "https://w3id.org/lens/vocab#",
            "id": "@id",
            "type": "@type",
            "wasDerivedFrom": {"@id": "prov:wasDerivedFrom", "@type": "@id"},
        },
        "@graph": [
            {
                "@id": "urn:lens:assertion:a1",
                "@type": ["prov:Entity"],
                "lens:predicate": {"@value": "has_status"},
                "lens:object": {"@value": "active"},
                "wasDerivedFrom": ["urn:lens:locator:l1"],
            },
            {
                "@id": "urn:lens:locator:l1",
                "@type": ["prov:Entity"],
                "lens:locatorId": {"@value": "l1"},
            },
        ],
    }


def test_jsonld_export_flattens_to_sorted_unique_triples():
    triples = jsonld_to_triples(_document())
    assert triples == tuple(sorted(set(triples)))
    assert RDFTriple(
        "urn:lens:assertion:a1",
        "http://www.w3.org/1999/02/22-rdf-syntax-ns#type",
        "http://www.w3.org/ns/prov#Entity",
        "iri",
    ) in triples
    assert RDFTriple(
        "urn:lens:assertion:a1",
        "http://www.w3.org/ns/prov#wasDerivedFrom",
        "urn:lens:locator:l1",
        "iri",
    ) in triples
    assert RDFTriple(
        "urn:lens:assertion:a1",
        "https://w3id.org/lens/vocab#object",
        "active",
        "literal",
    ) in triples


def test_query_matches_exact_and_wildcard_patterns_deterministically():
    pattern = TriplePattern(
        subject="urn:lens:assertion:a1",
        predicate="https://w3id.org/lens/vocab#predicate",
        object="has_status",
        object_kind="literal",
    )
    first = query_triples(_document(), [pattern])
    second = query_triples(_document(), [pattern])
    assert first == second
    assert first.total_matches == 1
    assert first.triples[0].object == "has_status"
    wildcard = query_triples(_document(), [TriplePattern(predicate=
        "https://w3id.org/lens/vocab#locatorId")])
    assert wildcard.total_matches == 1


def test_query_deduplicates_matches_and_reports_truncation():
    result = query_triples(
        _document(),
        [TriplePattern(), TriplePattern(subject="urn:lens:assertion:a1")],
        limit=2,
    )
    assert result.total_matches == len(jsonld_to_triples(_document()))
    assert len(result.triples) == 2
    assert result.truncated


def test_query_rejects_invalid_patterns_and_limits():
    with pytest.raises(ValueError, match="at least one"):
        query_triples(_document(), [])
    with pytest.raises(ValueError, match="positive integer"):
        query_triples(_document(), [TriplePattern()], limit=0)
    with pytest.raises(TypeError, match="TriplePattern"):
        query_triples(_document(), ["not-a-pattern"])


def test_adapter_rejects_unsupported_jsonld_shapes():
    with pytest.raises(ValueError, match="requires an object"):
        jsonld_to_triples({"@graph": []})
    malformed = {"@context": {}, "@graph": [{"@id": "x", "p": {"nested": []}}]}
    with pytest.raises(ValueError, match="unsupported JSON-LD object shape"):
        jsonld_to_triples(malformed)


def test_adapter_does_not_mutate_source_document():
    from copy import deepcopy

    document = _document()
    before = deepcopy(document)
    jsonld_to_triples(document)
    assert document == before

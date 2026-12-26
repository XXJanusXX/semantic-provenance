"""Bounded RDF triple and query adapter for LENS JSON-LD exports (KGE-07).

This module supports a deliberately small, deterministic interoperability
surface: flattening the repository's JSON-LD export profile into RDF-like
triples and matching triple patterns. It is not a general RDF parser,
SPARQL engine, ontology reasoner, or evidence-admission mechanism.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from provenance_interop import jsonld_digest


@dataclass(frozen=True, slots=True, order=True)
class RDFTriple:
    """One normalized subject-predicate-object statement."""

    subject: str
    predicate: str
    object: str
    object_kind: str = "iri"


@dataclass(frozen=True, slots=True)
class TriplePattern:
    """A bounded basic graph pattern; None denotes an unbound variable."""

    subject: str | None = None
    predicate: str | None = None
    object: str | None = None
    object_kind: str | None = None


@dataclass(frozen=True, slots=True)
class QueryResult:
    """Deterministically ordered matching triples and source document digest."""

    triples: tuple[RDFTriple, ...]
    source_digest: str
    total_matches: int
    truncated: bool


def _expand_term(term: str, context: Mapping[str, Any]) -> str:
    if term.startswith("@"):
        return term
    if ":" in term:
        prefix, suffix = term.split(":", 1)
        namespace = context.get(prefix)
        if isinstance(namespace, str):
            return namespace + suffix
    definition = context.get(term)
    if isinstance(definition, Mapping):
        identifier = definition.get("@id")
        if isinstance(identifier, str):
            return _expand_term(identifier, context)
    return definition if isinstance(definition, str) else term


def _object_value(value: Any, context: Mapping[str, Any], predicate: str) -> tuple[str, str]:
    if isinstance(value, Mapping):
        if "@id" in value and isinstance(value["@id"], str):
            return _expand_term(value["@id"], context), "iri"
        if "@value" in value:
            literal = value["@value"]
            if isinstance(literal, (dict, list)):
                raise ValueError("nested JSON literal values are outside the bounded RDF profile")
            return str(literal), "literal"
        raise ValueError("unsupported JSON-LD object shape")
    if isinstance(value, str):
        definition = context.get(predicate)
        if isinstance(definition, Mapping) and definition.get("@type") == "@id":
            return _expand_term(value, context), "iri"
        return value, "literal"
    if isinstance(value, (bool, int, float)):
        return str(value).lower() if isinstance(value, bool) else str(value), "literal"
    raise ValueError("unsupported JSON-LD object value")


def jsonld_to_triples(document: Mapping[str, Any]) -> tuple[RDFTriple, ...]:
    """Flatten the LENS JSON-LD export profile without inference or mutation."""
    if not isinstance(document, Mapping):
        raise TypeError("JSON-LD document must be a mapping")
    context = document.get("@context")
    graph = document.get("@graph")
    if not isinstance(context, Mapping) or not isinstance(graph, list):
        raise ValueError("document requires an object @context and array @graph")
    triples: set[RDFTriple] = set()
    for index, node in enumerate(graph):
        if not isinstance(node, Mapping) or not isinstance(node.get("@id"), str):
            raise ValueError(f"invalid graph node at index {index}")
        subject = _expand_term(node["@id"], context)
        for raw_predicate, raw_values in node.items():
            if raw_predicate == "@id":
                continue
            predicate = (
                "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
                if raw_predicate == "@type"
                else _expand_term(raw_predicate, context)
            )
            values = raw_values if isinstance(raw_values, list) else [raw_values]
            for raw_value in values:
                if raw_predicate == "@type":
                    if not isinstance(raw_value, str):
                        raise ValueError("@type values must be strings")
                    object_value, object_kind = _expand_term(raw_value, context), "iri"
                else:
                    object_value, object_kind = _object_value(raw_value, context, raw_predicate)
                triples.add(RDFTriple(subject, predicate, object_value, object_kind))
    return tuple(sorted(triples))


def query_triples(
    document: Mapping[str, Any],
    patterns: Sequence[TriplePattern],
    *,
    limit: int = 1000,
) -> QueryResult:
    """Evaluate a conjunctive set of exact/wildcard triple patterns.

    Each pattern is matched independently and results are deduplicated. This is
    intentionally not SPARQL joins; callers must not infer query completeness
    beyond this documented bounded operation.
    """
    if isinstance(patterns, (str, bytes)) or not isinstance(patterns, Sequence) or not patterns:
        raise ValueError("at least one TriplePattern is required")
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if any(not isinstance(item, TriplePattern) for item in patterns):
        raise TypeError("patterns must contain only TriplePattern values")
    triples = jsonld_to_triples(document)
    matches: set[RDFTriple] = set()
    for pattern in patterns:
        for triple in triples:
            if pattern.subject is not None and triple.subject != pattern.subject:
                continue
            if pattern.predicate is not None and triple.predicate != pattern.predicate:
                continue
            if pattern.object is not None and triple.object != pattern.object:
                continue
            if pattern.object_kind is not None and triple.object_kind != pattern.object_kind:
                continue
            matches.add(triple)
    ordered = tuple(sorted(matches))
    return QueryResult(
        triples=ordered[:limit],
        source_digest=jsonld_digest(document),
        total_matches=len(ordered),
        truncated=len(ordered) > limit,
    )


__all__ = [
    "QueryResult",
    "RDFTriple",
    "TriplePattern",
    "jsonld_to_triples",
    "query_triples",
]

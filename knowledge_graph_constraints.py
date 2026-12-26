"""Versioned, bounded ontology and graph-constraint validation for LENS.

This module validates graph structure against an explicit profile. It is not a
SHACL implementation or ontology reasoner and does not establish truth,
evidence sufficiency, authorization, adjudication, or research admission.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class NodeTypeConstraint:
    """Structural requirements for one declared node type."""

    type_id: str
    required_properties: tuple[str, ...] = ()
    allowed_properties: tuple[str, ...] | None = None


@dataclass(frozen=True, slots=True)
class EdgeConstraint:
    """Domain, range, cardinality and evidence-link rules for one predicate."""

    predicate: str
    source_types: tuple[str, ...]
    target_types: tuple[str, ...]
    min_count: int = 0
    max_count: int | None = None
    require_evidence: bool = False


@dataclass(frozen=True, slots=True)
class OntologyConstraintProfile:
    """Immutable, explicitly versioned subset of graph constraints."""

    profile_id: str
    schema_version: str
    node_types: tuple[NodeTypeConstraint, ...]
    edge_constraints: tuple[EdgeConstraint, ...]
    allow_unknown_node_types: bool = False
    allow_unknown_predicates: bool = False


@dataclass(frozen=True, slots=True)
class ConstraintViolation:
    code: str
    location: str
    message: str


@dataclass(frozen=True, slots=True)
class ConstraintValidationReport:
    profile_id: str
    schema_version: str
    violations: tuple[ConstraintViolation, ...]

    @property
    def conforms(self) -> bool:
        return not self.violations


def validate_constraint_profile(
    profile: OntologyConstraintProfile,
) -> tuple[str, ...]:
    """Return deterministic profile-definition errors."""
    errors: list[str] = []
    if not isinstance(profile.profile_id, str) or not profile.profile_id.strip():
        errors.append("PROFILE_ID_REQUIRED")
    if not isinstance(profile.schema_version, str) or not profile.schema_version.strip():
        errors.append("PROFILE_SCHEMA_VERSION_REQUIRED")
    node_ids = [item.type_id for item in profile.node_types]
    if any(not isinstance(value, str) or not value.strip() for value in node_ids):
        errors.append("NODE_TYPE_ID_REQUIRED")
    if len(node_ids) != len(set(node_ids)):
        errors.append("DUPLICATE_NODE_TYPE")
    predicate_ids = [item.predicate for item in profile.edge_constraints]
    if any(not isinstance(value, str) or not value.strip() for value in predicate_ids):
        errors.append("PREDICATE_REQUIRED")
    if len(predicate_ids) != len(set(predicate_ids)):
        errors.append("DUPLICATE_PREDICATE_CONSTRAINT")
    known_types = set(node_ids)
    for item in profile.node_types:
        if len(item.required_properties) != len(set(item.required_properties)):
            errors.append(f"DUPLICATE_REQUIRED_PROPERTY:{item.type_id}")
        if item.allowed_properties is not None:
            if len(item.allowed_properties) != len(set(item.allowed_properties)):
                errors.append(f"DUPLICATE_ALLOWED_PROPERTY:{item.type_id}")
            if not set(item.required_properties).issubset(item.allowed_properties):
                errors.append(f"REQUIRED_PROPERTY_NOT_ALLOWED:{item.type_id}")
    for item in profile.edge_constraints:
        if item.min_count < 0 or (
            item.max_count is not None and item.max_count < item.min_count
        ):
            errors.append(f"INVALID_CARDINALITY:{item.predicate}")
        if not item.source_types or not item.target_types:
            errors.append(f"EDGE_DOMAIN_AND_RANGE_REQUIRED:{item.predicate}")
        if not set(item.source_types).issubset(known_types):
            errors.append(f"UNKNOWN_SOURCE_TYPE:{item.predicate}")
        if not set(item.target_types).issubset(known_types):
            errors.append(f"UNKNOWN_TARGET_TYPE:{item.predicate}")
    return tuple(sorted(set(errors)))


def validate_knowledge_graph(
    graph: dict[str, Any],
    profile: OntologyConstraintProfile,
    *,
    evidence_locator_ids: tuple[str, ...] = (),
) -> ConstraintValidationReport:
    """Validate a graph without mutating it or assigning semantic truth.

    Expected graph shape:
      {"nodes": [{"node_id": str, "node_type": str, "properties": dict}],
       "edges": [{"edge_id": str, "source": str, "target": str,
                  "predicate": str, "evidence_locator_ids": [str, ...]}]}

    Cardinalities count outgoing edges for each (source node, predicate).
    Evidence requirements validate locator reference presence and closure only.
    """
    profile_errors = validate_constraint_profile(profile)
    violations = [
        ConstraintViolation("INVALID_PROFILE", "profile", error)
        for error in profile_errors
    ]
    if profile_errors:
        return ConstraintValidationReport(
            profile.profile_id, profile.schema_version, tuple(violations)
        )

    if not isinstance(graph, dict):
        violations.append(ConstraintViolation("INVALID_GRAPH", "graph", "graph must be an object"))
        return ConstraintValidationReport(
            profile.profile_id, profile.schema_version, tuple(violations)
        )
    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        violations.append(
            ConstraintViolation("INVALID_GRAPH_COLLECTIONS", "graph",
                                "nodes and edges must be arrays")
        )
        return ConstraintValidationReport(
            profile.profile_id, profile.schema_version, tuple(violations)
        )

    node_constraints = {item.type_id: item for item in profile.node_types}
    edge_constraints = {item.predicate: item for item in profile.edge_constraints}
    node_by_id: dict[str, dict[str, Any]] = {}
    for index, node in enumerate(nodes):
        location = f"nodes[{index}]"
        if not isinstance(node, dict):
            violations.append(ConstraintViolation("INVALID_NODE", location, "node must be an object"))
            continue
        node_id, node_type = node.get("node_id"), node.get("node_type")
        properties = node.get("properties", {})
        if not isinstance(node_id, str) or not node_id.strip():
            violations.append(ConstraintViolation("NODE_ID_REQUIRED", location, "node_id is required"))
        elif node_id in node_by_id:
            violations.append(ConstraintViolation("DUPLICATE_NODE_ID", location, node_id))
        else:
            node_by_id[node_id] = node
        if node_type is None or (isinstance(node_type, str) and not node_type.strip()):
            violations.append(ConstraintViolation("NODE_TYPE_REQUIRED", location, "node_type is required"))
        elif not isinstance(node_type, str):
            violations.append(ConstraintViolation("UNKNOWN_NODE_TYPE", location, str(node_type)))
        elif node_type not in node_constraints and not profile.allow_unknown_node_types:
            violations.append(ConstraintViolation("UNKNOWN_NODE_TYPE", location, node_type))
        constraint = node_constraints.get(node_type) if isinstance(node_type, str) else None
        if not isinstance(properties, dict):
            violations.append(ConstraintViolation("INVALID_NODE_PROPERTIES", location,
                                                  "properties must be an object"))
        elif constraint is not None:
            for name in constraint.required_properties:
                if name not in properties:
                    violations.append(ConstraintViolation(
                        "REQUIRED_PROPERTY_MISSING", f"{location}.{name}", name
                    ))
            if constraint.allowed_properties is not None:
                for name in sorted(set(properties) - set(constraint.allowed_properties)):
                    violations.append(ConstraintViolation(
                        "PROPERTY_NOT_ALLOWED", f"{location}.{name}", name
                    ))

    counts: Counter[tuple[str, str]] = Counter()
    seen_edge_ids: set[str] = set()
    available_locators = set(evidence_locator_ids)
    for index, edge in enumerate(edges):
        location = f"edges[{index}]"
        if not isinstance(edge, dict):
            violations.append(ConstraintViolation("INVALID_EDGE", location, "edge must be an object"))
            continue
        edge_id = edge.get("edge_id")
        source, target, predicate = edge.get("source"), edge.get("target"), edge.get("predicate")
        if not isinstance(edge_id, str) or not edge_id.strip():
            violations.append(ConstraintViolation("EDGE_ID_REQUIRED", location, "edge_id is required"))
        elif edge_id in seen_edge_ids:
            violations.append(ConstraintViolation("DUPLICATE_EDGE_ID", location, edge_id))
        else:
            seen_edge_ids.add(edge_id)
        source_exists = isinstance(source, str) and source in node_by_id
        target_exists = isinstance(target, str) and target in node_by_id
        if not source_exists:
            violations.append(ConstraintViolation("EDGE_SOURCE_UNRESOLVED", location, str(source)))
        if not target_exists:
            violations.append(ConstraintViolation("EDGE_TARGET_UNRESOLVED", location, str(target)))
        constraint = edge_constraints.get(predicate) if isinstance(predicate, str) else None
        if constraint is None:
            if not profile.allow_unknown_predicates:
                violations.append(ConstraintViolation(
                    "UNKNOWN_PREDICATE", location, str(predicate)
                ))
            continue
        if source_exists and node_by_id[source].get("node_type") not in constraint.source_types:
            violations.append(ConstraintViolation(
                "DOMAIN_VIOLATION", location, str(node_by_id[source].get("node_type"))
            ))
        if target_exists and node_by_id[target].get("node_type") not in constraint.target_types:
            violations.append(ConstraintViolation(
                "RANGE_VIOLATION", location, str(node_by_id[target].get("node_type"))
            ))
        if isinstance(source, str) and isinstance(predicate, str):
            counts[(source, predicate)] += 1
        if constraint.require_evidence:
            refs = edge.get("evidence_locator_ids")
            if not isinstance(refs, list) or not refs:
                violations.append(ConstraintViolation(
                    "EVIDENCE_LINK_REQUIRED", location, "at least one evidence locator is required"
                ))
            else:
                for locator_id in refs:
                    if not isinstance(locator_id, str) or locator_id not in available_locators:
                        violations.append(ConstraintViolation(
                            "EVIDENCE_LOCATOR_UNRESOLVED", location, str(locator_id)
                        ))

    for node_id in sorted(node_by_id):
        node_type = node_by_id[node_id].get("node_type")
        for constraint in profile.edge_constraints:
            if node_type not in constraint.source_types:
                continue
            count = counts[(node_id, constraint.predicate)]
            if count < constraint.min_count:
                violations.append(ConstraintViolation(
                    "MIN_CARDINALITY", f"nodes/{node_id}/{constraint.predicate}",
                    f"expected at least {constraint.min_count}, found {count}"
                ))
            if constraint.max_count is not None and count > constraint.max_count:
                violations.append(ConstraintViolation(
                    "MAX_CARDINALITY", f"nodes/{node_id}/{constraint.predicate}",
                    f"expected at most {constraint.max_count}, found {count}"
                ))

    ordered = tuple(sorted(
        set(violations), key=lambda item: (item.location, item.code, item.message)
    ))
    return ConstraintValidationReport(profile.profile_id, profile.schema_version, ordered)


__all__ = [
    "ConstraintValidationReport",
    "ConstraintViolation",
    "EdgeConstraint",
    "NodeTypeConstraint",
    "OntologyConstraintProfile",
    "validate_constraint_profile",
    "validate_knowledge_graph",
]

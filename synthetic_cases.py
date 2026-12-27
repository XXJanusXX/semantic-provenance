"""Deterministic synthetic semantic-loss boundary cases."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from semantic_reconciliation import SemanticChangeType


@dataclass(frozen=True, slots=True)
class SyntheticBoundaryCase:
    case_id: str
    category: SemanticChangeType
    source_record: dict[str, Any]
    target_record: dict[str, Any]


def _record(**collections: Any) -> dict[str, Any]:
    defaults = {
        "entities": [], "relations": [], "attributes": [], "constraints": [],
        "events": [], "temporal": [], "modality": [], "polarity": [], "quantities": [],
    }
    defaults.update(collections)
    return {"schema_version": "0.1.0", "record_id": "synthetic", **defaults}


def generate_synthetic_boundary_cases() -> tuple[SyntheticBoundaryCase, ...]:
    """Create labelled positive, negative and unit-conversion semantic boundaries."""
    entity = {"id": "e1", "type": "PERSON", "label": "Alice"}
    return (
        SyntheticBoundaryCase(
            "SYN-PRESERVED-001", SemanticChangeType.PRESERVED,
            _record(entities=[entity]), _record(entities=[entity]),
        ),
        SyntheticBoundaryCase(
            "SYN-OMITTED-001", SemanticChangeType.OMITTED,
            _record(entities=[entity]), _record(),
        ),
        SyntheticBoundaryCase(
            "SYN-INTRODUCED-001", SemanticChangeType.INTRODUCED,
            _record(), _record(entities=[entity]),
        ),
        SyntheticBoundaryCase(
            "SYN-SUBSTITUTED-001", SemanticChangeType.SUBSTITUTED,
            _record(entities=[entity]),
            _record(entities=[{"id": "e1", "type": "PERSON", "label": "Bob"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-POLARITY-001", SemanticChangeType.POLARITY_REVERSAL,
            _record(polarity=[{"id": "p1", "value": "POSITIVE"}]),
            _record(polarity=[{"id": "p1", "value": "NEGATIVE"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-RELATION-001", SemanticChangeType.RELATION_CHANGED,
            _record(entities=[{"id": "e1", "type": "PERSON", "label": "Alice"}, {"id": "e2", "type": "PERSON", "label": "Bob"}], relations=[{"id": "r1", "type": "OWNS", "subject_id": "e1", "object_id": "e2"}]),
            _record(entities=[{"id": "e1", "type": "PERSON", "label": "Alice"}, {"id": "e2", "type": "PERSON", "label": "Bob"}], relations=[{"id": "r1", "type": "KNOWS", "subject_id": "e1", "object_id": "e2"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-TEMPORAL-001", SemanticChangeType.TEMPORAL_SHIFT,
            _record(temporal=[{"id": "t1", "kind": "INSTANT", "value": "Monday"}]),
            _record(temporal=[{"id": "t1", "kind": "INSTANT", "value": "Tuesday"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-MODALITY-001", SemanticChangeType.MODALITY_CHANGED,
            _record(modality=[{"id": "m1", "kind": "POSSIBLE"}]),
            _record(modality=[{"id": "m1", "kind": "ASSERTED"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-UNIT-CONVERSION-001", SemanticChangeType.UNIT_CONVERSION,
            _record(quantities=[{"id": "q1", "value": 1000, "unit": "g", "dimension": "mass"}]),
            _record(quantities=[{"id": "q1", "value": 1, "unit": "kg", "dimension": "mass"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-UNIT-ERROR-001", SemanticChangeType.UNIT_ERROR,
            _record(quantities=[{"id": "q1", "value": 1000, "unit": "g", "dimension": "mass"}]),
            _record(quantities=[{"id": "q1", "value": 2, "unit": "kg", "dimension": "mass"}]),
        ),
        SyntheticBoundaryCase(
            "SYN-CONTRADICTION-001", SemanticChangeType.CONTRADICTION,
            _record(entities=[entity], constraints=[{"id": "c1", "subject_id": "e1", "operator": "GTE", "value": 18}]),
            _record(entities=[entity], constraints=[{"id": "c1", "subject_id": "e1", "operator": "LT", "value": 18}]),
        ),
    )


__all__ = ["SyntheticBoundaryCase", "generate_synthetic_boundary_cases"]

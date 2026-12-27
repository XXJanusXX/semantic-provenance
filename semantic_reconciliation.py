"""Deterministic semantic change taxonomy for structured representations.

This module classifies observable structural changes; it does not infer arbitrary
natural-language equivalence or claim that every contradiction is detectable.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from enum import StrEnum
from typing import Any


class SemanticChangeType(StrEnum):
    PRESERVED = "PRESERVED"
    OMITTED = "OMITTED"
    INTRODUCED = "INTRODUCED"
    SUBSTITUTED = "SUBSTITUTED"
    POLARITY_REVERSAL = "POLARITY_REVERSAL"
    RELATION_CHANGED = "RELATION_CHANGED"
    TEMPORAL_SHIFT = "TEMPORAL_SHIFT"
    UNIT_CONVERSION = "UNIT_CONVERSION"
    UNIT_ERROR = "UNIT_ERROR"
    MODALITY_CHANGED = "MODALITY_CHANGED"
    CONTRADICTION = "CONTRADICTION"


@dataclass(frozen=True, slots=True)
class SemanticChange:
    collection: str
    item_id: str
    change_type: SemanticChangeType
    source: Mapping[str, Any] | None
    target: Mapping[str, Any] | None
    rationale: str


@dataclass(frozen=True, slots=True)
class ReconciliationReport:
    changes: tuple[SemanticChange, ...]

    @property
    def changed(self) -> tuple[SemanticChange, ...]:
        return tuple(item for item in self.changes if item.change_type is not SemanticChangeType.PRESERVED)


_UNIT_FACTORS: dict[str, tuple[str, float]] = {
    "m": ("length", 1.0), "cm": ("length", 0.01), "mm": ("length", 0.001), "km": ("length", 1000.0),
    "s": ("time", 1.0), "ms": ("time", 0.001), "min": ("time", 60.0), "h": ("time", 3600.0),
    "g": ("mass", 0.001), "kg": ("mass", 1.0), "mg": ("mass", 0.000001),
}
_INVERSE_OPERATORS = {"EQ": "NE", "NE": "EQ", "LT": "GTE", "LTE": "GT", "GT": "LTE", "GTE": "LT", "IN": "NOT_IN", "NOT_IN": "IN"}


def _by_id(value: Any) -> dict[str, Mapping[str, Any]]:
    if value is None:
        return {}
    if not isinstance(value, list):
        raise ValueError("semantic collection must be an array")
    result: dict[str, Mapping[str, Any]] = {}
    for index, item in enumerate(value):
        if not isinstance(item, Mapping) or not isinstance(item.get("id"), str) or not item["id"].strip():
            raise ValueError(f"semantic collection item at index {index} requires a non-empty string ID")
        identifier = item["id"]
        if identifier in result:
            raise ValueError(f"duplicate semantic item ID in collection: {identifier}")
        result[identifier] = item
    return result


def _classify(collection: str, source: Mapping[str, Any], target: Mapping[str, Any]) -> tuple[SemanticChangeType, str]:
    if dict(source) == dict(target):
        return SemanticChangeType.PRESERVED, "Structured item is unchanged."
    if collection == "polarity" and {source.get("value"), target.get("value")} == {"POSITIVE", "NEGATIVE"}:
        return SemanticChangeType.POLARITY_REVERSAL, "Polarity changed between positive and negative."
    if collection == "relations":
        return SemanticChangeType.RELATION_CHANGED, "Relation type or endpoint structure changed."
    if collection == "temporal":
        return SemanticChangeType.TEMPORAL_SHIFT, "Temporal kind, value, timezone or relation changed."
    if collection == "modality":
        return SemanticChangeType.MODALITY_CHANGED, "Modality kind, strength or scope changed."
    if collection == "quantities" and source.get("unit") != target.get("unit"):
        source_unit, target_unit = source.get("unit"), target.get("unit")
        source_spec, target_spec = _UNIT_FACTORS.get(source_unit), _UNIT_FACTORS.get(target_unit)
        if source_spec and target_spec and source_spec[0] == target_spec[0] and source.get("dimension") == target.get("dimension"):
            try:
                source_value = Decimal(str(source["value"]))
                target_value = Decimal(str(target["value"]))
                source_factor = Decimal(str(source_spec[1]))
                target_factor = Decimal(str(target_spec[1]))
                if not source_value.is_finite() or not target_value.is_finite():
                    raise InvalidOperation
                equivalent = source_value * source_factor == target_value * target_factor
            except (KeyError, TypeError, ValueError, OverflowError, InvalidOperation):
                equivalent = False
            if equivalent:
                return SemanticChangeType.UNIT_CONVERSION, "Values are equivalent under the built-in unit conversion table."
        return SemanticChangeType.UNIT_ERROR, "Unit changed without a verified equivalent conversion."
    if collection == "constraints":
        same_subject_value = source.get("subject_id") == target.get("subject_id") and source.get("value") == target.get("value")
        if same_subject_value and _INVERSE_OPERATORS.get(source.get("operator")) == target.get("operator"):
            return SemanticChangeType.CONTRADICTION, "Constraint operator changed to its logical inverse."
    if collection == "entities":
        return SemanticChangeType.SUBSTITUTED, "Entity label or type changed for the same identifier."
    if collection == "attributes":
        return SemanticChangeType.SUBSTITUTED, "Attribute value or definition changed."
    return SemanticChangeType.SUBSTITUTED, "Structured semantic content changed."


def _index_record_collections(
    record: Mapping[str, Any], collections: tuple[str, ...]
) -> dict[str, dict[str, Mapping[str, Any]]]:
    """Index collections while enforcing record-wide semantic ID uniqueness."""
    indexed: dict[str, dict[str, Mapping[str, Any]]] = {}
    declared_ids: dict[str, str] = {}
    for collection in collections:
        items = _by_id(record.get(collection))
        for item_id in items:
            if item_id in declared_ids:
                raise ValueError(
                    f"duplicate semantic item ID across collections: {item_id!r} "
                    f"in {declared_ids[item_id]} and {collection}"
                )
            declared_ids[item_id] = collection
        indexed[collection] = items
    return indexed


def reconcile_semantic_records(source: Mapping[str, Any], target: Mapping[str, Any]) -> ReconciliationReport:
    """Compare corresponding identified items across the versioned semantic collections.

    Both records must use one globally unique identifier namespace, matching
    the cross-record validator's semantic-record integrity contract.
    """
    collections = ("entities", "relations", "attributes", "constraints", "events", "temporal", "modality", "polarity", "quantities")
    source_index = _index_record_collections(source, collections)
    target_index = _index_record_collections(target, collections)
    changes: list[SemanticChange] = []
    for collection in collections:
        left, right = source_index[collection], target_index[collection]
        for item_id in sorted(set(left) | set(right)):
            before, after = left.get(item_id), right.get(item_id)
            if before is None:
                kind, rationale = SemanticChangeType.INTRODUCED, "Item exists only in the transformed representation."
            elif after is None:
                kind, rationale = SemanticChangeType.OMITTED, "Source item is absent from the transformed representation."
            else:
                kind, rationale = _classify(collection, before, after)
            changes.append(SemanticChange(collection, item_id, kind, before, after, rationale))
    return ReconciliationReport(tuple(changes))


__all__ = ["ReconciliationReport", "SemanticChange", "SemanticChangeType", "reconcile_semantic_records"]

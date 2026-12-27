"""Structural and cross-record validation for LENS semantic representations."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class SemanticValidationIssue:
    """One deterministic semantic-record validation finding."""

    code: str
    location: str
    message: str


@dataclass(frozen=True, slots=True)
class SemanticValidationReport:
    """Validation result; valid is true only when no issues were found."""

    issues: tuple[SemanticValidationIssue, ...]

    @property
    def valid(self) -> bool:
        return not self.issues


_COLLECTIONS = (
    "entities",
    "relations",
    "attributes",
    "constraints",
    "events",
    "temporal",
    "modality",
    "polarity",
    "quantities",
)


def validate_semantic_record(record: Mapping[str, Any]) -> SemanticValidationReport:
    """Check globally unique IDs and all declared cross-record references.

    This validator assumes schema-level type/required-field validation is run
    separately. It nevertheless reports malformed collection members safely.
    """
    if not isinstance(record, Mapping):
        raise TypeError("semantic record must be a mapping")

    issues: list[SemanticValidationIssue] = []
    identifiers: dict[str, str] = {}
    members: dict[str, list[tuple[int, Mapping[str, Any]]]] = {}

    for collection in _COLLECTIONS:
        raw_items = record.get(collection, [])
        if not isinstance(raw_items, list):
            issues.append(
                SemanticValidationIssue(
                    "COLLECTION_TYPE_INVALID", collection, "Collection must be an array."
                )
            )
            members[collection] = []
            continue
        valid_items: list[tuple[int, Mapping[str, Any]]] = []
        for index, item in enumerate(raw_items):
            location = f"{collection}[{index}]"
            if not isinstance(item, Mapping):
                issues.append(
                    SemanticValidationIssue(
                        "MEMBER_TYPE_INVALID", location, "Collection member must be an object."
                    )
                )
                continue
            valid_items.append((index, item))
            identifier = item.get("id")
            if not isinstance(identifier, str) or not identifier.strip():
                issues.append(
                    SemanticValidationIssue(
                        "IDENTIFIER_MISSING", f"{location}.id", "A non-empty ID is required."
                    )
                )
                continue
            if identifier in identifiers:
                issues.append(
                    SemanticValidationIssue(
                        "IDENTIFIER_DUPLICATE",
                        f"{location}.id",
                        f"ID {identifier!r} already occurs at {identifiers[identifier]}.",
                    )
                )
            else:
                identifiers[identifier] = f"{location}.id"
        members[collection] = valid_items

    def require_reference(
        source_collection: str,
        source_index: int,
        field: str,
        target_collection: str,
    ) -> None:
        item = next(
            item for index, item in members[source_collection] if index == source_index
        )
        value = item.get(field)
        location = f"{source_collection}[{source_index}].{field}"
        if not isinstance(value, str) or not value:
            return
        target_ids = {
            target.get("id")
            for target in members[target_collection]
            if isinstance(target.get("id"), str)
        }
        if value not in target_ids:
            issues.append(
                SemanticValidationIssue(
                    "REFERENCE_UNRESOLVED",
                    location,
                    f"Reference {value!r} does not resolve to {target_collection}.",
                )
            )

    def require_reference_list(
        source_collection: str,
        source_index: int,
        field: str,
        target_collection: str,
    ) -> None:
        item = next(
            item for index, item in members[source_collection] if index == source_index
        )
        values = item.get(field, [])
        if not isinstance(values, list):
            issues.append(
                SemanticValidationIssue(
                    "REFERENCE_LIST_TYPE_INVALID",
                    f"{source_collection}[{source_index}].{field}",
                    "Reference field must be an array.",
                )
            )
            return
        for offset, value in enumerate(values):
            if not isinstance(value, str) or not value:
                continue
            target_ids = {
                target.get("id")
                for target in members[target_collection]
                if isinstance(target.get("id"), str)
            }
            if value not in target_ids:
                issues.append(
                    SemanticValidationIssue(
                        "REFERENCE_UNRESOLVED",
                        f"{source_collection}[{source_index}].{field}[{offset}]",
                        f"Reference {value!r} does not resolve to {target_collection}.",
                    )
                )

    for index, _ in members["relations"]:
        require_reference("relations", index, "subject_id", "entities")
        require_reference("relations", index, "object_id", "entities")
    for collection, field in (("attributes", "owner_id"), ("constraints", "subject_id")):
        for index, _ in members[collection]:
            require_reference(collection, index, field, "entities")
    for index, _ in members["events"]:
        require_reference_list("events", index, "participant_ids", "entities")
        require_reference_list("events", index, "time_ids", "temporal")
        require_reference("events", index, "polarity_id", "polarity")
        require_reference("events", index, "modality_id", "modality")

    return SemanticValidationReport(tuple(issues))


__all__ = [
    "SemanticValidationIssue",
    "SemanticValidationReport",
    "validate_semantic_record",
]

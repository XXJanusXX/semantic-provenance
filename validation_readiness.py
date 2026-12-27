"""Research-readiness contracts for independent annotation and data partitions.

These validators check record structure and partition separation only. They do
not recruit annotators, establish ethics approval, create ground truth, or
authorize pilot/confirmatory evaluation.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any


class AnnotationLabel(StrEnum):
    PRESERVED = "PRESERVED"
    OMISSION = "OMISSION"
    SUBSTITUTION = "SUBSTITUTION"
    POLARITY_REVERSAL = "POLARITY_REVERSAL"
    RELATION_CHANGE = "RELATION_CHANGE"
    TEMPORAL_SHIFT = "TEMPORAL_SHIFT"
    MODALITY_CHANGE = "MODALITY_CHANGE"
    QUANTITY_UNIT_ERROR = "QUANTITY_UNIT_ERROR"
    CONTRADICTION = "CONTRADICTION"
    INTRODUCED = "INTRODUCED"
    INDETERMINATE = "INDETERMINATE"
    NOT_APPLICABLE = "NOT_APPLICABLE"


@dataclass(frozen=True, slots=True)
class AnnotationRecord:
    case_id: str
    invariant_id: str
    annotator_id: str
    label: AnnotationLabel
    rationale: str
    evidence_refs: tuple[str, ...] = ()
    adjudicated: bool = False

    def __post_init__(self) -> None:
        for name, value in (
            ("case_id", self.case_id),
            ("invariant_id", self.invariant_id),
            ("annotator_id", self.annotator_id),
            ("rationale", self.rationale),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if not isinstance(self.label, AnnotationLabel):
            raise TypeError("label must be an AnnotationLabel")
        if not isinstance(self.adjudicated, bool):
            raise TypeError("adjudicated must be boolean")
        if any(not isinstance(ref, str) or not ref.strip() for ref in self.evidence_refs):
            raise ValueError("evidence references must be non-empty strings")


@dataclass(frozen=True, slots=True)
class Partition:
    name: str
    case_ids: tuple[str, ...]
    source_group_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PartitionValidation:
    valid: bool
    errors: tuple[str, ...]


def validate_independent_annotations(
    records: Iterable[AnnotationRecord],
    *,
    minimum_annotators_per_item: int = 2,
) -> tuple[str, ...]:
    """Check duplicate submissions and independent annotator coverage.

    Coverage is checked per (case_id, invariant_id). The caller must separately
    establish that annotators were genuinely independent and blinded.
    """
    if isinstance(minimum_annotators_per_item, bool) or minimum_annotators_per_item < 1:
        raise ValueError("minimum_annotators_per_item must be a positive integer")
    grouped: dict[tuple[str, str], set[str]] = {}
    seen: set[tuple[str, str, str]] = set()
    errors: list[str] = []
    for record in records:
        if not isinstance(record, AnnotationRecord):
            errors.append("all records must be AnnotationRecord instances")
            continue
        item = (record.case_id, record.invariant_id)
        submission = (*item, record.annotator_id)
        if submission in seen:
            errors.append(f"duplicate annotation submission: {submission}")
        seen.add(submission)
        grouped.setdefault(item, set()).add(record.annotator_id)
    for item, annotators in sorted(grouped.items()):
        if len(annotators) < minimum_annotators_per_item:
            errors.append(
                f"insufficient independent annotators for {item}: "
                f"{len(annotators)} < {minimum_annotators_per_item}"
            )
    return tuple(errors)


def validate_partitions(partitions: Iterable[Partition]) -> PartitionValidation:
    """Ensure case and source-group disjointness across named partitions."""
    items = list(partitions)
    errors: list[str] = []
    names = [item.name for item in items]
    if len(names) != len(set(names)):
        errors.append("partition names must be unique")
    case_owner: dict[str, str] = {}
    group_owner: dict[str, str] = {}
    for partition in items:
        if not partition.name.strip():
            errors.append("partition name must be non-empty")
        if len(partition.case_ids) != len(set(partition.case_ids)):
            errors.append(f"duplicate case IDs within partition {partition.name}")
        if len(partition.source_group_ids) != len(set(partition.source_group_ids)):
            errors.append(f"duplicate source-group IDs within partition {partition.name}")
        for case_id in partition.case_ids:
            if not isinstance(case_id, str) or not case_id.strip():
                errors.append(f"blank/invalid case ID in partition {partition.name}")
                continue
            if case_id in case_owner:
                errors.append(
                    f"case leakage: {case_id} appears in {case_owner[case_id]} and {partition.name}"
                )
            else:
                case_owner[case_id] = partition.name
        for group_id in partition.source_group_ids:
            if not isinstance(group_id, str) or not group_id.strip():
                errors.append(f"blank/invalid source-group ID in partition {partition.name}")
                continue
            if group_id in group_owner:
                errors.append(
                    f"source-group leakage: {group_id} appears in "
                    f"{group_owner[group_id]} and {partition.name}"
                )
            else:
                group_owner[group_id] = partition.name
    return PartitionValidation(not errors, tuple(errors))


def validate_partition_manifest(payload: Mapping[str, Any]) -> PartitionValidation:
    """Validate a JSON-like manifest without implying prospective holdout status."""
    if not isinstance(payload, Mapping):
        return PartitionValidation(False, ("manifest must be an object",))
    raw = payload.get("partitions")
    if not isinstance(raw, list):
        return PartitionValidation(False, ("partitions must be an array",))
    partitions: list[Partition] = []
    errors: list[str] = []
    for index, item in enumerate(raw):
        if not isinstance(item, Mapping):
            errors.append(f"partition at index {index} must be an object")
            continue
        name = item.get("name")
        cases = item.get("case_ids")
        groups = item.get("source_group_ids")
        if not isinstance(name, str) or not isinstance(cases, list) or not isinstance(groups, list):
            errors.append(f"partition at index {index} has invalid name/case_ids/source_group_ids")
            continue
        if not all(isinstance(value, str) for value in cases + groups):
            errors.append(f"partition at index {index} IDs must be strings")
            continue
        partitions.append(Partition(name, tuple(cases), tuple(groups)))
    checked = validate_partitions(partitions)
    return PartitionValidation(not (errors or checked.errors), tuple(errors) + checked.errors)


__all__ = [
    "AnnotationLabel", "AnnotationRecord", "Partition", "PartitionValidation",
    "validate_independent_annotations", "validate_partition_manifest", "validate_partitions",
]

"""Cross-record semantic representation validation and applicability evaluation."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from reconciliation_governance import (
    ApplicabilityRule,
    ApplicabilityStatus,
    decide_applicability,
)
from semantic_paths import SemanticPathError, resolve_semantic_path


class IssueSeverity(StrEnum):
    ERROR = "ERROR"
    WARNING = "WARNING"


@dataclass(frozen=True, slots=True)
class ValidationIssue:
    code: str
    path: str
    message: str
    severity: IssueSeverity = IssueSeverity.ERROR


@dataclass(frozen=True, slots=True)
class ValidationReport:
    issues: tuple[ValidationIssue, ...]

    @property
    def valid(self) -> bool:
        return not any(issue.severity is IssueSeverity.ERROR for issue in self.issues)

    @property
    def errors(self) -> tuple[ValidationIssue, ...]:
        return tuple(issue for issue in self.issues if issue.severity is IssueSeverity.ERROR)


@dataclass(frozen=True, slots=True)
class ApplicabilityResult:
    invariant_id: str
    status: ApplicabilityStatus
    rationale: str


_COLLECTIONS = (
    "entities", "relations", "attributes", "constraints", "events",
    "temporal", "modality", "polarity", "quantities",
)


def validate_semantic_record(record: Mapping[str, Any]) -> ValidationReport:
    """Validate identifiers and cross-record references beyond JSON Schema."""
    issues: list[ValidationIssue] = []
    if not isinstance(record, Mapping):
        return ValidationReport((ValidationIssue("RECORD_TYPE", "$", "record must be an object"),))
    if not isinstance(record.get("record_id"), str) or not record["record_id"].strip():
        issues.append(ValidationIssue("RECORD_ID", "$.record_id", "record_id must be non-empty"))

    collections: dict[str, list[Mapping[str, Any]]] = {}
    ids: dict[str, set[str]] = {}
    # IDs share one record-wide namespace across all semantic collections.
    seen_ids: dict[str, str] = {}
    for name in _COLLECTIONS:
        values = record.get(name)
        if not isinstance(values, list):
            issues.append(ValidationIssue("COLLECTION_TYPE", f"$.{name}", "collection must be an array"))
            collections[name] = []
            ids[name] = set()
            continue
        collections[name] = []
        seen: set[str] = set()
        for index, item in enumerate(values):
            path = f"$.{name}[{index}]"
            if not isinstance(item, Mapping):
                issues.append(ValidationIssue("ITEM_TYPE", path, "collection item must be an object"))
                continue
            collections[name].append(item)
            identifier = item.get("id")
            if not isinstance(identifier, str) or not identifier.strip():
                issues.append(ValidationIssue("IDENTIFIER", f"{path}.id", "id must be non-empty"))
                continue
            if identifier in seen_ids:
                issues.append(
                    ValidationIssue(
                        "DUPLICATE_ID",
                        f"{path}.id",
                        f"duplicate ID {identifier!r}; first declared at {seen_ids[identifier]}",
                    )
                )
            else:
                seen_ids[identifier] = f"{path}.id"
            seen.add(identifier)
        ids[name] = seen

    entity_ids = ids["entities"]
    event_ids = ids["events"]
    temporal_ids = ids["temporal"]
    polarity_ids = ids["polarity"]
    modality_ids = ids["modality"]

    def require_ref(value: Any, allowed: set[str], path: str, label: str) -> None:
        if not isinstance(value, str) or value not in allowed:
            issues.append(ValidationIssue("DANGLING_REFERENCE", path, f"{label} references an unknown ID"))

    for index, relation in enumerate(collections["relations"]):
        path = f"$.relations[{index}]"
        require_ref(relation.get("subject_id"), entity_ids, f"{path}.subject_id", "subject_id")
        require_ref(relation.get("object_id"), entity_ids, f"{path}.object_id", "object_id")

    for index, attribute in enumerate(collections["attributes"]):
        require_ref(attribute.get("owner_id"), entity_ids | event_ids, f"$.attributes[{index}].owner_id", "owner_id")

    for index, constraint in enumerate(collections["constraints"]):
        require_ref(constraint.get("subject_id"), entity_ids | event_ids, f"$.constraints[{index}].subject_id", "subject_id")

    for index, event in enumerate(collections["events"]):
        path = f"$.events[{index}]"
        for field in ("participant_ids", "time_ids"):
            refs = event.get(field, [])
            if not isinstance(refs, list):
                issues.append(ValidationIssue("REFERENCE_LIST_TYPE", f"{path}.{field}", "references must be an array"))
                continue
            allowed = entity_ids if field == "participant_ids" else temporal_ids
            for ref_index, ref in enumerate(refs):
                require_ref(ref, allowed, f"{path}.{field}[{ref_index}]", field)
        if "polarity_id" in event:
            require_ref(event["polarity_id"], polarity_ids, f"{path}.polarity_id", "polarity_id")
        if "modality_id" in event:
            require_ref(event["modality_id"], modality_ids, f"{path}.modality_id", "modality_id")

    for index, entity in enumerate(collections["entities"]):
        span = entity.get("source_span")
        if isinstance(span, Mapping) and all(isinstance(span.get(key, 0), int) and not isinstance(span.get(key, 0), bool) for key in ("start", "end")) and span.get("start", 0) > span.get("end", 0):
            issues.append(ValidationIssue("INVALID_SOURCE_SPAN", f"$.entities[{index}].source_span", "source span start must not exceed end"))

    return ValidationReport(tuple(issues))


def evaluate_applicability(
    invariant: Mapping[str, Any],
    semantic_record: Mapping[str, Any],
    *,
    context: Mapping[str, bool] | None = None,
    context_rationales: Mapping[str, str] | None = None,
) -> ApplicabilityResult:
    """Evaluate applicability; contextual outcomes require an adjudication rationale."""
    invariant_id = invariant.get("invariant_id")
    if not isinstance(invariant_id, str) or not invariant_id.strip():
        raise ValueError("invariant_id must be a non-empty string")
    rule_value = invariant.get("applicability")
    try:
        rule = ApplicabilityRule(rule_value)
    except (TypeError, ValueError) as exc:
        raise ValueError("applicability must be ALWAYS, WHEN_PRESENT or CONTEXTUAL") from exc

    if rule is ApplicabilityRule.ALWAYS:
        decision = decide_applicability(rule, source_present=True)
    elif rule is ApplicabilityRule.WHEN_PRESENT:
        path = invariant.get("semantic_path")
        if not isinstance(path, str):
            raise ValueError("semantic_path is required")
        try:
            result = resolve_semantic_path(semantic_record, path)
        except SemanticPathError as exc:
            raise ValueError(f"invalid semantic_path: {exc}") from exc
        decision = decide_applicability(rule, source_present=result.present)
    else:
        supplied = (context or {}).get(invariant_id)
        if supplied is not None and not isinstance(supplied, bool):
            raise ValueError("contextual applicability values must be booleans")
        rationale = (context_rationales or {}).get(invariant_id, "")
        if not isinstance(rationale, str):
            raise ValueError("contextual applicability rationale must be a string")
        # A contextual boolean without its adjudication rationale is not a
        # completed decision. Preserve UNKNOWN until both are supplied.
        if supplied is not None and not rationale.strip():
            decision = decide_applicability(rule, source_present=True)
            decision = ApplicabilityResult(
                invariant_id,
                decision.status,
                "Contextual value supplied without an adjudication rationale; decision remains UNKNOWN.",
            )
        else:
            decision = decide_applicability(
                rule,
                source_present=True,
                context_applicable=supplied,
                rationale=rationale,
            )
    return ApplicabilityResult(invariant_id, decision.status, decision.rationale)""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from reconciliation_governance import (
    ApplicabilityRule,
    ApplicabilityStatus,
    decide_applicability,
)
from semantic_paths import SemanticPathError, resolve_semantic_path


class IssueSeverity(StrEnum):
    ERROR = "ERROR"
    WARNING = "WARNING"


@dataclass(frozen=True, slots=True)
class ValidationIssue:
    code: str
    path: str
    message: str
    severity: IssueSeverity = IssueSeverity.ERROR


@dataclass(frozen=True, slots=True)
class ValidationReport:
    issues: tuple[ValidationIssue, ...]

    @property
    def valid(self) -> bool:
        return not any(issue.severity is IssueSeverity.ERROR for issue in self.issues)

    @property
    def errors(self) -> tuple[ValidationIssue, ...]:
        return tuple(issue for issue in self.issues if issue.severity is IssueSeverity.ERROR)


@dataclass(frozen=True, slots=True)
class ApplicabilityResult:
    invariant_id: str
    status: ApplicabilityStatus
    rationale: str


_COLLECTIONS = (
    "entities", "relations", "attributes", "constraints", "events",
    "temporal", "modality", "polarity", "quantities",
)


def validate_semantic_record(record: Mapping[str, Any]) -> ValidationReport:
    """Validate identifiers and cross-record references beyond JSON Schema."""
    issues: list[ValidationIssue] = []
    if not isinstance(record, Mapping):
        return ValidationReport((ValidationIssue("RECORD_TYPE", "$", "record must be an object"),))
    if not isinstance(record.get("record_id"), str) or not record["record_id"].strip():
        issues.append(ValidationIssue("RECORD_ID", "$.record_id", "record_id must be non-empty"))

    collections: dict[str, list[Mapping[str, Any]]] = {}
    ids: dict[str, set[str]] = {}
    # IDs share one record-wide namespace across all semantic collections.
    seen_ids: dict[str, str] = {}
    for name in _COLLECTIONS:
        values = record.get(name)
        if not isinstance(values, list):
            issues.append(ValidationIssue("COLLECTION_TYPE", f"$.{name}", "collection must be an array"))
            collections[name] = []
            ids[name] = set()
            continue
        collections[name] = []
        seen: set[str] = set()
        for index, item in enumerate(values):
            path = f"$.{name}[{index}]"
            if not isinstance(item, Mapping):
                issues.append(ValidationIssue("ITEM_TYPE", path, "collection item must be an object"))
                continue
            collections[name].append(item)
            identifier = item.get("id")
            if not isinstance(identifier, str) or not identifier.strip():
                issues.append(ValidationIssue("IDENTIFIER", f"{path}.id", "id must be non-empty"))
                continue
            if identifier in seen_ids:
                issues.append(
                    ValidationIssue(
                        "DUPLICATE_ID",
                        f"{path}.id",
                        f"duplicate ID {identifier!r}; first declared at {seen_ids[identifier]}",
                    )
                )
            else:
                seen_ids[identifier] = f"{path}.id"
            seen.add(identifier)
        ids[name] = seen

    entity_ids = ids["entities"]
    event_ids = ids["events"]
    temporal_ids = ids["temporal"]
    polarity_ids = ids["polarity"]
    modality_ids = ids["modality"]

    def require_ref(value: Any, allowed: set[str], path: str, label: str) -> None:
        if not isinstance(value, str) or value not in allowed:
            issues.append(ValidationIssue("DANGLING_REFERENCE", path, f"{label} references an unknown ID"))

    for index, relation in enumerate(collections["relations"]):
        path = f"$.relations[{index}]"
        require_ref(relation.get("subject_id"), entity_ids, f"{path}.subject_id", "subject_id")
        require_ref(relation.get("object_id"), entity_ids, f"{path}.object_id", "object_id")

    for index, attribute in enumerate(collections["attributes"]):
        require_ref(attribute.get("owner_id"), entity_ids | event_ids, f"$.attributes[{index}].owner_id", "owner_id")

    for index, constraint in enumerate(collections["constraints"]):
        require_ref(constraint.get("subject_id"), entity_ids | event_ids, f"$.constraints[{index}].subject_id", "subject_id")

    for index, event in enumerate(collections["events"]):
        path = f"$.events[{index}]"
        for field in ("participant_ids", "time_ids"):
            refs = event.get(field, [])
            if not isinstance(refs, list):
                issues.append(ValidationIssue("REFERENCE_LIST_TYPE", f"{path}.{field}", "references must be an array"))
                continue
            allowed = entity_ids if field == "participant_ids" else temporal_ids
            for ref_index, ref in enumerate(refs):
                require_ref(ref, allowed, f"{path}.{field}[{ref_index}]", field)
        if "polarity_id" in event:
            require_ref(event["polarity_id"], polarity_ids, f"{path}.polarity_id", "polarity_id")
        if "modality_id" in event:
            require_ref(event["modality_id"], modality_ids, f"{path}.modality_id", "modality_id")

    for index, entity in enumerate(collections["entities"]):
        span = entity.get("source_span")
        if isinstance(span, Mapping) and all(isinstance(span.get(key, 0), int) and not isinstance(span.get(key, 0), bool) for key in ("start", "end")) and span.get("start", 0) > span.get("end", 0):
            issues.append(ValidationIssue("INVALID_SOURCE_SPAN", f"$.entities[{index}].source_span", "source span start must not exceed end"))

    return ValidationReport(tuple(issues))


def evaluate_applicability(
    invariant: Mapping[str, Any],
    semantic_record: Mapping[str, Any],
    *,
    context: Mapping[str, bool] | None = None,
    context_rationales: Mapping[str, str] | None = None,
) -> ApplicabilityResult:
    """Evaluate applicability; contextual outcomes require an adjudication rationale."""
    invariant_id = invariant.get("invariant_id")
    if not isinstance(invariant_id, str) or not invariant_id.strip():
        raise ValueError("invariant_id must be a non-empty string")
    rule = invariant.get("applicability")
    if rule == "ALWAYS":
        return ApplicabilityResult(invariant_id, ApplicabilityStatus.APPLICABLE, "Registry rule is ALWAYS.")
    if rule == "WHEN_PRESENT":
        path = invariant.get("semantic_path")
        if not isinstance(path, str):
            raise ValueError("semantic_path is required")
        try:
            result = resolve_semantic_path(semantic_record, path)
        except SemanticPathError as exc:
            raise ValueError(f"invalid semantic_path: {exc}") from exc
        status = ApplicabilityStatus.APPLICABLE if result.present else ApplicabilityStatus.NOT_APPLICABLE
        return ApplicabilityResult(invariant_id, status, "Path is present." if result.present else "Path is absent.")
    if rule == "CONTEXTUAL":
        supplied = (context or {}).get(invariant_id)
        if supplied is None:
            return ApplicabilityResult(invariant_id, ApplicabilityStatus.UNKNOWN, "No contextual applicability decision was supplied.")
        if not isinstance(supplied, bool):
            raise ValueError("contextual applicability values must be booleans")
        status = ApplicabilityStatus.APPLICABLE if supplied else ApplicabilityStatus.NOT_APPLICABLE
        return ApplicabilityResult(invariant_id, status, "Context explicitly marks the invariant applicable." if supplied else "Context explicitly marks the invariant not applicable.")
    raise ValueError("applicability must be ALWAYS, WHEN_PRESENT or CONTEXTUAL")


__all__ = [
    "ApplicabilityResult", "ApplicabilityStatus", "IssueSeverity",
    "ValidationIssue", "ValidationReport", "evaluate_applicability",
    "validate_semantic_record",
]

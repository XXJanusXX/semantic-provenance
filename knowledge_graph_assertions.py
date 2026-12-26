"""Evidence-bearing semantic assertions and append-only bitemporal lifecycle events.

These contracts describe graph-layer claims and their provenance. They do not
establish scientific truth, evidence sufficiency, authorization, or admission
to a research dataset. Corrections append new records; prior records are never
rewritten or deleted.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from semantic_provenance import canonical_bytes, sha256_digest


class ExtractionState(StrEnum):
    COMPLETE = "COMPLETE"
    PARTIAL = "PARTIAL"
    FAILED = "FAILED"
    NOT_PERFORMED = "NOT_PERFORMED"


class AdjudicationState(StrEnum):
    UNREVIEWED = "UNREVIEWED"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    CONTESTED = "CONTESTED"
    DEFERRED = "DEFERRED"


class TemporalEventType(StrEnum):
    ASSERTED = "ASSERTED"
    CORRECTED = "CORRECTED"
    SUPERSEDED = "SUPERSEDED"
    RETRACTED = "RETRACTED"
    ADJUDICATED = "ADJUDICATED"


@dataclass(frozen=True, slots=True)
class EvidenceLocator:
    """Stable locator for the source material supporting or contextualising an assertion."""

    locator_id: str
    source_id: str
    locator_type: str
    uri: str
    fragment: str | None = None
    content_digest: str | None = None

    def __post_init__(self) -> None:
        for name in ("locator_id", "source_id", "locator_type", "uri"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty text")
        if self.fragment is not None and not isinstance(self.fragment, str):
            raise TypeError("fragment must be text or None")
        if self.content_digest is not None and (
            not isinstance(self.content_digest, str)
            or len(self.content_digest) != 64
            or any(c not in "0123456789abcdef" for c in self.content_digest)
        ):
            raise ValueError("content_digest must be a lowercase SHA-256 digest")


@dataclass(frozen=True, slots=True)
class SemanticAssertion:
    """Immutable-by-contract assertion with explicit extraction and review states."""

    assertion_id: str
    subject: Any
    predicate: str
    object: Any
    evidence_locator_ids: tuple[str, ...]
    extraction_state: ExtractionState
    adjudication_state: AdjudicationState
    extractor_id: str | None
    extractor_version: str | None
    qualifiers: Mapping[str, Any]
    created_at: str
    assertion_digest: str

    def payload(self) -> dict[str, Any]:
        return {
            "schema_version": "0.1.0",
            "subject": self.subject,
            "predicate": self.predicate,
            "object": self.object,
            "evidence_locator_ids": list(self.evidence_locator_ids),
            "extraction_state": self.extraction_state.value,
            "adjudication_state": self.adjudication_state.value,
            "extractor_id": self.extractor_id,
            "extractor_version": self.extractor_version,
            "qualifiers": dict(self.qualifiers),
            "created_at": self.created_at,
        }


def _utc(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be an ISO 8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field} must be an ISO 8601 timestamp") from exc
    if parsed.tzinfo is None:
        raise ValueError(f"{field} must include a timezone")
    return parsed.astimezone(UTC).isoformat().replace("+00:00", "Z")


def build_semantic_assertion(
    *,
    subject: Any,
    predicate: str,
    object: Any,
    evidence_locators: Sequence[EvidenceLocator],
    extraction_state: ExtractionState,
    adjudication_state: AdjudicationState = AdjudicationState.UNREVIEWED,
    extractor_id: str | None = None,
    extractor_version: str | None = None,
    qualifiers: Mapping[str, Any] | None = None,
    created_at: str,
) -> SemanticAssertion:
    """Build an assertion only when one or more explicit evidence locators exist."""
    if not isinstance(predicate, str) or not predicate.strip():
        raise ValueError("predicate must be non-empty text")
    if not isinstance(extraction_state, ExtractionState):
        raise TypeError("extraction_state must be an ExtractionState")
    if not isinstance(adjudication_state, AdjudicationState):
        raise TypeError("adjudication_state must be an AdjudicationState")
    if not isinstance(evidence_locators, Sequence) or isinstance(evidence_locators, (str, bytes)):
        raise TypeError("evidence_locators must be a sequence of EvidenceLocator values")
    locators = tuple(evidence_locators)
    if not locators:
        raise ValueError("at least one evidence locator is required")
    if any(not isinstance(item, EvidenceLocator) for item in locators):
        raise TypeError("every evidence locator must be an EvidenceLocator")
    ids = tuple(sorted(item.locator_id for item in locators))
    if len(ids) != len(set(ids)):
        raise ValueError("evidence locator IDs must be unique")
    for name, value in (("extractor_id", extractor_id), ("extractor_version", extractor_version)):
        if value is not None and (not isinstance(value, str) or not value.strip()):
            raise ValueError(f"{name} must be non-empty text or None")
    normalized_time = _utc(created_at, "created_at")
    qualifier_values = dict(qualifiers or {})
    payload = {
        "schema_version": "0.1.0",
        "subject": subject,
        "predicate": predicate,
        "object": object,
        "evidence_locator_ids": list(ids),
        "extraction_state": extraction_state.value,
        "adjudication_state": adjudication_state.value,
        "extractor_id": extractor_id,
        "extractor_version": extractor_version,
        "qualifiers": qualifier_values,
        "created_at": normalized_time,
    }
    digest = sha256_digest(payload)
    return SemanticAssertion(
        assertion_id=digest,
        subject=subject,
        predicate=predicate,
        object=object,
        evidence_locator_ids=ids,
        extraction_state=extraction_state,
        adjudication_state=adjudication_state,
        extractor_id=extractor_id,
        extractor_version=extractor_version,
        qualifiers=qualifier_values,
        created_at=normalized_time,
        assertion_digest=digest,
    )


def verify_semantic_assertion(
    assertion: SemanticAssertion,
    evidence_locators: Sequence[EvidenceLocator],
) -> tuple[str, ...]:
    """Verify the content address and locator closure without judging evidence quality."""
    errors: list[str] = []
    try:
        expected_time = _utc(assertion.created_at, "created_at")
        if expected_time != assertion.created_at:
            errors.append("NON_CANONICAL_ASSERTION_TIMESTAMP")
        expected = sha256_digest(assertion.payload())
        if expected != assertion.assertion_digest:
            errors.append("ASSERTION_DIGEST_MISMATCH")
        if assertion.assertion_id != assertion.assertion_digest:
            errors.append("ASSERTION_ID_MISMATCH")
    except (TypeError, ValueError, AttributeError) as exc:
        errors.append(f"INVALID_ASSERTION:{type(exc).__name__}")
    locator_ids = [item.locator_id for item in evidence_locators]
    if len(locator_ids) != len(set(locator_ids)):
        errors.append("DUPLICATE_EVIDENCE_LOCATOR_ID")
    if set(assertion.evidence_locator_ids) - set(locator_ids):
        errors.append("EVIDENCE_LOCATOR_NOT_RESOLVED")
    if set(locator_ids) - set(assertion.evidence_locator_ids):
        errors.append("UNREFERENCED_EVIDENCE_LOCATOR")
    return tuple(errors)


@dataclass(frozen=True, slots=True)
class TemporalAssertionEvent:
    """Append-only bitemporal event; valid time and recorded time are distinct."""

    event_id: str
    event_type: TemporalEventType
    assertion: SemanticAssertion
    valid_time_start: str
    valid_time_end: str | None
    recorded_at: str
    supersedes_assertion_id: str | None
    rationale: str
    event_digest: str

    def payload(self) -> dict[str, Any]:
        return {
            "schema_version": "0.1.0",
            "event_type": self.event_type.value,
            "assertion_id": self.assertion.assertion_id,
            "valid_time_start": self.valid_time_start,
            "valid_time_end": self.valid_time_end,
            "recorded_at": self.recorded_at,
            "supersedes_assertion_id": self.supersedes_assertion_id,
            "rationale": self.rationale,
        }


def build_temporal_assertion_event(
    *,
    event_type: TemporalEventType,
    assertion: SemanticAssertion,
    valid_time_start: str,
    valid_time_end: str | None,
    recorded_at: str,
    rationale: str,
    supersedes_assertion_id: str | None = None,
) -> TemporalAssertionEvent:
    """Create a bitemporal event; corrections and supersessions reference prior assertions."""
    if not isinstance(event_type, TemporalEventType):
        raise TypeError("event_type must be a TemporalEventType")
    if not isinstance(assertion, SemanticAssertion):
        raise TypeError("assertion must be a SemanticAssertion")
    start = _utc(valid_time_start, "valid_time_start")
    end = _utc(valid_time_end, "valid_time_end") if valid_time_end is not None else None
    recorded = _utc(recorded_at, "recorded_at")
    if end is not None and end <= start:
        raise ValueError("valid_time_end must be later than valid_time_start")
    if not isinstance(rationale, str) or not rationale.strip():
        raise ValueError("rationale must be non-empty text")
    requires_parent = event_type in {
        TemporalEventType.CORRECTED,
        TemporalEventType.SUPERSEDED,
        TemporalEventType.RETRACTED,
    }
    if requires_parent:
        if not isinstance(supersedes_assertion_id, str) or len(supersedes_assertion_id) != 64:
            raise ValueError(f"{event_type.value} requires a prior assertion digest")
    elif supersedes_assertion_id is not None:
        raise ValueError(f"{event_type.value} must not declare a superseded assertion")
    payload = {
        "schema_version": "0.1.0",
        "event_type": event_type.value,
        "assertion_id": assertion.assertion_id,
        "valid_time_start": start,
        "valid_time_end": end,
        "recorded_at": recorded,
        "supersedes_assertion_id": supersedes_assertion_id,
        "rationale": rationale,
    }
    digest = sha256_digest(payload)
    return TemporalAssertionEvent(
        event_id=digest,
        event_type=event_type,
        assertion=assertion,
        valid_time_start=start,
        valid_time_end=end,
        recorded_at=recorded,
        supersedes_assertion_id=supersedes_assertion_id,
        rationale=rationale,
        event_digest=digest,
    )


@dataclass(frozen=True, slots=True)
class TemporalLedgerVerification:
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


def append_temporal_event(
    ledger: Sequence[TemporalAssertionEvent],
    event: TemporalAssertionEvent,
) -> tuple[TemporalAssertionEvent, ...]:
    """Append without rewriting history; parent references must already be in the ledger."""
    existing = tuple(ledger)
    report = verify_temporal_ledger(existing)
    if not report.valid:
        raise ValueError(f"cannot append to invalid temporal ledger: {report.errors}")
    if event.event_id in {item.event_id for item in existing}:
        raise ValueError("duplicate temporal event ID")
    known_assertions = {item.assertion.assertion_id for item in existing}
    parent = event.supersedes_assertion_id
    if parent is not None and parent not in known_assertions:
        raise ValueError("superseded assertion must already exist in the ledger")
    if event.assertion.assertion_id in known_assertions:
        raise ValueError("an assertion may be introduced only once; append a new assertion for corrections")
    return (*existing, event)


def verify_temporal_ledger(
    ledger: Sequence[TemporalAssertionEvent],
) -> TemporalLedgerVerification:
    """Check event integrity and append-only reference ordering, not historical truth."""
    errors: list[str] = []
    event_ids: set[str] = set()
    assertion_ids: set[str] = set()
    for index, event in enumerate(ledger):
        if event.event_id in event_ids:
            errors.append(f"DUPLICATE_EVENT_ID:{event.event_id}")
        event_ids.add(event.event_id)
        if event.assertion.assertion_id in assertion_ids:
            errors.append(f"DUPLICATE_ASSERTION_EVENT:{event.assertion.assertion_id}")
        assertion_ids.add(event.assertion.assertion_id)
        if sha256_digest(event.payload()) != event.event_digest or event.event_id != event.event_digest:
            errors.append(f"EVENT_DIGEST_MISMATCH:{event.event_id}")
        parent = event.supersedes_assertion_id
        if parent is not None and parent not in assertion_ids - {event.assertion.assertion_id}:
            errors.append(f"UNKNOWN_OR_FORWARD_SUPERSESSION:{index}:{parent}")
        try:
            start = _utc(event.valid_time_start, "valid_time_start")
            recorded = _utc(event.recorded_at, "recorded_at")
            end = _utc(event.valid_time_end, "valid_time_end") if event.valid_time_end else None
            if start != event.valid_time_start or recorded != event.recorded_at:
                errors.append(f"NON_CANONICAL_EVENT_TIMESTAMP:{event.event_id}")
            if end is not None and (end != event.valid_time_end or end <= start):
                errors.append(f"INVALID_VALID_TIME_INTERVAL:{event.event_id}")
        except (TypeError, ValueError):
            errors.append(f"INVALID_EVENT_TIMESTAMP:{event.event_id}")
    return TemporalLedgerVerification(tuple(errors))


__all__ = [
    "AdjudicationState",
    "EvidenceLocator",
    "ExtractionState",
    "SemanticAssertion",
    "TemporalAssertionEvent",
    "TemporalEventType",
    "TemporalLedgerVerification",
    "append_temporal_event",
    "build_semantic_assertion",
    "build_temporal_assertion_event",
    "verify_semantic_assertion",
    "verify_temporal_ledger",
]

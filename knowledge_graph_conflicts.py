"""Conflict sets and append-only adjudication dispositions (KGE-06).

Competing assertions remain intact. A decision records a review disposition only;
it does not rewrite assertions, establish scientific truth, or admit evidence.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from semantic_provenance import sha256_digest


class ConflictClassification(StrEnum):
    DIRECT_CONTRADICTION = "DIRECT_CONTRADICTION"
    INCOMPATIBLE_VALUES = "INCOMPATIBLE_VALUES"
    TEMPORAL_OVERLAP = "TEMPORAL_OVERLAP"
    UNRESOLVED_IDENTITY = "UNRESOLVED_IDENTITY"
    SOURCE_DISAGREEMENT = "SOURCE_DISAGREEMENT"
    OTHER = "OTHER"


class AdjudicationDecision(StrEnum):
    RETAIN_BOTH = "RETAIN_BOTH"
    ACCEPT_ONE = "ACCEPT_ONE"
    REJECT_ONE = "REJECT_ONE"
    DEFER = "DEFER"
    ESCALATE = "ESCALATE"
    WITHDRAW_DECISION = "WITHDRAW_DECISION"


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


def _digest_id(value: str, field: str) -> None:
    if (
        not isinstance(value, str)
        or len(value) != 64
        or any(char not in "0123456789abcdef" for char in value)
    ):
        raise ValueError(f"{field} must be a lowercase SHA-256 identifier")


@dataclass(frozen=True, slots=True)
class ConflictSet:
    """Immutable grouping of competing assertion IDs; assertions are never copied or altered."""

    conflict_id: str
    assertion_ids: tuple[str, ...]
    classification: ConflictClassification
    rationale: str
    evidence_locator_ids: tuple[str, ...]
    created_at: str
    conflict_digest: str

    def payload(self) -> dict[str, Any]:
        return {
            "schema_version": "0.1.0",
            "assertion_ids": list(self.assertion_ids),
            "classification": self.classification.value,
            "rationale": self.rationale,
            "evidence_locator_ids": list(self.evidence_locator_ids),
            "created_at": self.created_at,
        }


def build_conflict_set(
    *,
    assertion_ids: Sequence[str],
    classification: ConflictClassification,
    rationale: str,
    evidence_locator_ids: Sequence[str],
    created_at: str,
) -> ConflictSet:
    """Build a conflict set from at least two competing, content-addressed assertions."""
    if not isinstance(classification, ConflictClassification):
        raise TypeError("classification must be a ConflictClassification")
    if not isinstance(rationale, str) or not rationale.strip():
        raise ValueError("rationale must be non-empty text")
    if isinstance(assertion_ids, (str, bytes)) or not isinstance(assertion_ids, Sequence):
        raise TypeError("assertion_ids must be a sequence")
    assertions = tuple(sorted(assertion_ids))
    if len(assertions) < 2:
        raise ValueError("a conflict set requires at least two assertions")
    for assertion_id in assertions:
        _digest_id(assertion_id, "assertion_id")
    if len(assertions) != len(set(assertions)):
        raise ValueError("assertion IDs must be unique within a conflict set")
    if isinstance(evidence_locator_ids, (str, bytes)) or not isinstance(
        evidence_locator_ids, Sequence
    ):
        raise TypeError("evidence_locator_ids must be a sequence")
    evidence = tuple(sorted(evidence_locator_ids))
    if not evidence or any(not isinstance(item, str) or not item.strip() for item in evidence):
        raise ValueError("at least one non-empty conflict evidence locator is required")
    if len(evidence) != len(set(evidence)):
        raise ValueError("evidence locator IDs must be unique")
    normalized = _utc(created_at, "created_at")
    payload = {
        "schema_version": "0.1.0",
        "assertion_ids": list(assertions),
        "classification": classification.value,
        "rationale": rationale,
        "evidence_locator_ids": list(evidence),
        "created_at": normalized,
    }
    digest = sha256_digest(payload)
    return ConflictSet(
        conflict_id=digest,
        assertion_ids=assertions,
        classification=classification,
        rationale=rationale,
        evidence_locator_ids=evidence,
        created_at=normalized,
        conflict_digest=digest,
    )


def verify_conflict_set(
    conflict: ConflictSet,
    known_assertion_ids: Sequence[str],
    known_evidence_locator_ids: Sequence[str],
) -> tuple[str, ...]:
    """Verify content integrity and caller-supplied assertion/evidence closure."""
    errors: list[str] = []
    try:
        if _utc(conflict.created_at, "created_at") != conflict.created_at:
            errors.append("NON_CANONICAL_CONFLICT_TIMESTAMP")
        if sha256_digest(conflict.payload()) != conflict.conflict_digest:
            errors.append("CONFLICT_DIGEST_MISMATCH")
        if conflict.conflict_id != conflict.conflict_digest:
            errors.append("CONFLICT_ID_MISMATCH")
    except (TypeError, ValueError, AttributeError):
        errors.append("INVALID_CONFLICT_SET")
    known_assertions = set(known_assertion_ids)
    if set(conflict.assertion_ids) - known_assertions:
        errors.append("ASSERTION_NOT_RESOLVED")
    known_evidence = set(known_evidence_locator_ids)
    if set(conflict.evidence_locator_ids) - known_evidence:
        errors.append("EVIDENCE_LOCATOR_NOT_RESOLVED")
    return tuple(errors)


@dataclass(frozen=True, slots=True)
class AdjudicationEvent:
    """Append-only review event scoped to one conflict set."""

    event_id: str
    conflict_id: str
    decision: AdjudicationDecision
    actor_id: str
    rationale: str
    recorded_at: str
    evidence_locator_ids: tuple[str, ...]
    prior_event_id: str | None
    event_digest: str

    def payload(self) -> dict[str, Any]:
        return {
            "schema_version": "0.1.0",
            "conflict_id": self.conflict_id,
            "decision": self.decision.value,
            "actor_id": self.actor_id,
            "rationale": self.rationale,
            "recorded_at": self.recorded_at,
            "evidence_locator_ids": list(self.evidence_locator_ids),
            "prior_event_id": self.prior_event_id,
        }


def build_adjudication_event(
    *,
    conflict_id: str,
    decision: AdjudicationDecision,
    actor_id: str,
    rationale: str,
    recorded_at: str,
    evidence_locator_ids: Sequence[str],
    prior_event_id: str | None = None,
) -> AdjudicationEvent:
    """Build a review disposition; the first event has no predecessor."""
    _digest_id(conflict_id, "conflict_id")
    if not isinstance(decision, AdjudicationDecision):
        raise TypeError("decision must be an AdjudicationDecision")
    for name, value in (("actor_id", actor_id), ("rationale", rationale)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be non-empty text")
    if isinstance(evidence_locator_ids, (str, bytes)) or not isinstance(
        evidence_locator_ids, Sequence
    ):
        raise TypeError("evidence_locator_ids must be a sequence")
    evidence = tuple(sorted(evidence_locator_ids))
    if not evidence or any(not isinstance(item, str) or not item.strip() for item in evidence):
        raise ValueError("at least one non-empty decision evidence locator is required")
    if len(evidence) != len(set(evidence)):
        raise ValueError("decision evidence locator IDs must be unique")
    if prior_event_id is not None:
        _digest_id(prior_event_id, "prior_event_id")
    recorded = _utc(recorded_at, "recorded_at")
    payload = {
        "schema_version": "0.1.0",
        "conflict_id": conflict_id,
        "decision": decision.value,
        "actor_id": actor_id,
        "rationale": rationale,
        "recorded_at": recorded,
        "evidence_locator_ids": list(evidence),
        "prior_event_id": prior_event_id,
    }
    digest = sha256_digest(payload)
    return AdjudicationEvent(
        event_id=digest,
        conflict_id=conflict_id,
        decision=decision,
        actor_id=actor_id,
        rationale=rationale,
        recorded_at=recorded,
        evidence_locator_ids=evidence,
        prior_event_id=prior_event_id,
        event_digest=digest,
    )


@dataclass(frozen=True, slots=True)
class AdjudicationLedgerVerification:
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


def verify_adjudication_ledger(
    ledger: Sequence[AdjudicationEvent],
    conflict_sets: Sequence[ConflictSet],
    known_assertion_ids: Sequence[str],
    known_evidence_locator_ids: Sequence[str],
) -> AdjudicationLedgerVerification:
    """Verify unique IDs, digest integrity, conflict/evidence closure and linear chronology."""
    errors: list[str] = []
    conflicts: dict[str, ConflictSet] = {}
    for conflict in conflict_sets:
        if conflict.conflict_id in conflicts:
            errors.append(f"DUPLICATE_CONFLICT_ID:{conflict.conflict_id}")
        conflicts[conflict.conflict_id] = conflict
        conflict_errors = verify_conflict_set(
            conflict, known_assertion_ids, known_evidence_locator_ids
        )
        errors.extend(f"INVALID_CONFLICT_SET:{conflict.conflict_id}:{item}" for item in conflict_errors)
    event_ids: set[str] = set()
    latest_by_conflict: dict[str, AdjudicationEvent] = {}
    for index, event in enumerate(ledger):
        if event.event_id in event_ids:
            errors.append(f"DUPLICATE_EVENT_ID:{event.event_id}")
        conflict = conflicts.get(event.conflict_id)
        if conflict is None:
            errors.append(f"UNKNOWN_CONFLICT_SET:{index}:{event.conflict_id}")
        if set(event.evidence_locator_ids) - set(known_evidence_locator_ids):
            errors.append(f"EVIDENCE_LOCATOR_NOT_RESOLVED:{index}")
        prior = latest_by_conflict.get(event.conflict_id)
        if prior is None:
            if event.prior_event_id is not None:
                errors.append(f"FIRST_EVENT_HAS_PRIOR:{index}")
        else:
            if event.prior_event_id != prior.event_id:
                errors.append(f"NON_LINEAR_OR_UNKNOWN_PRIOR_EVENT:{index}")
            if event.recorded_at <= prior.recorded_at:
                errors.append(f"NON_MONOTONIC_EVENT_CHRONOLOGY:{index}")
        try:
            if _utc(event.recorded_at, "recorded_at") != event.recorded_at:
                errors.append(f"NON_CANONICAL_EVENT_TIMESTAMP:{index}")
            if sha256_digest(event.payload()) != event.event_digest or event.event_id != event.event_digest:
                errors.append(f"EVENT_DIGEST_MISMATCH:{event.event_id}")
        except (TypeError, ValueError, AttributeError):
            errors.append(f"INVALID_EVENT:{index}")
        event_ids.add(event.event_id)
        latest_by_conflict[event.conflict_id] = event
    return AdjudicationLedgerVerification(tuple(errors))


def append_adjudication_event(
    ledger: Sequence[AdjudicationEvent],
    event: AdjudicationEvent,
    conflict_sets: Sequence[ConflictSet],
    known_assertion_ids: Sequence[str],
    known_evidence_locator_ids: Sequence[str],
) -> tuple[AdjudicationEvent, ...]:
    """Append an event only to a valid ledger and the latest event for its conflict."""
    existing = tuple(ledger)
    report = verify_adjudication_ledger(
        existing, conflict_sets, known_assertion_ids, known_evidence_locator_ids
    )
    if not report.valid:
        raise ValueError(f"cannot append to invalid adjudication ledger: {report.errors}")
    if event.event_id in {item.event_id for item in existing}:
        raise ValueError("duplicate adjudication event")
    if event.conflict_id not in {item.conflict_id for item in conflict_sets}:
        raise ValueError("conflict set must exist before adjudication")
    prior_events = [item for item in existing if item.conflict_id == event.conflict_id]
    expected_prior = prior_events[-1].event_id if prior_events else None
    if event.prior_event_id != expected_prior:
        raise ValueError("prior event must reference the latest event for this conflict set")
    if event.recorded_at <= (prior_events[-1].recorded_at if prior_events else ""):
        raise ValueError("adjudication event chronology must be strictly increasing")
    if set(event.evidence_locator_ids) - set(known_evidence_locator_ids):
        raise ValueError("decision evidence locator is not resolved")
    candidate = (*existing, event)
    candidate_report = verify_adjudication_ledger(
        candidate, conflict_sets, known_assertion_ids, known_evidence_locator_ids
    )
    if not candidate_report.valid:
        raise ValueError(f"adjudication event failed integrity validation: {candidate_report.errors}")
    return candidate


__all__ = [
    "AdjudicationDecision",
    "AdjudicationEvent",
    "AdjudicationLedgerVerification",
    "ConflictClassification",
    "ConflictSet",
    "append_adjudication_event",
    "build_adjudication_event",
    "build_conflict_set",
    "verify_adjudication_ledger",
    "verify_conflict_set",
]

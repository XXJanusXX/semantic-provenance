"""Reversible entity-resolution proposals and append-only decision history.

Mappings are proposals about identifier correspondence, not automatic entity merges.
Acceptance records a review decision only; it does not establish scientific identity,
truth, evidence sufficiency, or research admission.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from semantic_provenance import sha256_digest


class MappingState(StrEnum):
    CANDIDATE = "CANDIDATE"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    SUPERSEDED = "SUPERSEDED"
    REVOKED = "REVOKED"


@dataclass(frozen=True, slots=True)
class EntityMapping:
    mapping_id: str
    left_entity_id: str
    right_entity_id: str
    method: str
    method_version: str
    confidence: float | None
    rationale: str
    evidence_reference_ids: tuple[str, ...]
    created_at: str
    mapping_digest: str

    def payload(self) -> dict[str, Any]:
        return {
            "schema_version": "0.1.0",
            "left_entity_id": self.left_entity_id,
            "right_entity_id": self.right_entity_id,
            "method": self.method,
            "method_version": self.method_version,
            "confidence": self.confidence,
            "rationale": self.rationale,
            "evidence_reference_ids": list(self.evidence_reference_ids),
            "created_at": self.created_at,
        }


@dataclass(frozen=True, slots=True)
class MappingDecisionEvent:
    event_id: str
    mapping_id: str
    state: MappingState
    decided_by: str
    rationale: str
    recorded_at: str
    evidence_reference_ids: tuple[str, ...]
    prior_event_id: str | None
    event_digest: str

    def payload(self) -> dict[str, Any]:
        return {
            "schema_version": "0.1.0",
            "mapping_id": self.mapping_id,
            "state": self.state.value,
            "decided_by": self.decided_by,
            "rationale": self.rationale,
            "recorded_at": self.recorded_at,
            "evidence_reference_ids": list(self.evidence_reference_ids),
            "prior_event_id": self.prior_event_id,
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


def build_entity_mapping(
    *,
    left_entity_id: str,
    right_entity_id: str,
    method: str,
    method_version: str,
    rationale: str,
    evidence_reference_ids: Sequence[str],
    created_at: str,
    confidence: float | None = None,
) -> EntityMapping:
    """Build a proposed mapping; never merges or rewrites either entity."""
    for name, value in (
        ("left_entity_id", left_entity_id),
        ("right_entity_id", right_entity_id),
        ("method", method),
        ("method_version", method_version),
        ("rationale", rationale),
    ):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be non-empty text")
    if left_entity_id == right_entity_id:
        raise ValueError("mapping endpoints must be distinct")
    if confidence is not None and (
        isinstance(confidence, bool)
        or not isinstance(confidence, (int, float))
        or not 0.0 <= confidence <= 1.0
    ):
        raise ValueError("confidence must be between 0 and 1 or None")
    if not isinstance(evidence_reference_ids, Sequence) or isinstance(
        evidence_reference_ids, (str, bytes)
    ):
        raise TypeError("evidence_reference_ids must be a sequence of identifiers")
    refs = tuple(sorted(evidence_reference_ids))
    if not refs or any(not isinstance(item, str) or not item.strip() for item in refs):
        raise ValueError("at least one non-empty evidence reference is required")
    if len(refs) != len(set(refs)):
        raise ValueError("evidence reference IDs must be unique")
    normalized = _utc(created_at, "created_at")
    payload = {
        "schema_version": "0.1.0",
        "left_entity_id": left_entity_id,
        "right_entity_id": right_entity_id,
        "method": method,
        "method_version": method_version,
        "confidence": confidence,
        "rationale": rationale,
        "evidence_reference_ids": list(refs),
        "created_at": normalized,
    }
    digest = sha256_digest(payload)
    return EntityMapping(
        mapping_id=digest,
        left_entity_id=left_entity_id,
        right_entity_id=right_entity_id,
        method=method,
        method_version=method_version,
        confidence=confidence,
        rationale=rationale,
        evidence_reference_ids=refs,
        created_at=normalized,
        mapping_digest=digest,
    )


def verify_entity_mapping(
    mapping: EntityMapping, known_entity_ids: Sequence[str],
    known_evidence_reference_ids: Sequence[str],
) -> tuple[str, ...]:
    """Verify content address, endpoint existence and evidence-reference closure."""
    errors: list[str] = []
    try:
        if _utc(mapping.created_at, "created_at") != mapping.created_at:
            errors.append("NON_CANONICAL_MAPPING_TIMESTAMP")
        if sha256_digest(mapping.payload()) != mapping.mapping_digest:
            errors.append("MAPPING_DIGEST_MISMATCH")
        if mapping.mapping_id != mapping.mapping_digest:
            errors.append("MAPPING_ID_MISMATCH")
    except (TypeError, ValueError, AttributeError):
        errors.append("INVALID_MAPPING")
    known_entities = set(known_entity_ids)
    if mapping.left_entity_id not in known_entities:
        errors.append("LEFT_ENTITY_NOT_RESOLVED")
    if mapping.right_entity_id not in known_entities:
        errors.append("RIGHT_ENTITY_NOT_RESOLVED")
    known_refs = set(known_evidence_reference_ids)
    if set(mapping.evidence_reference_ids) - known_refs:
        errors.append("EVIDENCE_REFERENCE_NOT_RESOLVED")
    return tuple(errors)


def build_mapping_decision_event(
    *,
    mapping_id: str,
    state: MappingState,
    decided_by: str,
    rationale: str,
    recorded_at: str,
    evidence_reference_ids: Sequence[str],
    prior_event_id: str | None = None,
) -> MappingDecisionEvent:
    """Create an append-only decision event; state is a review disposition only."""
    if not isinstance(mapping_id, str) or len(mapping_id) != 64:
        raise ValueError("mapping_id must be a SHA-256 mapping identifier")
    if not isinstance(state, MappingState):
        raise TypeError("state must be a MappingState")
    for name, value in (("decided_by", decided_by), ("rationale", rationale)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be non-empty text")
    refs = tuple(sorted(evidence_reference_ids))
    if not refs or any(not isinstance(item, str) or not item.strip() for item in refs):
        raise ValueError("at least one non-empty decision evidence reference is required")
    if len(refs) != len(set(refs)):
        raise ValueError("decision evidence reference IDs must be unique")
    if prior_event_id is not None and (
        not isinstance(prior_event_id, str) or len(prior_event_id) != 64
    ):
        raise ValueError("prior_event_id must be a SHA-256 event identifier or None")
    if state is MappingState.CANDIDATE and prior_event_id is not None:
        raise ValueError("initial candidate event must not reference a prior event")
    if state is not MappingState.CANDIDATE and prior_event_id is None:
        raise ValueError("a decision or reversal event requires prior_event_id")
    recorded = _utc(recorded_at, "recorded_at")
    payload = {
        "schema_version": "0.1.0",
        "mapping_id": mapping_id,
        "state": state.value,
        "decided_by": decided_by,
        "rationale": rationale,
        "recorded_at": recorded,
        "evidence_reference_ids": list(refs),
        "prior_event_id": prior_event_id,
    }
    digest = sha256_digest(payload)
    return MappingDecisionEvent(
        event_id=digest, mapping_id=mapping_id, state=state, decided_by=decided_by,
        rationale=rationale, recorded_at=recorded, evidence_reference_ids=refs,
        prior_event_id=prior_event_id, event_digest=digest,
    )


@dataclass(frozen=True, slots=True)
class MappingLedgerVerification:
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


def append_mapping_event(
    ledger: Sequence[MappingDecisionEvent], event: MappingDecisionEvent,
) -> tuple[MappingDecisionEvent, ...]:
    """Append a decision while retaining all prior events unchanged."""
    report = verify_mapping_ledger(ledger)
    if not report.valid:
        raise ValueError(f"cannot append to invalid mapping ledger: {report.errors}")
    known = {item.event_id: item for item in ledger}
    if event.state is MappingState.CANDIDATE:
        if any(item.mapping_id == event.mapping_id for item in ledger):
            raise ValueError("mapping candidate may be introduced only once")
    if event.event_id in known:
        raise ValueError("duplicate mapping event")
    if event.state is not MappingState.CANDIDATE:
        prior = known.get(event.prior_event_id or "")
        if prior is None or prior.mapping_id != event.mapping_id:
            raise ValueError("prior decision event must exist for the same mapping")
        if prior.state in {MappingState.SUPERSEDED, MappingState.REVOKED}:
            raise ValueError("cannot decide from a closed mapping history")
        if not any(item.mapping_id == event.mapping_id for item in ledger):
            raise ValueError("mapping candidate must precede its decision")
    return (*ledger, event)


def verify_mapping_ledger(ledger: Sequence[MappingDecisionEvent]) -> MappingLedgerVerification:
    """Check event digests, unique IDs and backward-only same-mapping references."""
    errors: list[str] = []
    event_ids: set[str] = set()
    mapping_states: dict[str, MappingState] = {}
    for index, event in enumerate(ledger):
        if event.event_id in event_ids:
            errors.append(f"DUPLICATE_EVENT_ID:{event.event_id}")
        prior = event.prior_event_id
        if event.state is MappingState.CANDIDATE:
            if event.mapping_id in mapping_states or prior is not None:
                errors.append(f"INVALID_CANDIDATE_INTRODUCTION:{index}")
        else:
            if prior not in event_ids:
                errors.append(f"UNKNOWN_OR_FORWARD_PRIOR_EVENT:{index}")
            if mapping_states.get(event.mapping_id) is None:
                errors.append(f"DECISION_WITHOUT_CANDIDATE:{index}")
        if prior in event_ids:
            prior_event = next(item for item in ledger[:index] if item.event_id == prior)
            if prior_event.mapping_id != event.mapping_id:
                errors.append(f"PRIOR_EVENT_MAPPING_MISMATCH:{index}")
            if prior_event.state in {MappingState.SUPERSEDED, MappingState.REVOKED}:
                errors.append(f"DECISION_AFTER_CLOSED_HISTORY:{index}")
        if sha256_digest(event.payload()) != event.event_digest or event.event_id != event.event_digest:
            errors.append(f"EVENT_DIGEST_MISMATCH:{event.event_id}")
        event_ids.add(event.event_id)
        mapping_states[event.mapping_id] = event.state
    return MappingLedgerVerification(tuple(errors))


__all__ = [
    "EntityMapping", "MappingDecisionEvent", "MappingLedgerVerification", "MappingState",
    "append_mapping_event", "build_entity_mapping", "build_mapping_decision_event",
    "verify_entity_mapping", "verify_mapping_ledger",
]

"""Hash-linked semantic transformation provenance records."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Iterable

from .canonical import sha256_digest


@dataclass(frozen=True, slots=True)
class ProvenanceRecord:
    schema_version: str
    record_id: str
    activity: str
    input_digest: str
    output_digest: str
    previous_record_digest: str | None
    created_at: str
    agent: str
    metadata: dict[str, Any]
    record_digest: str

    def payload(self) -> dict[str, Any]:
        content = asdict(self)
        content.pop("record_digest")
        return content


def build_provenance_record(
    *,
    record_id: str,
    activity: str,
    input_value: Any,
    output_value: Any,
    agent: str,
    previous_record: ProvenanceRecord | None = None,
    metadata: dict[str, Any] | None = None,
    created_at: datetime | None = None,
) -> ProvenanceRecord:
    """Build a content-addressed record; supplied timestamps enable reproducible fixtures."""
    for label, value in (
        ("record_id", record_id),
        ("activity", activity),
        ("agent", agent),
    ):
        if not value.strip():
            raise ValueError(f"{label} must be non-empty")
    timestamp = created_at or datetime.now(timezone.utc)
    if timestamp.tzinfo is None:
        raise ValueError("created_at must be timezone-aware")
    payload = {
        "schema_version": "0.1.0",
        "record_id": record_id,
        "activity": activity,
        "input_digest": sha256_digest(input_value),
        "output_digest": sha256_digest(output_value),
        "previous_record_digest": (
            previous_record.record_digest if previous_record is not None else None
        ),
        "created_at": timestamp.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
        "agent": agent,
        "metadata": metadata or {},
    }
    return ProvenanceRecord(**payload, record_digest=sha256_digest(payload))


def verify_provenance_chain(records: Iterable[ProvenanceRecord]) -> list[str]:
    """Return chain-integrity errors in input order; empty means hashes/linkage agree."""
    chain = list(records)
    errors: list[str] = []
    if not chain:
        return ["CHAIN_EMPTY"]

    expected_previous: str | None = None
    seen_ids: set[str] = set()
    for record in chain:
        if record.record_id in seen_ids:
            errors.append(f"RECORD_ID_DUPLICATE:{record.record_id}")
        seen_ids.add(record.record_id)
        if record.previous_record_digest != expected_previous:
            errors.append(f"PREVIOUS_DIGEST_MISMATCH:{record.record_id}")
        if sha256_digest(record.payload()) != record.record_digest:
            errors.append(f"RECORD_DIGEST_MISMATCH:{record.record_id}")
        expected_previous = record.record_digest
    return errors

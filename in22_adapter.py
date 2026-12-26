"""Safe normalization contracts for AI4Bharat IN22-Gen and IN22-Conv records.

This adapter consumes records already acquired through an independently approved
process. It performs no network access, does not download gated datasets, does
not create semantic ground truth, and does not authorize benchmark execution.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from typing import Any


IN22_CITATION = (
    "Gala, J., Chitale, P. A., Raghavan, A. K., Gumma, V., Doddapaneni, S., et al. "
    "(2023). IndicTrans2: Towards High-Quality and Accessible Machine Translation "
    "Models for all 22 Scheduled Indian Languages. Transactions on Machine Learning "
    "Research. https://openreview.net/forum?id=vfT4YuzAYA"
)
SUPPORTED_DRAVIDIAN_CONFIGS = frozenset(
    {"kan_Knda", "mal_Mlym", "tam_Taml", "tel_Telu"}
)


class In22Dataset(StrEnum):
    GEN = "IN22-Gen"
    CONV = "IN22-Conv"


IN22_SOURCE_IDS = {
    In22Dataset.GEN: "AI4BHARAT_IN22_GEN",
    In22Dataset.CONV: "AI4BHARAT_IN22_CONV",
}


@dataclass(frozen=True, slots=True)
class In22Record:
    dataset: In22Dataset
    dataset_revision: str
    source_split: str
    language_config: str
    record_id: str
    leakage_group_id: str
    domain: str | None
    sentences: Mapping[str, str]
    context: str | None = None
    source: str | None = None
    source_url: str | None = None
    num_words: int | None = None
    bucket: str | None = None
    topic: str | None = None
    prompt: str | None = None
    scenario: str | None = None
    speaker: str | None = None
    turn: str | None = None

    def source_reference(self) -> dict[str, str]:
        """Return the exact source-register reference required by benchmark_contract."""
        return {
            "source_id": IN22_SOURCE_IDS[self.dataset],
            "record_id": self.record_id,
            "citation": IN22_CITATION,
        }


def _required_text(value: Any, label: str) -> str:
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError(f"{label} must be a non-empty string or integer")
    result = str(value).strip()
    if not result:
        raise ValueError(f"{label} must be a non-empty string or integer")
    return result


def _optional_text(value: Any, label: str) -> str | None:
    if value is None:
        return None
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError(f"{label} must be text, integer or null")
    result = str(value).strip()
    return result or None


def _language_codes(language_config: str) -> tuple[str, ...]:
    codes = tuple(part.strip() for part in language_config.split("-") if part.strip())
    if not codes:
        raise ValueError("language_config must contain at least one language code")
    if len(codes) != len(set(codes)):
        raise ValueError("language_config must not repeat language codes")
    return codes


def normalize_in22_record(
    row: Mapping[str, Any],
    *,
    dataset: In22Dataset | str,
    dataset_revision: str,
    source_split: str,
    language_config: str,
) -> In22Record:
    """Normalize one IN22 row without inventing labels or assigning experiment splits.

    For paired configurations, the adapter reads sentence_<language-code> fields.
    For a single-language configuration, it also accepts the dataset-card's
    single-language sentence field. The caller must retain the original row
    and its acquisition manifest separately.
    """
    try:
        dataset_kind = In22Dataset(dataset)
    except ValueError as exc:
        raise ValueError("dataset must be IN22-Gen or IN22-Conv") from exc
    if not isinstance(row, Mapping):
        raise TypeError("IN22 row must be a mapping")

    revision = _required_text(dataset_revision, "dataset_revision")
    source_split_value = _required_text(source_split, "source_split")
    config = _required_text(language_config, "language_config")
    language_codes = _language_codes(config)
    if not SUPPORTED_DRAVIDIAN_CONFIGS.intersection(language_codes):
        raise ValueError("language_config must include a supported Dravidian language")
    row_id = _required_text(row.get("id"), "id")

    sentences: dict[str, str] = {}
    for language in language_codes:
        value = row.get(f"sentence_{language}")
        if value is None and len(language_codes) == 1:
            value = row.get("sentence")
        text_value = _optional_text(value, f"sentence_{language}")
        if text_value is not None:
            sentences[language] = text_value
    if not sentences:
        raise ValueError("IN22 row contains no sentence field for the selected language_config")
    if len(language_codes) > 1 and set(sentences) != set(language_codes):
        missing = sorted(set(language_codes) - set(sentences))
        raise ValueError(f"paired IN22 row is missing sentence fields for: {missing}")

    domain = _optional_text(row.get("domain"), "domain")
    context = _optional_text(row.get("context"), "context")
    source = _optional_text(row.get("source"), "source")
    source_url = _optional_text(row.get("url"), "url")
    raw_num_words = row.get("num_words")
    if raw_num_words is not None and (not isinstance(raw_num_words, int) or isinstance(raw_num_words, bool) or raw_num_words < 0):
        raise ValueError("num_words must be a non-negative integer or null")
    bucket = _optional_text(row.get("bucket"), "bucket")

    if dataset_kind is In22Dataset.GEN:
        leakage_group = f"{dataset_kind.value}:{revision}:{row_id}"
        topic = prompt = scenario = speaker = turn = None
    else:
        doc_id = _required_text(row.get("doc_id"), "doc_id")
        sent_id = _required_text(row.get("sent_id"), "sent_id")
        leakage_group = f"{dataset_kind.value}:{revision}:{doc_id}"
        topic = _optional_text(row.get("topic"), "topic")
        prompt = _optional_text(row.get("prompt"), "prompt")
        scenario = _optional_text(row.get("scenario"), "scenario")
        speaker = _optional_text(row.get("speaker"), "speaker")
        turn = _optional_text(row.get("turn"), "turn")
        row_id = f"{doc_id}:{sent_id}:{row_id}"

    record_id = f"{dataset_kind.value}:{revision}:{config}:{source_split_value}:{row_id}"
    return In22Record(
        dataset=dataset_kind,
        dataset_revision=revision,
        source_split=source_split_value,
        language_config=config,
        record_id=record_id,
        leakage_group_id=leakage_group,
        domain=domain,
        sentences=dict(sorted(sentences.items())),
        context=context,
        source=source,
        source_url=source_url,
        num_words=raw_num_words,
        bucket=bucket,
        topic=topic,
        prompt=prompt,
        scenario=scenario,
        speaker=speaker,
        turn=turn,
    )


def normalize_in22_records(
    rows: Sequence[Mapping[str, Any]],
    *,
    dataset: In22Dataset | str,
    dataset_revision: str,
    source_split: str,
    language_config: str,
) -> tuple[In22Record, ...]:
    """Normalize a bounded in-memory sequence and reject duplicate source IDs."""
    records = tuple(
        normalize_in22_record(
            row,
            dataset=dataset,
            dataset_revision=dataset_revision,
            source_split=source_split,
            language_config=language_config,
        )
        for row in rows
    )
    ids = [record.record_id for record in records]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate IN22 record identifiers in supplied inventory")
    return tuple(sorted(records, key=lambda record: record.record_id))


def validate_in22_partition_assignments(
    records: Sequence[In22Record],
    assignments: Mapping[str, str],
) -> None:
    """Reject source/conversation leakage across DEVELOPMENT/VALIDATION/HELD_OUT."""
    if not isinstance(assignments, Mapping):
        raise TypeError("assignments must map record_id to partition")
    group_partitions: dict[str, set[str]] = {}
    known_ids = {record.record_id for record in records}
    if set(assignments) != known_ids:
        raise ValueError("partition assignments must cover every record exactly once")
    allowed = {"DEVELOPMENT", "VALIDATION", "HELD_OUT"}
    for record in records:
        partition = assignments[record.record_id]
        if partition not in allowed:
            raise ValueError(f"unsupported partition for {record.record_id}: {partition!r}")
        group_partitions.setdefault(record.leakage_group_id, set()).add(partition)
    leaked = sorted(group_id for group_id, values in group_partitions.items() if len(values) > 1)
    if leaked:
        raise ValueError(f"IN22 source groups leak across partitions: {leaked}")


__all__ = [
    "IN22_CITATION",
    "IN22_SOURCE_IDS",
    "SUPPORTED_DRAVIDIAN_CONFIGS",
    "In22Dataset",
    "In22Record",
    "normalize_in22_record",
    "normalize_in22_records",
    "validate_in22_partition_assignments",
]

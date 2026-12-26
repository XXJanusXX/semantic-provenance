from __future__ import annotations

import pytest

from in22_adapter import (
    IN22_CITATION,
    IN22_SOURCE_IDS,
    In22Dataset,
    normalize_in22_record,
    normalize_in22_records,
    validate_in22_partition_assignments,
)


def test_normalize_gen_paired_dravidian_record():
    record = normalize_in22_record(
        {
            "id": 17,
            "context": "Context before and after.",
            "source": "wikipedia",
            "url": "https://example.org/article",
            "domain": "culture",
            "num_words": 5,
            "bucket": "1 - 5",
            "sentence_eng_Latn": "The meeting was postponed.",
            "sentence_tam_Taml": "கூட்டம் ஒத்திவைக்கப்பட்டது.",
        },
        dataset=In22Dataset.GEN,
        dataset_revision="hf-revision-abc",
        source_split="gen",
        language_config="eng_Latn-tam_Taml",
    )
    assert record.dataset is In22Dataset.GEN
    assert record.sentences == {
        "eng_Latn": "The meeting was postponed.",
        "tam_Taml": "கூட்டம் ஒத்திவைக்கப்பட்டது.",
    }
    assert record.leakage_group_id.endswith(":17")
    assert record.source_url == "https://example.org/article"
    assert record.num_words == 5
    assert record.bucket == "1 - 5"
    assert record.source_reference() == {
        "source_id": IN22_SOURCE_IDS[In22Dataset.GEN],
        "record_id": record.record_id,
        "citation": IN22_CITATION,
    }


def test_normalize_conv_uses_doc_id_as_leakage_group():
    row = {
        "id": 5,
        "doc_id": 42,
        "sent_id": 2,
        "topic": "Travel",
        "domain": "tourism",
        "prompt": "A travel conversation",
        "scenario": "Planning a journey",
        "speaker": 1,
        "turn": 2,
        "sentence_eng_Latn": "The train leaves tomorrow.",
        "sentence_tel_Telu": "రైలు రేపు బయలుదేరుతుంది.",
    }
    record = normalize_in22_record(
        row,
        dataset="IN22-Conv",
        dataset_revision="hf-revision-abc",
        source_split="gen",
        language_config="eng_Latn-tel_Telu",
    )
    assert record.leakage_group_id.endswith(":42")
    assert record.topic == "Travel"
    assert record.turn == "2"
    assert record.source_reference()["source_id"] == IN22_SOURCE_IDS[In22Dataset.CONV]


def test_single_language_sentence_field_is_supported():
    record = normalize_in22_record(
        {"id": 1, "sentence": "தமிழ் வாக்கியம்", "domain": "news"},
        dataset="IN22-Gen",
        dataset_revision="rev1",
        source_split="gen",
        language_config="tam_Taml",
    )
    assert record.sentences == {"tam_Taml": "தமிழ் வாக்கியம்"}


def test_reject_missing_paired_language_field():
    with pytest.raises(ValueError, match="missing sentence fields"):
        normalize_in22_record(
            {"id": 1, "sentence_eng_Latn": "Only English"},
            dataset="IN22-Gen",
            dataset_revision="rev1",
            source_split="gen",
            language_config="eng_Latn-mal_Mlym",
        )


def test_reject_non_dravidian_only_configuration():
    with pytest.raises(ValueError, match="Dravidian"):
        normalize_in22_record(
            {"id": 1, "sentence": "English"},
            dataset="IN22-Gen",
            dataset_revision="rev1",
            source_split="gen",
            language_config="eng_Latn",
        )


def test_duplicate_record_ids_are_rejected():
    row = {"id": 1, "sentence": "தமிழ்", "domain": "news"}
    with pytest.raises(ValueError, match="duplicate IN22 record"):
        normalize_in22_records(
            [row, row],
            dataset="IN22-Gen",
            dataset_revision="rev1",
            source_split="gen",
            language_config="tam_Taml",
        )


def test_partition_validation_prevents_sentence_or_conversation_leakage():
    gen_rows = [
        {"id": 1, "sentence_eng_Latn": "A", "sentence_tam_Taml": "அ"},
        {"id": 2, "sentence_eng_Latn": "B", "sentence_tam_Taml": "ஆ"},
    ]
    gen = normalize_in22_records(
        gen_rows,
        dataset="IN22-Gen",
        dataset_revision="rev1",
        source_split="gen",
        language_config="eng_Latn-tam_Taml",
    )
    assignments = {
        gen[0].record_id: "DEVELOPMENT",
        gen[1].record_id: "HELD_OUT",
    }
    validate_in22_partition_assignments(gen, assignments)

    conv_rows = [
        {"id": 1, "doc_id": 7, "sent_id": 1, "sentence_eng_Latn": "A", "sentence_tam_Taml": "அ"},
        {"id": 2, "doc_id": 7, "sent_id": 2, "sentence_eng_Latn": "B", "sentence_tam_Taml": "ஆ"},
    ]
    conv = normalize_in22_records(
        conv_rows,
        dataset="IN22-Conv",
        dataset_revision="rev1",
        source_split="gen",
        language_config="eng_Latn-tam_Taml",
    )
    leaked = {
        conv[0].record_id: "DEVELOPMENT",
        conv[1].record_id: "HELD_OUT",
    }
    with pytest.raises(ValueError, match="leak across partitions"):
        validate_in22_partition_assignments(conv, leaked)

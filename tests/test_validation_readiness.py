from __future__ import annotations

import pytest

from validation_readiness import (
    AnnotationLabel, AnnotationRecord, Partition, validate_independent_annotations,
    validate_partition_manifest, validate_partitions,
)


def record(annotator: str, label=AnnotationLabel.PRESERVED):
    return AnnotationRecord("CASE-1", "INV-1", annotator, label, "Evidence reviewed.")


def test_annotation_codebook_labels_are_typed():
    assert AnnotationLabel.POLARITY_REVERSAL.value == "POLARITY_REVERSAL"
    with pytest.raises(TypeError, match="AnnotationLabel"):
        AnnotationRecord("C", "I", "A1", "PRESERVED", "rationale")


def test_independent_annotation_coverage_requires_two_annotators():
    assert validate_independent_annotations([record("A1")])
    assert validate_independent_annotations([record("A1"), record("A2")]) == ()


def test_duplicate_annotation_submission_is_rejected():
    errors = validate_independent_annotations([record("A1"), record("A1")])
    assert any("duplicate annotation" in error for error in errors)


def test_partition_case_ids_must_be_disjoint():
    result = validate_partitions([
        Partition("development", ("C1",), ("G1",)),
        Partition("held_out", ("C1",), ("G2",)),
    ])
    assert not result.valid
    assert any("case leakage" in error for error in result.errors)


def test_source_groups_must_not_cross_partitions():
    result = validate_partitions([
        Partition("development", ("C1",), ("SOURCE-1",)),
        Partition("validation", ("C2",), ("SOURCE-1",)),
    ])
    assert not result.valid
    assert any("source-group leakage" in error for error in result.errors)


def test_partition_manifest_accepts_disjoint_groups():
    result = validate_partition_manifest({
        "partitions": [
            {"name": "development", "case_ids": ["C1"], "source_group_ids": ["G1"]},
            {"name": "validation", "case_ids": ["C2"], "source_group_ids": ["G2"]},
            {"name": "held_out", "case_ids": ["C3"], "source_group_ids": ["G3"]},
        ]
    })
    assert result.valid


def test_partition_manifest_rejects_duplicate_cases_and_invalid_shapes():
    result = validate_partition_manifest({
        "partitions": [
            {"name": "development", "case_ids": ["C1", "C1"], "source_group_ids": ["G1"]},
            "invalid",
        ]
    })
    assert not result.valid


def test_minimum_annotator_count_must_be_positive_integer():
    with pytest.raises(ValueError):
        validate_independent_annotations([record("A1")], minimum_annotators_per_item=0)

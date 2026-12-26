from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, ValidationError

from semantic_extraction import (
    ExtractionStatus,
    SemanticField,
    StructuredRecordExtractor,
)
from semantic_provenance import (
    InvariantDefinition,
    InvariantObservation,
    InvariantStatus,
    evaluate_invariants,
)

ROOT = Path(__file__).resolve().parents[1]


def test_all_repository_schemas_are_valid_draft_2020_12():
    for schema_path in (ROOT / "schemas").glob("*.schema.json"):
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)


def test_semantic_representation_accepts_complete_structured_record():
    schema = json.loads(
        (ROOT / "schemas/semantic-representation.schema.json").read_text(encoding="utf-8")
    )
    record = {
        "schema_version": "0.1.0",
        "record_id": "CASE-001",
        "language": "en",
        "entities": [{"id": "E1", "type": "ACCOUNT", "label": "account"}],
        "relations": [{"id": "R1", "type": "OWNS", "subject_id": "E1", "object_id": "E2"}],
        "attributes": [{"id": "A1", "owner_id": "E1", "name": "status", "value": "active"}],
        "constraints": [{
            "id": "C1", "type": "POLICY", "subject_id": "E1", "operator": "EQ",
            "value": "active", "criticality": "REQUIRED"
        }],
        "events": [{
            "id": "EV1", "type": "UPDATE", "participant_ids": ["E1"],
            "time_ids": ["T1"], "polarity_id": "P1", "modality_id": "M1"
        }],
        "temporal": [{"id": "T1", "kind": "INSTANT", "value": "2026-01-01T00:00:00Z"}],
        "modality": [{"id": "M1", "kind": "ASSERTED"}],
        "polarity": [{"id": "P1", "value": "POSITIVE"}],
        "quantities": [{"id": "Q1", "value": 5, "unit": "items", "dimension": "count"}],
    }
    Draft202012Validator(schema).validate(record)


def test_semantic_representation_rejects_missing_semantic_dimensions():
    schema = json.loads(
        (ROOT / "schemas/semantic-representation.schema.json").read_text(encoding="utf-8")
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate({"schema_version": "0.1.0", "record_id": "CASE"})


def test_invariant_registry_requires_tolerance_for_numeric_comparator():
    schema = json.loads(
        (ROOT / "schemas/invariant-registry.schema.json").read_text(encoding="utf-8")
    )
    registry = {
        "registry_version": "0.1.0",
        "semantic_schema_version": "0.1.0",
        "invariants": [{
            "invariant_id": "QTY-01",
            "description": "Quantity is preserved",
            "semantic_path": "$.quantities",
            "category": "QUANTITY",
            "criticality": "REQUIRED",
            "comparator": "NUMERIC_TOLERANCE",
            "applicability": "ALWAYS",
        }],
    }
    errors = list(Draft202012Validator(schema).iter_errors(registry))
    assert any(error.validator == "required" for error in errors)


def test_invariant_registry_accepts_numeric_tolerance_with_explicit_value():
    schema = json.loads(
        (ROOT / "schemas/invariant-registry.schema.json").read_text(encoding="utf-8")
    )
    registry = {
        "registry_version": "0.1.0",
        "semantic_schema_version": "0.1.0",
        "invariants": [{
            "invariant_id": "QTY-01",
            "description": "Quantity is preserved",
            "semantic_path": "$.quantities",
            "category": "QUANTITY",
            "criticality": "REQUIRED",
            "comparator": "NUMERIC_TOLERANCE",
            "tolerance": 0.01,
            "applicability": "ALWAYS",
        }],
    }
    Draft202012Validator(schema).validate(registry)


def test_observation_rejects_untyped_status():
    with pytest.raises(TypeError, match="InvariantStatus"):
        InvariantObservation("INV-1", "PASS")  # type: ignore[arg-type]


def test_evaluator_reports_required_failures_separately_from_optional_failures():
    definitions = [
        InvariantDefinition("REQ", "Required field", "$.required", "REQUIRED"),
        InvariantDefinition("OPT", "Optional field", "$.optional", "OPTIONAL"),
    ]
    observations = [
        InvariantObservation("REQ", InvariantStatus.FAIL),
        InvariantObservation("OPT", InvariantStatus.FAIL),
    ]
    report = evaluate_invariants(definitions, observations)
    assert report.failed == 2
    assert report.critical_failed == 1
    assert report.has_material_failure
    assert report.has_critical_failure


def test_structured_adapter_reports_partial_extraction_without_claiming_failure():
    adapter = StructuredRecordExtractor()
    result = adapter.extract(
        {"entity": "account"},
        [
            SemanticField("ENTITY", "Entity", "$.entity"),
            SemanticField("TIME", "Time", "$.time"),
        ],
    )
    assert result.adapter_id == "structured-record-paths"
    assert result.status is ExtractionStatus.PARTIAL
    assert len(result.fields) == 2
    assert result.errors == ()


def test_structured_adapter_returns_failed_result_for_invalid_input():
    result = StructuredRecordExtractor().extract(
        "not-a-mapping",  # type: ignore[arg-type]
        [SemanticField("ENTITY", "Entity", "$.entity")],
    )
    assert result.status is ExtractionStatus.FAILED
    assert result.fields == ()
    assert result.errors

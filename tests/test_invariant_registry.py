from copy import deepcopy

import pytest

from invariant_registry import InvariantRegistryError, validate_invariant_registry


def _schema():
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "additionalProperties": False,
        "required": ["registry_version", "semantic_schema_version", "invariants"],
        "properties": {
            "registry_version": {"type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$"},
            "semantic_schema_version": {"const": "0.1.0"},
            "registry_id": {"type": "string", "minLength": 1},
            "invariants": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": [
                        "invariant_id", "description", "semantic_path", "category",
                        "criticality", "comparator", "applicability",
                    ],
                    "properties": {
                        "invariant_id": {"type": "string", "minLength": 1},
                        "description": {"type": "string", "minLength": 1},
                        "semantic_path": {"type": "string", "minLength": 1},
                        "category": {"enum": ["ENTITY", "RELATION", "ATTRIBUTE", "CONSTRAINT", "EVENT", "TEMPORAL", "MODALITY", "POLARITY", "QUANTITY", "OTHER"]},
                        "criticality": {"enum": ["REQUIRED", "OPTIONAL"]},
                        "comparator": {"enum": ["EXACT", "SET_EQUAL", "NUMERIC_TOLERANCE"]},
                        "tolerance": {"type": "number", "minimum": 0},
                        "applicability": {"enum": ["ALWAYS", "WHEN_PRESENT", "CONTEXTUAL"]},
                    },
                    "allOf": [
                        {
                            "if": {"properties": {"comparator": {"const": "NUMERIC_TOLERANCE"}}, "required": ["comparator"]},
                            "then": {"required": ["tolerance"]},
                        }
                    ],
                },
            },
        },
    }


def _registry():
    return {
        "registry_id": "synthetic-test-registry",
        "registry_version": "0.1.0",
        "semantic_schema_version": "0.1.0",
        "invariants": [
            {
                "invariant_id": "INV-ENTITY-LABEL",
                "description": "Preserve declared entity labels in this test fixture.",
                "semantic_path": "$.entities[0].label",
                "category": "ENTITY",
                "criticality": "REQUIRED",
                "comparator": "EXACT",
                "applicability": "ALWAYS",
            }
        ],
    }


def test_valid_registry_is_schema_checked_and_digest_bound():
    registry = _registry()
    report = validate_invariant_registry(registry, _schema())
    assert report.registry_id == "synthetic-test-registry"
    assert report.registry_version == "0.1.0"
    assert report.invariant_count == 1
    assert report.invariant_ids == ("INV-ENTITY-LABEL",)
    assert len(report.registry_digest) == 64
    assert report.registry_digest == validate_invariant_registry(registry, _schema()).registry_digest


def test_registry_rejects_duplicate_invariant_ids():
    registry = _registry()
    registry["invariants"].append(deepcopy(registry["invariants"][0]))
    with pytest.raises(InvariantRegistryError, match="duplicate invariant_id"):
        validate_invariant_registry(registry, _schema())


def test_registry_rejects_malformed_semantic_path():
    registry = _registry()
    registry["invariants"][0]["semantic_path"] = "$.entities[-1].label"
    with pytest.raises(InvariantRegistryError, match="semantic_path is invalid"):
        validate_invariant_registry(registry, _schema())


def test_registry_rejects_missing_tolerance_and_non_finite_tolerance():
    registry = _registry()
    registry["invariants"][0]["comparator"] = "NUMERIC_TOLERANCE"
    with pytest.raises(InvariantRegistryError, match="schema violation"):
        validate_invariant_registry(registry, _schema())
    registry["invariants"][0]["tolerance"] = float("nan")
    with pytest.raises(InvariantRegistryError):
        validate_invariant_registry(registry, _schema())


def test_registry_rejects_invalid_supplied_schema():
    with pytest.raises(InvariantRegistryError, match="schema is invalid"):
        validate_invariant_registry(_registry(), {"type": "not-a-schema-type"})

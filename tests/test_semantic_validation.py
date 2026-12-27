import pytest

from reconciliation_governance import ApplicabilityStatus as GovernanceApplicabilityStatus

from semantic_paths import (
    SemanticPathError,
    parse_semantic_path,
    resolve_semantic_path,
)
from semantic_validation import (
    ApplicabilityStatus,
    evaluate_applicability,
    validate_semantic_record,
)


def _record():
    return {
        "schema_version": "0.1.0",
        "record_id": "r1",
        "entities": [
            {
                "id": "e1",
                "type": "PERSON",
                "label": "A",
                "source_span": {"start": 1, "end": 2},
            }
        ],
        "relations": [
            {"id": "rel1", "type": "KNOWS", "subject_id": "e1", "object_id": "e1"}
        ],
        "attributes": [
            {"id": "a1", "owner_id": "e1", "name": "role", "value": "author"}
        ],
        "constraints": [
            {"id": "c1", "type": "LIMIT", "subject_id": "e1", "operator": "GTE", "value": 18}
        ],
        "events": [
            {
                "id": "ev1",
                "type": "MEETING",
                "participant_ids": ["e1"],
                "time_ids": ["t1"],
                "polarity_id": "p1",
                "modality_id": "m1",
            }
        ],
        "temporal": [{"id": "t1", "kind": "INSTANT", "value": "2026-01-01"}],
        "modality": [{"id": "m1", "kind": "ASSERTED"}],
        "polarity": [{"id": "p1", "value": "POSITIVE"}],
        "quantities": [{"id": "q1", "value": 2, "unit": "kg", "dimension": "mass"}],
    }


def test_parse_dotted_quoted_and_indexed_paths():
    assert parse_semantic_path("$.entities[0]['odd.key']") == ("entities", 0, "odd.key")
    assert parse_semantic_path('$["quoted"]') == ("quoted",)


def test_path_resolution_distinguishes_absent_from_null():
    record = {"a": {"b": None}, "items": [{"value": 3}]}
    assert resolve_semantic_path(record, "$.a.b").present
    assert resolve_semantic_path(record, "$.a.b").value is None
    assert not resolve_semantic_path(record, "$.missing").present
    assert resolve_semantic_path(record, "$.items[0].value").value == 3


def test_path_parser_rejects_malformed_paths():
    for path in ("", "a.b", "$.", "$.items[-1]", "$.items[0"):
        try:
            parse_semantic_path(path)
        except SemanticPathError:
            pass
        else:
            raise AssertionError(f"expected malformed path to fail: {path}")


def test_valid_cross_record_references_pass():
    assert validate_semantic_record(_record()).valid


def test_dangling_event_and_relation_references_fail():
    record = _record()
    record["relations"][0]["object_id"] = "missing"
    record["events"][0]["time_ids"] = ["missing-time"]
    report = validate_semantic_record(record)
    assert not report.valid
    assert {issue.code for issue in report.errors} == {"DANGLING_REFERENCE"}


def test_duplicate_identifiers_fail():
    record = _record()
    record["entities"].append(dict(record["entities"][0]))
    codes = {issue.code for issue in validate_semantic_record(record).errors}
    assert "DUPLICATE_ID" in codes


def test_invalid_source_span_fails():
    record = _record()
    record["entities"][0]["source_span"] = {"start": 9, "end": 2}
    codes = {issue.code for issue in validate_semantic_record(record).errors}
    assert "INVALID_SOURCE_SPAN" in codes


def test_when_present_applicability_handles_absence():
    invariant = {
        "invariant_id": "i1",
        "semantic_path": "$.entities[0].label",
        "applicability": "WHEN_PRESENT",
    }
    result = evaluate_applicability(invariant, _record())
    absent = evaluate_applicability(invariant, {"entities": []})
    assert result.status is ApplicabilityStatus.APPLICABLE
    assert absent.status is ApplicabilityStatus.NOT_APPLICABLE


def test_contextual_applicability_fails_closed_without_context():
    invariant = {
        "invariant_id": "i2",
        "semantic_path": "$.entities",
        "applicability": "CONTEXTUAL",
    }
    unknown = evaluate_applicability(invariant, _record())
    unresolved = evaluate_applicability(
        invariant, _record(), context={"i2": False}
    )
    adjudicated = evaluate_applicability(
        invariant,
        _record(),
        context={"i2": False},
        context_rationales={"i2": "The case evidence establishes that this invariant does not apply."},
    )
    assert unknown.status is ApplicabilityStatus.UNKNOWN
    assert unresolved.status is ApplicabilityStatus.UNKNOWN
    assert "without an adjudication rationale" in unresolved.rationale
    assert adjudicated.status is ApplicabilityStatus.NOT_APPLICABLE
    assert adjudicated.rationale.startswith("The case evidence")


def test_duplicate_identifiers_fail_across_semantic_collections():
    record = _record()
    record["relations"][0]["id"] = record["entities"][0]["id"]
    report = validate_semantic_record(record)
    duplicates = [issue for issue in report.errors if issue.code == "DUPLICATE_ID"]
    assert len(duplicates) == 1
    assert duplicates[0].path == "$.relations[0].id"
    assert "$.entities[0].id" in duplicates[0].message


def test_applicability_status_type_is_shared_with_governance_contract():
    assert ApplicabilityStatus is GovernanceApplicabilityStatus


def test_contextual_applicability_requires_rationale_for_boolean_decision():
    invariant = {
        "invariant_id": "i3",
        "applicability": "CONTEXTUAL",
    }
    result = evaluate_applicability(
        invariant,
        _record(),
        context={"i3": True},
        context_rationales={"i3": "The declared context condition is met."},
    )
    assert result.status is ApplicabilityStatus.APPLICABLE
    assert result.rationale == "The declared context condition is met."


def test_contextual_applicability_rejects_non_string_rationale():
    invariant = {"invariant_id": "i4", "applicability": "CONTEXTUAL"}
    with pytest.raises(ValueError, match="rationale must be a string"):
        evaluate_applicability(
            invariant,
            _record(),
            context={"i4": True},
            context_rationales={"i4": 1},  # type: ignore[dict-item]
        )

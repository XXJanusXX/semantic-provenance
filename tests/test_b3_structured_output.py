import json
from pathlib import Path

from b3_structured_output import B3StructuredOutputError, parse_b3_structured_output

import pytest


SCHEMA = json.loads(
    (Path(__file__).parents[1] / "schemas" / "semantic-representation.schema.json").read_text(
        encoding="utf-8"
    )
)


def _record():
    return {
        "schema_version": "0.1.0",
        "record_id": "case-001:target",
        "language": "en",
        "entities": [{"id": "e1", "type": "PERSON", "label": "Ada"}],
        "relations": [{"id": "r1", "type": "KNOWS", "subject_id": "e1", "object_id": "e1"}],
        "attributes": [],
        "constraints": [],
        "events": [],
        "temporal": [],
        "modality": [],
        "polarity": [],
        "quantities": [],
    }


def test_strict_parser_accepts_schema_valid_semantic_record():
    output = parse_b3_structured_output(
        json.dumps(_record()), schema=SCHEMA, expected_record_id="case-001:target"
    )
    assert output.record["record_id"] == "case-001:target"
    assert len(output.output_digest) == 64
    assert output.validation.valid


@pytest.mark.parametrize(
    "content",
    [
        "not json",
        json.dumps([_record()]),
        json.dumps(_record()) + "\nHere is the result.",
    ],
)
def test_strict_parser_rejects_non_object_or_non_strict_json(content):
    with pytest.raises(B3StructuredOutputError):
        parse_b3_structured_output(
            content, schema=SCHEMA, expected_record_id="case-001:target"
        )


def test_strict_parser_rejects_wrong_record_identity():
    with pytest.raises(B3StructuredOutputError, match="record_id"):
        parse_b3_structured_output(
            json.dumps(_record()), schema=SCHEMA, expected_record_id="different-case"
        )


def test_strict_parser_rejects_schema_additional_property():
    record = _record()
    record["invented_field"] = "must not be silently retained"
    with pytest.raises(B3StructuredOutputError, match="schema violation"):
        parse_b3_structured_output(
            json.dumps(record), schema=SCHEMA, expected_record_id="case-001:target"
        )


def test_strict_parser_rejects_dangling_semantic_reference():
    record = _record()
    record["relations"][0]["object_id"] = "missing"
    with pytest.raises(B3StructuredOutputError, match="cross-reference"):
        parse_b3_structured_output(
            json.dumps(record), schema=SCHEMA, expected_record_id="case-001:target"
        )

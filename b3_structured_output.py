"""Strict structured-output parsing for synthetic B3 development.

No repair, coercion, schema discovery, or research execution is performed.
The caller supplies the exact schema artifact to avoid implicit version selection.
"""
from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from semantic_provenance import sha256_digest
from semantic_validation import ValidationReport, validate_semantic_record


class B3StructuredOutputError(ValueError):
    """Raised when model output is not strict, schema-valid semantic JSON."""


@dataclass(frozen=True, slots=True)
class B3StructuredOutput:
    record: Mapping[str, Any]
    output_digest: str
    validation: ValidationReport


def parse_b3_structured_output(
    content: str,
    *,
    schema: Mapping[str, Any],
    expected_record_id: str,
) -> B3StructuredOutput:
    """Parse exactly one JSON object and validate it without silent repair."""
    if not isinstance(content, str) or not content.strip():
        raise B3StructuredOutputError("model content must be a non-empty string")
    if not isinstance(schema, Mapping):
        raise B3StructuredOutputError("semantic schema must be a JSON object")
    if not isinstance(expected_record_id, str) or not expected_record_id.strip():
        raise B3StructuredOutputError("expected_record_id must be non-empty")

    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        raise B3StructuredOutputError("supplied semantic schema is invalid") from exc

    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as exc:
        raise B3StructuredOutputError(
            f"model content is not strict JSON (line {exc.lineno}, column {exc.colno})"
        ) from exc
    if not isinstance(parsed, dict):
        raise B3StructuredOutputError("semantic output must be one JSON object")
    if parsed.get("record_id") != expected_record_id:
        raise B3StructuredOutputError("semantic output record_id does not match expected_record_id")

    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(parsed), key=lambda item: list(item.absolute_path))
    if errors:
        first = errors[0]
        raise B3StructuredOutputError(f"semantic schema violation: {first.message}")

    report = validate_semantic_record(parsed)
    if not report.valid:
        codes = sorted({issue.code for issue in report.errors})
        raise B3StructuredOutputError(
            f"semantic cross-reference validation failed: {', '.join(codes)}"
        )

    return B3StructuredOutput(
        record=parsed,
        output_digest=sha256_digest(parsed),
        validation=report,
    )


__all__ = ["B3StructuredOutput", "B3StructuredOutputError", "parse_b3_structured_output"]

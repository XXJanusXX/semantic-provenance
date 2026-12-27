"""Fail-closed validation and digesting for versioned semantic invariant registries.

This validates registry structure and path syntax only. It does not approve
invariant meaning, contextual applicability decisions, or research endpoints.
"""
from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from semantic_paths import SemanticPathError, parse_semantic_path
from semantic_provenance import sha256_digest


class InvariantRegistryError(ValueError):
    """Raised when an invariant registry is malformed or internally inconsistent."""


@dataclass(frozen=True, slots=True)
class InvariantRegistryReport:
    registry_id: str | None
    registry_version: str
    semantic_schema_version: str
    invariant_count: int
    registry_digest: str
    invariant_ids: tuple[str, ...]


def validate_invariant_registry(
    registry: Mapping[str, Any],
    schema: Mapping[str, Any],
) -> InvariantRegistryReport:
    """Validate a registry against its supplied Draft 2020-12 schema.

    The schema must be supplied by the caller so this function never silently
    selects a mutable or untracked repository file. The digest binds the exact
    parsed registry object under the project's constrained canonical JSON profile.
    """
    if not isinstance(registry, Mapping):
        raise InvariantRegistryError("registry must be a JSON object")
    if not isinstance(schema, Mapping):
        raise InvariantRegistryError("registry schema must be a JSON object")
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        raise InvariantRegistryError("supplied registry schema is invalid") from exc

    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(registry), key=lambda item: list(item.absolute_path))
    if errors:
        first = errors[0]
        location = "$" + "".join(
            f"[{part}]" if isinstance(part, int) else f".{part}"
            for part in first.absolute_path
        )
        raise InvariantRegistryError(f"registry schema violation at {location}: {first.message}")

    invariants = registry.get("invariants")
    if not isinstance(invariants, list):
        raise InvariantRegistryError("invariants must be an array")
    identifiers: list[str] = []
    seen: set[str] = set()
    for index, invariant in enumerate(invariants):
        if not isinstance(invariant, Mapping):
            raise InvariantRegistryError(f"invariants[{index}] must be an object")
        identifier = invariant.get("invariant_id")
        if not isinstance(identifier, str) or not identifier.strip():
            raise InvariantRegistryError(f"invariants[{index}].invariant_id must be non-empty")
        if identifier in seen:
            raise InvariantRegistryError(f"duplicate invariant_id: {identifier}")
        seen.add(identifier)
        identifiers.append(identifier)

        path = invariant.get("semantic_path")
        try:
            parse_semantic_path(path)
        except SemanticPathError as exc:
            raise InvariantRegistryError(
                f"invariants[{index}].semantic_path is invalid: {exc}"
            ) from exc

        if invariant.get("comparator") == "NUMERIC_TOLERANCE":
            tolerance = invariant.get("tolerance")
            if (
                isinstance(tolerance, bool)
                or not isinstance(tolerance, (int, float))
                or not math.isfinite(tolerance)
                or tolerance < 0
            ):
                raise InvariantRegistryError(
                    f"invariants[{index}].tolerance must be finite and non-negative"
                )

    registry_id = registry.get("registry_id")
    return InvariantRegistryReport(
        registry_id=registry_id if isinstance(registry_id, str) else None,
        registry_version=registry["registry_version"],
        semantic_schema_version=registry["semantic_schema_version"],
        invariant_count=len(invariants),
        registry_digest=sha256_digest(dict(registry)),
        invariant_ids=tuple(identifiers),
    )


__all__ = [
    "InvariantRegistryError",
    "InvariantRegistryReport",
    "validate_invariant_registry",
]

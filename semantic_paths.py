"""Typed, fail-closed semantic path parsing and resolution."""
from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


class SemanticPathError(ValueError):
    """Raised when a semantic path is malformed or unsupported."""


@dataclass(frozen=True, slots=True)
class PathResolution:
    present: bool
    value: Any = None
    segments: tuple[str | int, ...] = ()


def parse_semantic_path(path: str) -> tuple[str | int, ...]:
    """Parse '$', dotted properties, quoted bracket properties and array indices."""
    if not isinstance(path, str) or not path.startswith("$"):
        raise SemanticPathError("semantic path must start with '$'")
    if path == "$":
        return ()
    segments: list[str | int] = []
    i = 1
    while i < len(path):
        if path[i] == ".":
            i += 1
            match = re.match(r"[A-Za-z_][A-Za-z0-9_-]*", path[i:])
            if not match:
                raise SemanticPathError(f"invalid property segment at offset {i}")
            segments.append(match.group(0))
            i += len(match.group(0))
            continue
        if path[i] == "[":
            i += 1
            if i >= len(path):
                raise SemanticPathError("unterminated bracket segment")
            if path[i] in ("'", '"'):
                quote = path[i]
                start = i
                i += 1
                escaped = False
                while i < len(path):
                    char = path[i]
                    if char == quote and not escaped:
                        break
                    if char == "\\" and not escaped:
                        escaped = True
                    else:
                        escaped = False
                    i += 1
                if i >= len(path):
                    raise SemanticPathError("unterminated quoted property")
                literal = path[start : i + 1]
                try:
                    value = json.loads(literal) if quote == '"' else bytes(
                        literal[1:-1], "utf-8"
                    ).decode("unicode_escape")
                except (ValueError, UnicodeDecodeError) as exc:
                    raise SemanticPathError("invalid quoted property") from exc
                if not isinstance(value, str):
                    raise SemanticPathError("bracket property must be a string")
                segments.append(value)
                i += 1
            else:
                match = re.match(r"(0|[1-9][0-9]*)", path[i:])
                if not match:
                    raise SemanticPathError("array index must be a non-negative integer")
                segments.append(int(match.group(0)))
                i += len(match.group(0))
            if i >= len(path) or path[i] != "]":
                raise SemanticPathError("expected closing bracket")
            i += 1
            continue
        raise SemanticPathError(f"unexpected character at offset {i}")
    return tuple(segments)


def resolve_semantic_path(payload: Any, path: str) -> PathResolution:
    """Resolve a path without conflating an absent value with explicit JSON null."""
    segments = parse_semantic_path(path)
    current = payload
    for segment in segments:
        if isinstance(segment, str):
            if not isinstance(current, Mapping) or segment not in current:
                return PathResolution(False, None, segments)
            current = current[segment]
        else:
            if not isinstance(current, list) or segment >= len(current):
                return PathResolution(False, None, segments)
            current = current[segment]
    return PathResolution(True, current, segments)


__all__ = ["PathResolution", "SemanticPathError", "parse_semantic_path", "resolve_semantic_path"]

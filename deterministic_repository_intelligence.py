"""Deterministic repository artifact inventory (KGE-11).

The index consumes caller-supplied metadata; it does not crawl repositories,
fetch files, infer scientific meaning, or determine evidence admission.
"""
from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from typing import Any

from semantic_provenance import sha256_digest


_DIGEST = re.compile(r"[0-9a-f]{64}\Z")


@dataclass(frozen=True, slots=True)
class RepositoryArtifact:
    """Metadata for one explicitly supplied repository artifact."""

    path: str
    content_digest: str
    size_bytes: int
    artifact_type: str
    declared_dependencies: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.path, str) or not self.path.strip():
            raise ValueError("artifact path must be non-empty text")
        normalized = self.path.replace("\\", "/")
        if normalized.startswith("/") or any(part in {"", ".", ".."} for part in normalized.split("/")):
            raise ValueError("artifact path must be a normalized relative path")
        if not isinstance(self.content_digest, str) or not _DIGEST.fullmatch(
            self.content_digest
        ):
            raise ValueError("content_digest must be a lowercase SHA-256 digest")
        if isinstance(self.size_bytes, bool) or not isinstance(self.size_bytes, int) or self.size_bytes < 0:
            raise ValueError("size_bytes must be a non-negative integer")
        if not isinstance(self.artifact_type, str) or not self.artifact_type.strip():
            raise ValueError("artifact_type must be non-empty text")
        if not isinstance(self.declared_dependencies, tuple) or any(
            not isinstance(item, str) or not item.strip()
            for item in self.declared_dependencies
        ):
            raise ValueError("declared_dependencies must be a tuple of non-empty paths")
        if len(self.declared_dependencies) != len(set(self.declared_dependencies)):
            raise ValueError("declared_dependencies must be unique")


@dataclass(frozen=True, slots=True)
class RepositoryIndex:
    """Stable inventory snapshot tied to an explicit repository revision."""

    schema_version: str
    repository_id: str
    revision: str
    artifacts: tuple[RepositoryArtifact, ...]
    index_digest: str


@dataclass(frozen=True, slots=True)
class RepositoryIndexReport:
    """Structural inventory diagnostics; no scientific interpretation."""

    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


@dataclass(frozen=True, slots=True)
class RepositoryQueryResult:
    """Deterministically ordered inventory matches."""

    artifacts: tuple[RepositoryArtifact, ...]
    total_matches: int
    truncated: bool
    index_digest: str


@dataclass(frozen=True, slots=True)
class RepositoryIndexSummary:
    """Counts by declared artifact type and total indexed size."""

    artifact_count: int
    total_size_bytes: int
    counts_by_type: tuple[tuple[str, int], ...]
    index_digest: str


def _required_text(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value


def _index_payload(
    repository_id: str,
    revision: str,
    artifacts: tuple[RepositoryArtifact, ...],
) -> dict[str, Any]:
    return {
        "schema_version": "0.1.0",
        "repository_id": repository_id,
        "revision": revision,
        "artifacts": [
            {
                "path": item.path,
                "content_digest": item.content_digest,
                "size_bytes": item.size_bytes,
                "artifact_type": item.artifact_type,
                "declared_dependencies": list(item.declared_dependencies),
            }
            for item in artifacts
        ],
    }


def build_repository_index(
    *,
    repository_id: str,
    revision: str,
    artifacts: Iterable[RepositoryArtifact],
) -> RepositoryIndex:
    """Build a stable index from explicit metadata without accessing the repository."""
    repository_id = _required_text(repository_id, "repository_id")
    revision = _required_text(revision, "revision")
    supplied = tuple(artifacts)
    if not supplied or any(not isinstance(item, RepositoryArtifact) for item in supplied):
        raise ValueError("at least one RepositoryArtifact is required")
    ordered = tuple(sorted(supplied, key=lambda item: item.path))
    paths = [item.path for item in ordered]
    if len(paths) != len(set(paths)):
        raise ValueError("artifact paths must be unique")
    for item in ordered:
        if item.path in item.declared_dependencies:
            raise ValueError(f"artifact cannot depend on itself: {item.path}")
    payload = _index_payload(repository_id, revision, ordered)
    return RepositoryIndex("0.1.0", repository_id, revision, ordered, sha256_digest(payload))


def verify_repository_index(index: RepositoryIndex) -> RepositoryIndexReport:
    """Check stable ordering, unique paths, dependency closure and index digest."""
    errors: list[str] = []
    if index.schema_version != "0.1.0":
        errors.append("UNSUPPORTED_REPOSITORY_INDEX_SCHEMA")
    paths = [item.path for item in index.artifacts]
    if len(paths) != len(set(paths)):
        errors.append("DUPLICATE_ARTIFACT_PATH")
    if paths != sorted(paths):
        errors.append("ARTIFACT_ORDER_NOT_CANONICAL")
    known = set(paths)
    for item in index.artifacts:
        for dependency in item.declared_dependencies:
            if dependency not in known:
                errors.append(f"UNRESOLVED_DECLARED_DEPENDENCY:{item.path}:{dependency}")
            if dependency == item.path:
                errors.append(f"SELF_DEPENDENCY:{item.path}")
    try:
        expected = sha256_digest(
            _index_payload(index.repository_id, index.revision, index.artifacts)
        )
        if expected != index.index_digest:
            errors.append("REPOSITORY_INDEX_DIGEST_MISMATCH")
    except (TypeError, ValueError, AttributeError):
        errors.append("INVALID_REPOSITORY_INDEX_PAYLOAD")
    return RepositoryIndexReport(tuple(dict.fromkeys(errors)))


def query_repository_index(
    index: RepositoryIndex,
    *,
    path_prefix: str | None = None,
    artifact_type: str | None = None,
    limit: int = 1000,
) -> RepositoryQueryResult:
    """Filter indexed metadata using exact type and literal path-prefix criteria."""
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if path_prefix is not None and not isinstance(path_prefix, str):
        raise TypeError("path_prefix must be text or None")
    if artifact_type is not None and not isinstance(artifact_type, str):
        raise TypeError("artifact_type must be text or None")
    if not verify_repository_index(index).valid:
        raise ValueError("cannot query an invalid repository index")
    matches = tuple(
        item for item in index.artifacts
        if (path_prefix is None or item.path.startswith(path_prefix))
        and (artifact_type is None or item.artifact_type == artifact_type)
    )
    return RepositoryQueryResult(
        matches[:limit], len(matches), len(matches) > limit, index.index_digest
    )


def summarize_repository_index(index: RepositoryIndex) -> RepositoryIndexSummary:
    """Return deterministic counts over declared artifact metadata."""
    if not verify_repository_index(index).valid:
        raise ValueError("cannot summarize an invalid repository index")
    counts = Counter(item.artifact_type for item in index.artifacts)
    return RepositoryIndexSummary(
        artifact_count=len(index.artifacts),
        total_size_bytes=sum(item.size_bytes for item in index.artifacts),
        counts_by_type=tuple(sorted(counts.items())),
        index_digest=index.index_digest,
    )


__all__ = [
    "RepositoryArtifact",
    "RepositoryIndex",
    "RepositoryIndexReport",
    "RepositoryIndexSummary",
    "RepositoryQueryResult",
    "build_repository_index",
    "query_repository_index",
    "summarize_repository_index",
    "verify_repository_index",
]

import pytest

from deterministic_repository_intelligence import (
    RepositoryArtifact,
    build_repository_index,
    query_repository_index,
    summarize_repository_index,
    verify_repository_index,
)
from semantic_provenance import sha256_digest


def artifact(path, kind="source", dependencies=(), size=10):
    return RepositoryArtifact(
        path=path,
        content_digest=sha256_digest({"path": path}),
        size_bytes=size,
        artifact_type=kind,
        declared_dependencies=tuple(dependencies),
    )


def index():
    return build_repository_index(
        repository_id="synthetic-repo",
        revision="fixture-sha",
        artifacts=[
            artifact("docs/plan.md", "documentation", ("src/module.py",), 20),
            artifact("src/module.py", "source", (), 30),
            artifact("tests/test_module.py", "test", ("src/module.py",), 15),
        ],
    )


def test_index_is_order_independent_and_verifiable():
    first = index()
    second = build_repository_index(
        repository_id="synthetic-repo",
        revision="fixture-sha",
        artifacts=list(reversed(first.artifacts)),
    )
    assert first.index_digest == second.index_digest
    assert verify_repository_index(first).valid


def test_query_is_sorted_and_reports_truncation():
    result = query_repository_index(index(), path_prefix="src/", limit=1)
    assert [item.path for item in result.artifacts] == ["src/module.py"]
    assert result.total_matches == 1
    assert not result.truncated


def test_type_filter_and_summary():
    current = index()
    result = query_repository_index(current, artifact_type="test")
    assert [item.path for item in result.artifacts] == ["tests/test_module.py"]
    summary = summarize_repository_index(current)
    assert summary.artifact_count == 3
    assert summary.total_size_bytes == 65
    assert summary.counts_by_type == (("documentation", 1), ("source", 1), ("test", 1))


def test_duplicate_paths_rejected():
    with pytest.raises(ValueError, match="unique"):
        build_repository_index(
            repository_id="repo",
            revision="sha",
            artifacts=[artifact("src/a.py"), artifact("src/a.py")],
        )


def test_invalid_path_rejected():
    with pytest.raises(ValueError, match="normalized"):
        artifact("../secret.py")


def test_unresolved_declared_dependency_detected():
    broken = build_repository_index(
        repository_id="repo",
        revision="sha",
        artifacts=[artifact("src/a.py", dependencies=("missing.py",))],
    )
    report = verify_repository_index(broken)
    assert not report.valid
    assert "UNRESOLVED_DECLARED_DEPENDENCY:src/a.py:missing.py" in report.errors


def test_index_tampering_detected():
    current = index()
    altered = current.artifacts[0]
    object.__setattr__(altered, "size_bytes", 999)
    assert "REPOSITORY_INDEX_DIGEST_MISMATCH" in verify_repository_index(current).errors


def test_query_rejects_invalid_index():
    current = index()
    object.__setattr__(current.artifacts[0], "size_bytes", 999)
    with pytest.raises(ValueError, match="invalid"):
        query_repository_index(current)

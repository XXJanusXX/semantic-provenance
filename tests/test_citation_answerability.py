from citation_answerability import (
    CitationRecord,
    assess_answerability,
    check_assertion_citations,
)
from knowledge_graph_assertions import (
    EvidenceLocator,
    ExtractionState,
    build_semantic_assertion,
)


def fixture():
    locator = EvidenceLocator(
        "loc-1", "src-1", "web", "https://example.org/source", "section-2"
    )
    assertion = build_semantic_assertion(
        subject="study-1",
        predicate="reports",
        object="finding-1",
        evidence_locators=[locator],
        extraction_state=ExtractionState.COMPLETE,
        created_at="2026-12-27T00:00:00Z",
    )
    citation = CitationRecord(
        "loc-1", "src-1", "Author (2026). Example source.", "https://example.org/source"
    )
    return locator, assertion, citation


def test_valid_citation_and_answerability():
    locator, assertion, citation = fixture()
    assert check_assertion_citations(assertion, [locator], [citation]).valid
    assert assess_answerability(
        [assertion.assertion_id], [assertion], [locator], [citation]
    ).answerable


def test_missing_citation_fails_closed():
    locator, assertion, _ = fixture()
    check = check_assertion_citations(assertion, [locator], [])
    assert not check.valid
    assert "CITATION_RECORD_MISSING:loc-1" in check.errors


def test_source_and_uri_mismatch_reported():
    locator, assertion, _ = fixture()
    citation = CitationRecord("loc-1", "wrong", "Citation", "https://wrong.example")
    check = check_assertion_citations(assertion, [locator], [citation])
    assert "CITATION_SOURCE_ID_MISMATCH:loc-1" in check.errors
    assert "CITATION_URI_MISMATCH:loc-1" in check.errors


def test_unknown_assertion_not_answerable():
    report = assess_answerability(["missing"], [], [], [])
    assert not report.answerable
    assert "ASSERTION_NOT_FOUND:missing" in report.errors


def test_unreferenced_citation_reported():
    locator, assertion, citation = fixture()
    extra = CitationRecord("extra", "src-extra", "Extra", "https://example.org/extra")
    check = check_assertion_citations(assertion, [locator], [citation, extra])
    assert "UNREFERENCED_CITATION_RECORD:extra" in check.errors

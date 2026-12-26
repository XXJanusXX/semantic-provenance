"""Bounded citation linkage and answerability diagnostics for LENS (KGE-09)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from knowledge_graph_assertions import (
    EvidenceLocator,
    SemanticAssertion,
    verify_semantic_assertion,
)


@dataclass(frozen=True, slots=True)
class CitationRecord:
    """A citation string explicitly associated with one evidence locator."""

    locator_id: str
    source_id: str
    citation_text: str
    uri: str


@dataclass(frozen=True, slots=True)
class CitationCheck:
    """Deterministic diagnostics for one assertion's declared citation links."""

    assertion_id: str
    valid: bool
    errors: tuple[str, ...]
    checked_locator_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class AnswerabilityReport:
    """Structural answerability signal, not a judgment about correctness."""

    answerable: bool
    requested_assertion_ids: tuple[str, ...]
    checks: tuple[CitationCheck, ...]
    errors: tuple[str, ...]


def check_assertion_citations(
    assertion: SemanticAssertion,
    evidence_locators: Sequence[EvidenceLocator],
    citations: Sequence[CitationRecord],
) -> CitationCheck:
    """Check assertion integrity, locator closure and exact citation linkage."""
    errors: list[str] = []
    locator_by_id = {item.locator_id: item for item in evidence_locators}
    if len(locator_by_id) != len(evidence_locators):
        errors.append("DUPLICATE_EVIDENCE_LOCATOR_ID")

    citation_by_id: dict[str, CitationRecord] = {}
    for citation in citations:
        if citation.locator_id in citation_by_id:
            errors.append(f"DUPLICATE_CITATION_RECORD:{citation.locator_id}")
        citation_by_id[citation.locator_id] = citation

    errors.extend(verify_semantic_assertion(assertion, evidence_locators))
    required = tuple(sorted(assertion.evidence_locator_ids))
    for locator_id in required:
        locator = locator_by_id.get(locator_id)
        citation = citation_by_id.get(locator_id)
        if locator is None:
            continue
        if citation is None:
            errors.append(f"CITATION_RECORD_MISSING:{locator_id}")
            continue
        if citation.source_id != locator.source_id:
            errors.append(f"CITATION_SOURCE_ID_MISMATCH:{locator_id}")
        if citation.uri != locator.uri:
            errors.append(f"CITATION_URI_MISMATCH:{locator_id}")
        if not isinstance(citation.citation_text, str) or not citation.citation_text.strip():
            errors.append(f"CITATION_TEXT_MISSING:{locator_id}")

    for locator_id in citation_by_id.keys() - set(required):
        errors.append(f"UNREFERENCED_CITATION_RECORD:{locator_id}")

    return CitationCheck(
        assertion.assertion_id,
        not errors,
        tuple(sorted(set(errors))),
        required,
    )


def assess_answerability(
    required_assertion_ids: Sequence[str],
    assertions: Sequence[SemanticAssertion],
    evidence_locators: Sequence[EvidenceLocator],
    citations: Sequence[CitationRecord],
) -> AnswerabilityReport:
    """Return a structural citation-completeness signal, never a truth judgment."""
    requested = tuple(sorted(set(required_assertion_ids)))
    errors: list[str] = []
    if not requested:
        errors.append("NO_ASSERTIONS_REQUESTED")

    assertion_by_id = {item.assertion_id: item for item in assertions}
    if len(assertion_by_id) != len(assertions):
        errors.append("DUPLICATE_ASSERTION_ID")

    checks: list[CitationCheck] = []
    for assertion_id in requested:
        assertion = assertion_by_id.get(assertion_id)
        if assertion is None:
            errors.append(f"ASSERTION_NOT_FOUND:{assertion_id}")
            continue
        check = check_assertion_citations(assertion, evidence_locators, citations)
        checks.append(check)
        if not check.valid:
            errors.extend(f"{assertion_id}:{error}" for error in check.errors)

    return AnswerabilityReport(
        not errors and len(checks) == len(requested),
        requested,
        tuple(checks),
        tuple(sorted(set(errors))),
    )


__all__ = [
    "AnswerabilityReport",
    "CitationCheck",
    "CitationRecord",
    "assess_answerability",
    "check_assertion_citations",
]

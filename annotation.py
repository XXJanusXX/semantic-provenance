"""Independent annotation and explicit adjudication contracts."""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from semantic_provenance import InvariantStatus


@dataclass(frozen=True, slots=True)
class AnnotationVote:
    case_id: str
    invariant_id: str
    annotator_id: str
    status: InvariantStatus

    def __post_init__(self) -> None:
        if not all(
            isinstance(value, str) and value.strip()
            for value in (self.case_id, self.invariant_id, self.annotator_id)
        ):
            raise ValueError("case, invariant and annotator IDs must be non-empty")
        if not isinstance(self.status, InvariantStatus):
            raise TypeError("annotation status must be an InvariantStatus")


@dataclass(frozen=True, slots=True)
class AgreementResult:
    n_items: int
    observed_agreement: float
    expected_agreement: float
    cohen_kappa: float | None


@dataclass(frozen=True, slots=True)
class AdjudicatedLabel:
    case_id: str
    invariant_id: str
    status: InvariantStatus
    adjudicator_id: str
    annotator_ids: tuple[str, ...]
    votes: tuple[InvariantStatus, ...]
    annotators_agreed: bool


def cohen_kappa(
    first: Iterable[AnnotationVote],
    second: Iterable[AnnotationVote],
) -> AgreementResult:
    """Compute unweighted Cohen's kappa for two independent annotators."""
    first_votes = tuple(first)
    second_votes = tuple(second)
    if not first_votes or not second_votes:
        raise ValueError("annotators must label the same non-empty item inventory")
    first_annotators = {vote.annotator_id for vote in first_votes}
    second_annotators = {vote.annotator_id for vote in second_votes}
    if len(first_annotators) != 1 or len(second_annotators) != 1:
        raise ValueError("each Cohen's kappa input must contain exactly one annotator")
    if first_annotators == second_annotators:
        raise ValueError("Cohen's kappa requires two distinct annotators")

    def index_votes(items: tuple[AnnotationVote, ...]) -> dict[tuple[str, str], InvariantStatus]:
        indexed: dict[tuple[str, str], InvariantStatus] = {}
        for vote in items:
            key = (vote.case_id, vote.invariant_id)
            if key in indexed:
                raise ValueError(f"duplicate annotation vote for item: {key}")
            indexed[key] = vote.status
        return indexed

    left = index_votes(first_votes)
    right = index_votes(second_votes)
    if left.keys() != right.keys():
        raise ValueError("annotators must label the same non-empty item inventory")
    categories = set(left.values()) | set(right.values())
    n = len(left)
    observed = sum(left[key] is right[key] for key in left) / n
    expected = sum(
        sum(value is category for value in left.values())
        / n
        * sum(value is category for value in right.values())
        / n
        for category in categories
    )
    kappa = (observed - expected) / (1 - expected) if expected < 1 else None
    return AgreementResult(n, observed, expected, kappa)


def adjudicate_annotations(
    votes: Iterable[AnnotationVote],
    *,
    adjudicator_id: str,
    decisions: Mapping[tuple[str, str], InvariantStatus],
) -> tuple[AdjudicatedLabel, ...]:
    """Require two independent votes and an explicit adjudicator decision per item."""
    if not isinstance(adjudicator_id, str) or not adjudicator_id.strip():
        raise ValueError("adjudicator_id must be non-empty")
    grouped: dict[tuple[str, str], list[AnnotationVote]] = defaultdict(list)
    for vote in votes:
        grouped[(vote.case_id, vote.invariant_id)].append(vote)
    if not grouped or set(grouped) != set(decisions):
        raise ValueError("adjudication decisions must cover exactly the annotated inventory")
    results: list[AdjudicatedLabel] = []
    for key in sorted(grouped):
        items = grouped[key]
        annotator_ids = [item.annotator_id for item in items]
        if len(annotator_ids) < 2 or len(set(annotator_ids)) != len(annotator_ids):
            raise ValueError("each item requires at least two distinct annotators")
        if adjudicator_id in annotator_ids:
            raise ValueError("adjudicator must not be one of the annotators")
        decision = decisions[key]
        if not isinstance(decision, InvariantStatus):
            raise TypeError("adjudicated decisions must use InvariantStatus")
        statuses = tuple(item.status for item in items)
        results.append(
            AdjudicatedLabel(
                key[0], key[1], decision, adjudicator_id,
                tuple(sorted(annotator_ids)), statuses, len(set(statuses)) == 1,
            )
        )
    return tuple(results)


__all__ = [
    "AdjudicatedLabel", "AgreementResult", "AnnotationVote",
    "adjudicate_annotations", "cohen_kappa",
]

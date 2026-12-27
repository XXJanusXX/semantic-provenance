import pytest

from annotation import AnnotationVote, adjudicate_annotations, cohen_kappa
from semantic_provenance import InvariantStatus


def _votes():
    return [
        AnnotationVote("c1", "i1", "annotator-a", InvariantStatus.FAIL),
        AnnotationVote("c2", "i1", "annotator-a", InvariantStatus.PASS),
    ]


def test_cohen_kappa_computes_agreement():
    first = _votes()
    second = [
        AnnotationVote("c1", "i1", "annotator-b", InvariantStatus.FAIL),
        AnnotationVote("c2", "i1", "annotator-b", InvariantStatus.FAIL),
    ]
    result = cohen_kappa(first, second)
    assert result.n_items == 2
    assert result.observed_agreement == 0.5
    assert result.cohen_kappa == 0.0


def test_adjudication_requires_independent_votes_and_explicit_decision():
    votes = _votes() + [
        AnnotationVote("c1", "i1", "annotator-b", InvariantStatus.PASS),
        AnnotationVote("c2", "i1", "annotator-b", InvariantStatus.PASS),
    ]
    decisions = {
        ("c1", "i1"): InvariantStatus.FAIL,
        ("c2", "i1"): InvariantStatus.PASS,
    }
    result = adjudicate_annotations(
        votes, adjudicator_id="adjudicator-1", decisions=decisions
    )
    assert len(result) == 2
    assert not result[0].annotators_agreed
    assert result[0].status is InvariantStatus.FAIL


def test_adjudication_rejects_annotator_overlap_and_missing_decisions():
    votes = [
        AnnotationVote("c1", "i1", "a1", InvariantStatus.PASS),
        AnnotationVote("c1", "i1", "a2", InvariantStatus.PASS),
    ]
    with pytest.raises(ValueError, match="must not be"):
        adjudicate_annotations(
            votes, adjudicator_id="a1",
            decisions={("c1", "i1"): InvariantStatus.PASS},
        )
    with pytest.raises(ValueError, match="cover exactly"):
        adjudicate_annotations(votes, adjudicator_id="judge", decisions={})

"""Tests for deterministic, non-network Wikipedia URL grouping."""
import pytest

from scripts.in22_gen_url_grouping import (
    canonicalize_wikipedia_article_url,
    group_wikipedia_rows_by_url,
)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (
            "http://EN.WIKIPEDIA.ORG:80/wiki/Banking_in_India#History",
            "https://en.wikipedia.org/wiki/Banking_in_India",
        ),
        (
            "https://en.wikipedia.org/wiki/Caf%C3%A9",
            "https://en.wikipedia.org/wiki/Caf%C3%A9",
        ),
        (
            "https://en.wikipedia.org/wiki/Banking%5fin%5fIndia",
            "https://en.wikipedia.org/wiki/Banking_in_India",
        ),
        (
            "https://en.wikipedia.org/wiki/Banking%2fin%2fIndia",
            "https://en.wikipedia.org/wiki/Banking%2Fin%2FIndia",
        ),
        (
            "https://en.wikipedia.org/wiki/Banking_in_India/?oldid=123",
            "https://en.wikipedia.org/wiki/Banking_in_India?oldid=123",
        ),
    ],
)
def test_lexical_canonicalization(raw: str, expected: str) -> None:
    assert canonicalize_wikipedia_article_url(raw) == expected


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "not a URL",
        "ftp://en.wikipedia.org/wiki/Example",
        "https://www.wikipedia.org/wiki/Example",
        "https://fr.wikipedia.org/wiki/Example",
        "https://en.wikipedia.org/w/index.php?title=Example",
        "https://en.wikipedia.org/wiki/",
        "https://user:password@en.wikipedia.org/wiki/Example",
        "https://en.wikipedia.org:8443/wiki/Example",
    ],
)
def test_rejects_unsupported_or_ambiguous_urls(raw: str) -> None:
    with pytest.raises(ValueError):
        canonicalize_wikipedia_article_url(raw)


def test_grouping_preserves_rows_and_does_not_merge_aliases() -> None:
    rows = [
        {"source": "wiki", "url": "http://en.wikipedia.org/wiki/Banking_in_India#History"},
        {"source": "wiki", "url": "https://en.wikipedia.org/wiki/Banking_in_India"},
        {"source": "web", "url": ""},
        {
            "source": "wiki",
            "url": "https://en.wikipedia.org/wiki/Help:Maintainance_template_removal",
        },
        {
            "source": "wiki",
            "url": "https://en.wikipedia.org/wiki/Help:Maintenance_template_removal",
        },
    ]

    assert group_wikipedia_rows_by_url(rows) == {
        "https://en.wikipedia.org/wiki/Banking_in_India": [0, 1],
        "https://en.wikipedia.org/wiki/Help:Maintainance_template_removal": [3],
        "https://en.wikipedia.org/wiki/Help:Maintenance_template_removal": [4],
    }


def test_query_is_preserved_and_fragment_is_removed() -> None:
    assert canonicalize_wikipedia_article_url(
        "https://en.wikipedia.org/wiki/Example?oldid=12#section"
    ) == "https://en.wikipedia.org/wiki/Example?oldid=12"

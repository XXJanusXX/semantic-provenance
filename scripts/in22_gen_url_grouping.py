"""Deterministic lexical normalization for IN22-Gen Wikipedia article URLs.

This module deliberately performs no network requests and does not follow
redirects. Its output is a candidate grouping key, not proof of canonical
Wikipedia page identity.
"""
from __future__ import annotations

import re
from collections import defaultdict
from urllib.parse import urlsplit, urlunsplit

_UNRESERVED = frozenset(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~"
)
_PERCENT_ESCAPE = re.compile(r"%([0-9a-fA-F]{2})")


def _normalize_percent_encoding(value: str) -> str:
    """Decode percent-encoded unreserved ASCII and uppercase other escapes."""
    def replace(match: re.Match[str]) -> str:
        byte = int(match.group(1), 16)
        character = chr(byte)
        return character if character in _UNRESERVED else f"%{byte:02X}"

    return _PERCENT_ESCAPE.sub(replace, value)


def canonicalize_wikipedia_article_url(raw_url: str) -> str:
    """Return a deterministic lexical key for an English Wikipedia article URL.

    Safe transformations:
    - trim surrounding whitespace;
    - require HTTP(S) and the exact en.wikipedia.org host;
    - normalize scheme/host to HTTPS/lowercase;
    - remove default ports and fragments;
    - normalize percent-encoding without decoding reserved characters;
    - remove trailing path slashes except for the root.

    Query strings are preserved because dropping parameters could collapse
    distinct URL forms without evidence. Redirects, aliases, and page moves are
    intentionally not resolved here.
    """
    if not isinstance(raw_url, str) or not raw_url.strip():
        raise ValueError("Wikipedia URL must be a non-empty string")

    value = raw_url.strip()
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError as exc:
        raise ValueError(f"Invalid Wikipedia URL: {raw_url!r}") from exc

    if parsed.scheme.lower() not in {"http", "https"}:
        raise ValueError("Wikipedia URL must use HTTP or HTTPS")
    if parsed.hostname is None or parsed.hostname.lower() != "en.wikipedia.org":
        raise ValueError("Only en.wikipedia.org URLs are supported")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("Credentials are not permitted in Wikipedia URLs")
    if port not in {None, 80, 443}:
        raise ValueError("Non-default ports are not permitted")

    path = _normalize_percent_encoding(parsed.path)
    if not path.startswith("/wiki/") or path == "/wiki/":
        raise ValueError("URL must identify a /wiki/ article path")
    if any(ord(character) < 0x20 for character in path):
        raise ValueError("Control characters are not permitted in article paths")

    path = path.rstrip("/") or "/"
    query = _normalize_percent_encoding(parsed.query)
    return urlunsplit(("https", "en.wikipedia.org", path, query, ""))


def group_wikipedia_rows_by_url(rows: list[dict[str, object]]) -> dict[str, list[int]]:
    """Group row indices by lexical URL key; rows without Wiki URLs are skipped.

    Each input mapping must contain 'source' and 'url'. The original row
    indices are preserved. This helper does not mutate rows or assign splits.
    """
    groups: dict[str, list[int]] = defaultdict(list)
    for index, row in enumerate(rows):
        source = str(row.get("source", "")).strip().lower()
        raw_url = row.get("url")
        if source != "wiki" or not isinstance(raw_url, str) or not raw_url.strip():
            continue
        groups[canonicalize_wikipedia_article_url(raw_url)].append(index)
    return dict(sorted(groups.items()))

"""Standardized UTM tracking URL builder and validator."""

from __future__ import annotations

import re
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse


SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")


def build_utm_url(
    base_url: str,
    source: str,
    medium: str,
    campaign: str,
    content: str = "",
) -> str:
    for field_name, val in (("source", source), ("medium", medium), ("campaign", campaign)):
        if not SLUG_RE.match(val):
            raise ValueError(f"UTM {field_name} must be lowercase slug [a-z0-9_-]: got {val!r}")

    parsed = urlparse(base_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Invalid base_url: {base_url!r}")

    query = parse_qs(parsed.query, keep_blank_values=False)
    flat_params = {k: v[0] for k, v in query.items()}
    flat_params.update({"utm_source": source, "utm_medium": medium, "utm_campaign": campaign})
    if content:
        if not SLUG_RE.match(content):
            raise ValueError(f"UTM content must be lowercase slug: got {content!r}")
        flat_params["utm_content"] = content

    return urlunparse(parsed._replace(query=urlencode(flat_params)))

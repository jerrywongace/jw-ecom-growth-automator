"""Catalog listing QA validator for cross-border DTC storefronts."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ListingIssue:
    sku: str
    severity: str
    message: str


def validate_catalog_rows(rows: list[dict[str, str]]) -> list[ListingIssue]:
    issues: list[ListingIssue] = []
    seen_skus: set[str] = set()

    for idx, row in enumerate(rows, start=1):
        sku = (row.get("sku") or f"ROW-{idx}").strip()
        title = (row.get("title") or "").strip()
        price_raw = (row.get("price_usd") or "").strip()
        alt_text = (row.get("image_alt") or "").strip()
        image_url = (row.get("image_url") or "").strip()

        if sku in seen_skus:
            issues.append(ListingIssue(sku, "ERROR", "duplicate SKU"))
        seen_skus.add(sku)

        if len(title) < 12 or len(title) > 120:
            issues.append(ListingIssue(sku, "WARN", f"title length out of SEO range (12-120): {len(title)}"))

        try:
            price = float(price_raw)
            if price <= 0:
                issues.append(ListingIssue(sku, "ERROR", "price_usd must be > 0"))
        except ValueError:
            issues.append(ListingIssue(sku, "ERROR", f"invalid price_usd: {price_raw!r}"))

        if not image_url.startswith(("http://", "https://")):
            issues.append(ListingIssue(sku, "ERROR", "missing or invalid image_url"))
        if not alt_text:
            issues.append(ListingIssue(sku, "WARN", "missing image_alt for accessibility and SEO"))

    return issues


def validate_catalog_csv(csv_path: str | Path) -> list[ListingIssue]:
    with Path(csv_path).open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        return validate_catalog_rows(list(reader))

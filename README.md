# jw-ecom-growth-automator

跨境独立站商品质检与社媒内容自动化助手 · Cross-Border DTC Listing QA, UTM Standardization, and Channel Metric Reporter CLI.

[![CI](https://github.com/jerrywongace/jw-ecom-growth-automator/actions/workflows/ci.yml/badge.svg)](https://github.com/jerrywongace/jw-ecom-growth-automator/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Overview

Built from cross-border DTC storefront operations to eliminate manual pre-launch checks and inconsistent campaign tracking links:

```mermaid
flowchart LR
    C[Product CSV / Campaign Brief] --> QA[src/listing_qa.py: SKU, SEO Title, Price & Image Check]
    C --> UTM[src/utm_builder.py: Slug-Enforced UTM Generator]
    QA & UTM --> RPT[src/campaign_report.py: CTR / CVR / ROAS Summary]
```

## Quick Start

```bash
python -m unittest discover -s tests -v
```

## License

MIT © 2026 Jerry Wong

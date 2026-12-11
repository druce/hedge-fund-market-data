---
name: marketstack
slug: marketstack
kind: vendor
aka: []
website: https://marketstack.com/
company: Idera, Inc. (via apilayer)
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: subsidiary
ownership_note: Product of apilayer Data Products GmbH, which Idera, Inc. acquired (press release 2021-01-18).
verify_after: null
founded: unverified
hq: Vienna, Austria (apilayer imprint, 2026-12-11)
funding: unverified
hf_traction: unverified
asset_classes: [equities, funds-etfs, commodities]
data_types: [prices-historical, corporate-actions, reference-data, fundamentals, filings, index-data]
delivery: [api]
history_depth: EOD up to 30 years per docs; plan-limited 1 / 10 / 15+ years per pricing page (2026-12-11)
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, subscription, usage]
free_tier: 100 requests/month, EOD only, 1 year history, non-commercial (2026-12-11)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Self-serve API of an Idera subsidiary; Tiingo/IEX-sourced; no buy-side customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Self-serve REST API for end-of-day and intraday stock prices, splits, dividends and index data, sold by apilayer (an Idera subsidiary) on monthly plans from a free tier to $149.99, plus custom Enterprise.

## Data & coverage

As of 2026-12-11 the vendor states 30,000+ tickers, 70 exchanges and 750+ indices; bonds, ETF holdings (Basic and up) and commodities (Professional and up) are also listed. US data is licensed from Tiingo and intraday US data comes via IEX. EOD history is up to 30 years per the docs, but the pricing page limits history by plan (Free 1 year, Basic 10, Professional and above 15+). Intraday is capped at the last 10,000 entries per interval. Company statements, ratings and facts are Business-plan and above, and six EDGAR filings endpoints were added. Point-in-time treatment is not stated. See [product page](../../raw/sources/2026-12-11-marketstack-product.md) and [docs](../../raw/sources/2026-12-11-marketstack-docs.md).

| Plan | Price/mo | Requests/mo |
|---|---|---|
| Free | $0 | 100 |
| Basic | $9.99 | 10,000 |
| Professional | $49.99 | 100,000 |
| Business | $149.99 | 500,000 |
| Enterprise | custom | custom |

## Delivery & access

HTTPS REST API, JSON only; no SDK or MCP server is mentioned in the docs. Intraday intervals under 15 minutes need Professional or above. The docs state no data delay. The v1 docs are marked legacy, deprecated after 2025-06-30, with v2 for new integrations (v2 docs not reviewed). Not listed on any aggregator in the sources reviewed.

## AI readiness

Unverified. The licence terms sit in linked agreements (Master SaaS Subscription Agreement) that could not be retrieved; redistribution and AI-use terms are unknown. Free tier is non-commercial only.

## Traction

No hedge-fund or asset-manager customers found. apilayer claims 500,000+ customers across its API products, mostly developers and enterprises (company claim, Idera release 2021-01-18); none named are financial firms, and the figure is not marketstack-specific. See [owner source](../../raw/sources/2026-12-11-marketstack-owner.md).

## Position

A low-cost developer API, in the same tier as other multi-asset REST APIs in [Developer Market-Data APIs](../categories/developer-apis.md). Its US data is resold from Tiingo and IEX, so it is a wrapper rather than an original source. Suits prototyping and small-fund tooling, not institutional use.

## Flags

- Per the seed sheet (2026-12-11): "Product of apilayer". Confirmed: marketstack is an apilayer product and apilayer was acquired by Idera, Inc. (press release 2021-01-18).
- Redistribution and AI-use licence text not retrieved; terms are in separate agreements.
- Docs reviewed are v1 (legacy); v2 capabilities and any latency statements unverified.
- Pricing page lists "real-time stock prices" for Professional and above while docs state no delay; treat latency as unverified.

## Sources

- [Marketstack product and pricing page](../../raw/sources/2026-12-11-marketstack-product.md) (retrieved 2026-12-11)
- [API docs v1](../../raw/sources/2026-12-11-marketstack-docs.md) (retrieved 2026-12-11)
- [Owner and legal entity](../../raw/sources/2026-12-11-marketstack-owner.md) (retrieved 2026-12-11)

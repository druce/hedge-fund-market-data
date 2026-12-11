---
name: Sharadar
slug: sharadar
kind: vendor
aka: []
website: https://www.sharadar.com/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, funds-etfs]
data_types: [fundamentals, prices-historical, corporate-actions, ownership-holdings, insider-transactions, index-data]
delivery: [api, flat-files-sftp, web-app, excel-add-in, python-sdk, mcp-server]
history_depth: "Back to the 1990s per vendor, 2026-12-11; plans sold as 5-year, 10-year or full history"
latency: [eod]
point_in_time: partial
pricing_model: [subscription, freemium]
free_tier: "Free dataset covering the 30 Dow Jones Industrial Average companies (vendor site, 2026-12-11)"
redistribution: "display-only (personal-use licence: excerpts and charts in unpaid non-commercial work with attribution; no feeds or APIs; commercial terms by contact)"
ai_use_terms: "restricted: local or own-cloud models may process the data; hosted AI services limited excerpts, no training, delete within 30 days (personal licence, 2026-12-11)"
available_via: []
direct: "true"
rating: 3
rating_note: Established US-equity fundamentals/prices dataset with PIT-ready claim and broad coverage; no named funds, pricing is retail-tier.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Independent US-equity dataset vendor selling fundamentals, end-of-day prices, corporate actions, insider and institutional holdings and S&P 500 constituents for active and delisted companies. Sharadar describes the data as "nearly completely free of survivorship bias" and point-in-time ready, with coverage back to the 1990s ([overview](../../raw/sources/2026-12-11-sharadar-overview.md), 2026-12-11). Its main sold audience is individual investors, quants and developers.

## Data & coverage

- 14 tables: fundamentals; stock and fund prices (end of day); price-based metrics and daily fundamentals; corporate actions and material events; insiders, institutional holdings, S&P 500 constituents; tickers and metadata (vendor site, 2026-12-11).
- Active and delisted US public companies; a third party puts coverage at "over 20,000 US companies (varies by dataset)" ([QuantRocket](../../raw/sources/2026-12-11-sharadar-quantrocket.md)).
- Point-in-time: the vendor calls the data point-in-time ready; the third-party page does not use the term, so `partial` is recorded pending a data-dictionary source.

## Delivery & access

REST API, bulk downloads, online query builder (CSV/JSON), Excel, Google Sheets, Python client, PostgreSQL, SQLite and a Claude/MCP integration (vendor site, 2026-12-11). The seed sheet says it is distributed via [Nasdaq Data Link](nasdaq-data-link.md); that was not confirmed in a fetched source, so `available_via` is left empty. QuantRocket's page says users buy directly from Sharadar.

## AI readiness

The vendor lists a Claude/MCP integration. The personal-use licence allows models on machines the user controls to process the data, limits hosted AI services to short excerpts with no training and deletion within 30 days, and bars training a model that can reproduce the data ([terms](../../raw/sources/2026-12-11-sharadar-terms.md), 2026-12-11). Institutional terms are not public.

## Traction

No named hedge-fund or asset-manager customers found. Third-party quant platforms (QuantRocket) integrate the data. Retail-tier pricing and personal-use licensing suggest an individual and small-quant base.

## Position

Low-cost, survivorship-bias-aware US fundamentals and prices alternative to FactSet or CRSP-style history, and a peer of [Financial Modeling Prep](financial-modeling-prep.md) and [Intrinio](intrinio.md) for developers. Pricing as of 2026-12-11 ([pricing](../../raw/sources/2026-12-11-sharadar-pricing.md)): Bundle $29/month (5 years) to $69/month (full history), or $299 to $499 per year; Fundamentals alone $19 to $39/month.

## Flags

- Per the seed sheet (2026-12-11): "Independent (distributed via Nasdaq Data Link)". Independence is not sourced; the Nasdaq Data Link channel is unconfirmed (a search snippet only).
- Published plans are personal, non-professional use only; commercial and institutional use needs a direct quote, so institutional price and terms are `unverified`.
- Founding year, HQ, ownership and funding not found.

## Sources

- [Sharadar overview](../../raw/sources/2026-12-11-sharadar-overview.md) (retrieved 2026-12-11)
- [Sharadar pricing](../../raw/sources/2026-12-11-sharadar-pricing.md) (retrieved 2026-12-11)
- [Sharadar terms](../../raw/sources/2026-12-11-sharadar-terms.md) (retrieved 2026-12-11)
- [QuantRocket Sharadar page](../../raw/sources/2026-12-11-sharadar-quantrocket.md) (retrieved 2026-12-11)

---
name: Alpaca Market Data API
slug: alpaca-market-data-api
kind: vendor
aka: []
website: https://alpaca.markets/data
company: null
parent_page: null
categories: [developer-apis]
subcategory: broker-fx-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: US (city unverified)
funding: Venture-backed; Series D $150M at $1.15B valuation 2026-01-14; further $135M round announced 2026-07-16; >$320M total, company claim
hf_traction: unverified
asset_classes: [equities, options, crypto, fx, rates]
data_types: [prices-realtime, prices-delayed, prices-historical, news, corporate-actions, options-analytics]
delivery: [api, streaming-feed, python-sdk, mcp-server]
history_depth: US equities from 2016 (Trading API plans, 2026-12-11)
latency: [real-time, delayed]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: 'Basic plan: IEX-only equities, indicative options, 15-minute historical limit'
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Real, well-funded API with published pricing, but no named hedge-fund users; retail/fintech/broker-API focus
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Developer market-data API from Alpaca, a US brokerage-infrastructure company, covering US equities and options, crypto and (on the Broker API) FX, fixed income and global stocks. It is sold both to individual API users and to fintechs and brokers that embed data in their own products.

## Data & coverage

- Trading API: US stocks and ETFs, options, crypto, news. Broker API adds global stocks, FX and fixed income. Futures, fundamentals, filings, economic announcements and sentiment are listed as "coming soon" ([docs](../../raw/sources/2026-12-11-alpaca-market-data-api-docs.md), 2026-12-11).
- Stock data comes from CTA and UTP; options from OPRA. The free Basic plan is IEX-only for equities and indicative-feed for options; Algo Trader Plus covers all US exchanges and OPRA.
- US equities history goes back to 2016. Basic restricts historical queries to the latest 15 minutes.
- Latency figures and point-in-time handling are not stated in the sources read.

## Delivery & access

- REST and WebSocket; official SDKs for Python, Go, NodeJS and C#.
- Trading API plans: Basic free; Algo Trader Plus $99/month. Broker API plans $0 to $2,000/month by request-rate tier, with options +$1,000/month on the lowest tier; custom pricing for partners (as of 2026-12-11).
- Alpaca named Nasdaq Data its preferred market data provider for the Broker API on 2026-03-18 ([company](../../raw/sources/2026-12-11-alpaca-market-data-api-company.md)).
- Not sold through any aggregator in the sources read.

## AI readiness

- An official MCP server exposes 65 tools across Trading and Market Data APIs, with read-only market data selectable through `ALPACA_TOOLSETS` ([MCP](../../raw/sources/2026-12-11-alpaca-market-data-api-mcp.md)). The product page lists Claude, OpenAI, Cursor, VS Code and Gemini integrations.
- Licence terms on LLM use, training or RAG: not found in sources read (`ai_use_terms: unverified`). Redistribution terms: unverified.

## Traction

- No named hedge-fund or asset-manager customers found. Alpaca's hedge-fund page pitches its trading API (Smart Router, FIX, DMA gateway) and names no customers; the data page names none either.
- Company claims, as of December 2026: 70B+ API calls per month (unverified marketing figure).

## Position

Low-cost, developer-first alternative in [Developer APIs](../categories/developer-apis.md), strongest for US equities/options/crypto data attached to a brokerage account. Evidence of institutional research use is thin; the exchange-sourced feed and published prices are its main merits. Rated 2 on missing buy-side evidence.

## Flags

- Per the seed sheet (2026-12-11): "Product of Alpaca (independent, VC-backed)". Independent and venture-backed confirmed by the funding announcements in the company source; the latest two round releases were not opened directly (403/404), so funding figures come from search summaries.
- Founding year and headquarters city not found.
- Market data is a feature of a broker-dealer platform; the company's main business is brokerage infrastructure.

## Sources

- [docs and product page](../../raw/sources/2026-12-11-alpaca-market-data-api-docs.md) (retrieved 2026-12-11)
- [MCP server](../../raw/sources/2026-12-11-alpaca-market-data-api-mcp.md) (retrieved 2026-12-11)
- [company, funding, Nasdaq Data](../../raw/sources/2026-12-11-alpaca-market-data-api-company.md) (retrieved 2026-12-11)

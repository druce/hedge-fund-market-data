---
name: EODHD
slug: eodhd
kind: vendor
aka: []
website: https://eodhd.com/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: Operated by Unicorn Data Services, Lyon (per site footer, 2026-12-11); owners not stated
verify_after: null
founded: 2015 (building financial data solutions since April 2015; data delivery launched 2017 as EOD Historical Data)
hq: Lyon, France
funding: unverified
hf_traction: unverified
asset_classes: [equities, funds-etfs, fx, crypto, commodities, govt-bonds, options]
data_types: [prices-historical, prices-delayed, prices-realtime, fundamentals, corporate-actions, insider-transactions, news, sentiment, macro-economic, event-calendar, filings, tick-order-book]
delivery: [api, streaming-feed, mcp-server]
history_depth: 'EOD 30+ years (free: 1 year); fundamentals from 1985 (major US) / 2000 (non-US); US 1-min intraday from 2004; US tick from 2008-01-01'
latency: [eod, delayed, intraday, real-time]
point_in_time: unverified
pricing_model: [freemium, subscription, usage]
free_tier: 20 API calls/day, 1 year EOD history, 15-min delayed live data (2026-12-11)
redistribution: 'unverified: pricing page silent; separate commercial/B2B terms not retrieved'
ai_use_terms: 'unverified: no AI/LLM-specific terms on the MCP page'
available_via: []
direct: 'true'
rating: 2
rating_note: Low-cost multi-asset developer API with MCP server; no named institutional or hedge-fund customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Low-cost developer API for global end-of-day, intraday and fundamental market data, sold by self-serve subscription. The operator is Unicorn Data Services of Lyon, France; the product was launched in 2017 as EOD Historical Data. Typical buyers per the vendor are developers, fintech and wealth apps and universities.

## Data & coverage

- Vendor claims (2026-12-11): 60+ exchanges, about 150,000 tickers, 50+ API endpoints, history "back to 1970".
- Paid plans: EOD prices 30+ years; fundamentals from 1985 (major US) and 2000 (non-US); US 1-minute intraday from 2004, other intervals from October 2020; US tick data from 2008-01-01.
- Also: dividends and splits, insider transactions, news and sentiment, macro and interest-rate data, economic and earnings calendars, commodities, CBOE indices; top plan adds sanctions, congressional trades and SEC 8-K/10-K/10-Q filings.
- Prices are described as aggregated via VWAP from OTC and peer-to-peer trades across 100+ sources rather than exchange feeds; the vendor says data "is not necessarily real-time nor accurate" and is "not appropriate for trading purposes".
- Point-in-time fundamentals: unverified. Asset-class list is inferred from endpoint names on the MCP page and should be treated as partial.

## Delivery & access

REST API, a WebSocket (50 tickers on higher plans) and an official MCP server. Direct from the vendor; no aggregator channel found. Pricing as of 2026-12-11 (monthly): free $0 (20 calls/day); Historian $19.99; Active trader $29.99; Equity analyst $59.99; ALL-IN-ONE $99.99; annual billing about two months free. Paid plans allow 100,000 calls/day and 1,000 requests/minute; calls are weighted (1 for EOD, 5 intraday/news, 10 fundamentals, 100+ bulk). Custom volumes, SLAs and a dedicated account manager are via sales for B2B clients. See [pricing](../../raw/sources/2026-12-11-eodhd-pricing.md).

## AI readiness

Official MCP server (72 read-only tools, 100+ documentation resources, 3 prompt templates, open source), reachable by API-key URL, OAuth 2.1, or locally ([source](../../raw/sources/2026-12-11-eodhd-mcp.md)). No AI/LLM-specific licence terms were found; the commercial-versus-personal licence page was not retrieved, so RAG, agent and training rights are unverified.

## Traction

Company claims no customer count. Client case studies name fintech startups building AI trading and wealth apps; no hedge fund or institutional customer was found in a 2026-12-11 search ([about](../../raw/sources/2026-12-11-eodhd-about.md)). Funding: unverified.

## Position

A retail-to-small-professional price point, far below [Bloomberg](bloomberg.md) or other institutional vendors, with broad non-US exchange coverage. Suitable for prototyping, screening and research tooling; the vendor's own disclaimers and non-exchange price sourcing argue against using it as a trading or valuation source of record. Peers in [Developer Market-Data APIs](../categories/developer-apis.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the site, which names Unicorn Data Services as operator but no owners; ownership otherwise unverified.
- Redistribution and commercial-use terms not retrieved (commercial/B2B page returned 404).
- Seed README lists the older domain eodhistoricaldata.com; the site is now eodhd.com.
- Subcategory proposal: multi-asset REST.

## Sources

- [pricing](../../raw/sources/2026-12-11-eodhd-pricing.md) (retrieved 2026-12-11)
- [about](../../raw/sources/2026-12-11-eodhd-about.md) (retrieved 2026-12-11)
- [mcp](../../raw/sources/2026-12-11-eodhd-mcp.md) (retrieved 2026-12-11)

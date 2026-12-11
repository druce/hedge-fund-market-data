---
name: Unusual Whales API
slug: unusual-whales-api
kind: vendor
aka: []
website: https://unusualwhales.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: options-analytics
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: 'unverified: only named testimonials are Perplexity, Yahoo Finance, Public (company site, 2026-12-11); no funds named'
asset_classes: [options, equities, futures]
data_types: [options-analytics, prices-realtime, tick-order-book, insider-transactions, alternative-data]
delivery: [api, streaming-feed, mcp-server, flat-files-sftp]
history_depth: 1 year (Starter), 2 years (Basic, Startup) of history; some datasets from 2000 (OHLC), many options sets 2022-2026 (2026-12-11)
latency: [real-time, delayed]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: unverified
redistribution: 'unverified: Startup/API plans individual or startup use; redistribution licensing only on Professional & Enterprise upon approval'
ai_use_terms: 'unverified: MCP server and agent skills sold, but API terms of service not retrievable'
available_via: []
direct: 'true'
rating: 3
rating_note: Real API with public tiered pricing and Perplexity/Yahoo Finance testimonials; no named hedge fund users found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Options-flow and market-data API selling US options trades (tagged ask/bid/mid), NBBO quotes, dark pool, congressional and insider trades, and Greek-exposure analytics over REST, WebSocket, Kafka and MCP. It is the developer arm of Unusual Whales Inc., better known for a retail options-flow site; the site markets "200+ endpoints" ([docs](../../raw/sources/2026-12-11-unusual-whales-api-docs.md)).

## Data & coverage

- Per the docs and pricing pages (2026-12-11): US options trades and live NBBO quotes, GEX for every optionable ticker, True GEX for SPX, CME futures, dark pool, congressional trading, volatility, and alternative data via Carbon Arc ([pricing](../../raw/sources/2026-12-11-unusual-whales-api-pricing.md)).
- Enterprise page claims 26 proprietary datasets (options, equities, filings, futures, prediction markets), history from 2000 (OHLC) to 2022-2026 for many options sets ([enterprise](../../raw/sources/2026-12-11-unusual-whales-api-enterprise.md)).
- Point-in-time handling is not described.

## Delivery & access

REST, WebSocket, Kafka, MCP, plus ICE Chat, proxy and iFrame options on enterprise plans; a custom S3 pipeline on the Kafka tier. Sold direct; no aggregator channel sourced.

| Plan (2026-12-11) | Monthly | Notes |
|---|---|---|
| API Options Starter | $99 | 25,000 requests/month, 1 year history |
| API Basic | $150 | unlimited requests, 2 years, 130+ MCP tools |
| API Advanced | $375 | adds minute-updated True GEX for SPX |
| Startup | $750 | 160,000 requests/day; framed for pre-revenue startups |
| Startup + Kafka | $3,000 | Kafka cluster, S3 pipeline |
| Professional / Enterprise | custom | compliance packaging, redistribution on approval |

A 15-minute delayed option is offered at reduced pricing. Full-market historical option trades are a $250/month add-on ([docs](../../raw/sources/2026-12-11-unusual-whales-api-docs.md)). No numeric latency is published; the site says "low latency" and a 99.9% uptime SLA.

## AI readiness

Official MCP server and "agent skills" are sold with every API plan (130+ MCP tools on Basic). The terms on LLM use, training and RAG were not retrievable (the terms URLs returned 404), so AI-use rights are unresolved. Retail and API plans are stated to be for individual use; building a product needs a business plan ([pricing](../../raw/sources/2026-12-11-unusual-whales-api-pricing.md)).

## Traction

Testimonials on the enterprise page come from the CTO of Perplexity, the Head of Trading Technology at Yahoo Finance and a product manager at Public (company site, 2026-12-11). No hedge fund or asset manager is named. Founding date, headcount and funding were not found.

## Position

Low-cost, retail-origin source of options order-flow and dealer-positioning (GEX) signals, aimed at developers, fintech apps and AI products more than at institutional desks. For a fund it is a signal feed to evaluate beside exchange-direct options data, not a replacement for OPRA tick or analytics vendors. See [Real-Time, Tick & Derivatives](../categories/realtime-tick-derivatives.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent". Only the operating entity (Unusual Whales Inc.) was sourced; no ownership or funding statement found.
- Business plan names and "pre-revenue startups" framing suggest enterprise terms for funds are custom; unverified.
- Founding date, HQ and funding not found; left `unverified`.
- Docs say "200+ endpoints"; a search snippet said "100+". Not reconciled.

## Sources

- [API docs](../../raw/sources/2026-12-11-unusual-whales-api-docs.md) (retrieved 2026-12-11)
- [Pricing](../../raw/sources/2026-12-11-unusual-whales-api-pricing.md) (retrieved 2026-12-11)
- [Enterprise](../../raw/sources/2026-12-11-unusual-whales-api-enterprise.md) (retrieved 2026-12-11)

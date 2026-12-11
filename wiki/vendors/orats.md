---
name: ORATS
slug: orats
kind: vendor
aka: [Option Research & Technology Services]
website: https://orats.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: options-analytics
listed: true
status: independent
ownership_note: null
verify_after: null
founded: '2001'
hq: unverified
funding: unverified
hf_traction: Company claims hedge funds and institutions among 'thousands' of clients (2026-12-11); no named funds found
asset_classes: [options]
data_types: [options-analytics, prices-historical, prices-delayed, prices-realtime]
delivery: [api, flat-files-sftp, web-app, python-sdk]
history_depth: EOD options back to 2007; 1-minute intraday since 2020-08; Time & Sales since 2022-09-09 (2026-12-11)
latency: [delayed, real-time, eod, intraday]
point_in_time: unverified
pricing_model: [subscription, usage]
free_tier: None; company states no free trials (2026-12-11); historical samples at ORATS University
redistribution: 'unverified: terms bar redistribution to third parties; licence is internal business use only'
ai_use_terms: 'unverified: terms do not mention AI/ML or model training'
available_via: []
direct: 'true'
rating: 3
rating_note: Real options-data vendor operating since 2001 with broker integrations; hedge-fund use only company-claimed, none named.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Options analytics and data vendor selling smoothed implied-volatility surfaces, Greeks and derived indicators for about 6,000 US optionable symbols through APIs, historical files and a trading-tools dashboard. Formed in 2001 by Matt Amberson, a former CBOE market maker; core SMV (Smoothed Market Values) data became a product in 2005 ([about](../../raw/sources/2026-12-11-orats-about-home.md)).

## Data & coverage

- US equity, ETF and index options, about 6,000 symbols, 500+ indicators (2026-12-11, [data API](../../raw/sources/2026-12-11-orats-data-api.md)).
- History: end-of-day since 2007; 1-minute intraday since August 2020; Time & Sales prints since 2022-09-09.
- No stock prices: underlying values are derived from option prices and are for internal use only. Point-in-time handling is not stated.

## Delivery & access

HTTPS/JSON API (CSV for Time & Sales), historical files including a near-EOD snapshot taken 14 minutes before the close, and hard-drive delivery of intraday history. Delayed endpoints run 15 minutes behind; live endpoints need signed live-data and OPRA agreements. Plans (2026-12-11): Delayed $199/month, Live $299, Live Intraday $599, All-In $899, Institutional by quote; no free trial. Broker integrations with Interactive Brokers, Tradier and TradeStation ([about](../../raw/sources/2026-12-11-orats-about-home.md)). Sold direct; no aggregator channel sourced.

## AI readiness

An MCP server ships inside the ORATS CLI and runs locally over stdio; there is no hosted MCP endpoint. The site publishes llms.txt and an OpenAPI spec, and an in-dashboard agent, Otto, runs backtests ([terms and AI](../../raw/sources/2026-12-11-orats-terms-ai.md)). The terms do not mention AI, ML or model training; the licence is internal business use only.

## Traction

The company says it has served "thousands of retail traders, hedge funds, and institutional clients" since 2001 ([about](../../raw/sources/2026-12-11-orats-about-home.md)). No hedge fund or institution is named on the pages read; independent verification not found.

## Position

Specialist options-volatility dataset aimed at options traders, quants and smaller funds, priced at developer and retail-prosumer levels. Narrower than tick/order-book vendors such as [Databento](databento.md): it sells modelled surfaces and analytics rather than raw exchange data. See [Real-Time, Tick & Derivatives](../categories/realtime-tick-derivatives.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent". No ownership statement found on the company's pages; ownership not otherwise sourced.
- Hedge-fund use is company-claimed only; no named funds. The Barchart case-study page returned no content to the fetcher.
- HQ not stated on pages read. Funding unverified.
- Terms page redistribution clause rests on the general Terms & Conditions; data-specific agreements not reviewed.
- Subcategory proposal: options-analytics.

## Sources

- [data API and pricing](../../raw/sources/2026-12-11-orats-data-api.md) (retrieved 2026-12-11)
- [about and homepage](../../raw/sources/2026-12-11-orats-about-home.md) (retrieved 2026-12-11)
- [terms and AI](../../raw/sources/2026-12-11-orats-terms-ai.md) (retrieved 2026-12-11)

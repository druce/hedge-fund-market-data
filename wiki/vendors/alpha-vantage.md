---
name: Alpha Vantage
slug: alpha-vantage
kind: vendor
aka: []
website: https://www.alphavantage.co/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2017
hq: Boston, US
funding: Y Combinator S18 (amount unverified)
hf_traction: unverified
asset_classes: [equities, options, fx, crypto, commodities, funds-etfs]
data_types: [prices-realtime, prices-delayed, prices-historical, options-analytics, fundamentals, corporate-actions, transcripts, news, sentiment, insider-transactions, ownership-holdings, event-calendar, macro-economic, commodity-prices]
delivery: [api, mcp-server, excel-add-in]
history_depth: 25+ years of time series; intraday by month from 2000-01 (company docs, 2026-12-11)
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: 25 API requests per day
redistribution: 'display-only: licence is personal non-commercial; commercial use needs a written agreement'
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Widely used developer API, Nasdaq-licensed per own claim; no named fund customers and default licence is non-commercial.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Freemium REST API and spreadsheet add-on service for US-centric stock, options, FX, crypto, commodity, fundamental and economic data. Alpha Vantage Inc. was founded in 2017 in Boston and went through Y Combinator's Summer 2018 batch ([source](../../raw/sources/2026-12-11-alpha-vantage-nasdaq-yc.md), retrieved 2026-12-11).

## Data & coverage

Company docs list over 130 endpoints ([source](../../raw/sources/2026-12-11-alpha-vantage-pricing-docs.md), retrieved 2026-12-11):

- Time series for stocks, ETFs and mutual funds (intraday to monthly, raw and adjusted), 200+ indices, forex, crypto, commodities, economic indicators and 50+ technical indicators.
- Options (realtime and historical), fundamentals, calendars, and "Alpha Intelligence" (news, sentiment, earnings call transcripts, insider/congressional trades, institutional holdings).
- History: "25+ years" for time series; intraday queryable by month from January 2000.
- Whether historical data is point-in-time is not stated.

## Delivery & access

- REST API, JSON by default, CSV on most endpoints; Excel and Google Sheets add-ons; official MCP server at mcp.alphavantage.co.
- Default quotes update end of day; `entitlement=realtime` or `delayed` (15 min) returns US market data and needs a premium plan, with a data entitlement step.
- Pricing (as of 2026-12-11): free tier 25 requests/day; premium monthly $49.99 (75 req/min), $99.99 (150), $149.99 (300), $199.99 (600), $249.99 (1,200), annual plans two months cheaper; no daily limits; higher volumes by contact.

## AI readiness

An official MCP server is advertised for LLM/agent integration ([source](../../raw/sources/2026-12-11-alpha-vantage-pricing-docs.md)). The terms say nothing specific about AI/ML/LLM use or training ([terms](../../raw/sources/2026-12-11-alpha-vantage-terms.md)), so `ai_use_terms` stays unverified.

## Traction

No hedge-fund or institutional customer is named in any cached source; the premium page shows customer logos only as an image. A search snippet describes users as investors, quant researchers, developers and students. `hf_traction: unverified`.

## Position

Low-cost developer API in [Developer APIs](../categories/developer-apis.md), aimed at individual developers and small builders. The company says it is on the Nasdaq vendor list for realtime/delayed US data (company claim, not independently checked). Under the terms, use on behalf of a firm or by someone affiliated with an investment adviser or money manager counts as commercial use and needs a separate written agreement, which matters directly for a hedge fund.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Only a secondary search snippet supports independent ownership; no ownership filing or press release cached.
- Nasdaq vendor-list status is the company's own claim; the list itself was not opened.
- Hedge-fund adoption unverified.
- Funding amount unverified; Y Combinator S18 participation sourced.
- Commercial licence terms and pricing are not published (contact premium@alphavantage.co).

## Sources

- [pricing and docs](../../raw/sources/2026-12-11-alpha-vantage-pricing-docs.md) (retrieved 2026-12-11)
- [terms of service](../../raw/sources/2026-12-11-alpha-vantage-terms.md) (retrieved 2026-12-11)
- [Nasdaq policy and Y Combinator profile](../../raw/sources/2026-12-11-alpha-vantage-nasdaq-yc.md) (retrieved 2026-12-11)

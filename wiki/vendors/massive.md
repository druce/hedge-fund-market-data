---
name: Massive
slug: massive
kind: vendor
aka: [Massive.com (former Polygon), Polygon.io]
website: https://massive.com
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2017
hq: Atlanta, GA (address per company contact page; treated as HQ)
funding: $6M Series A, 2020-10-08 (e.ventures lead); seed 2019-06 (Green Visor Capital)
hf_traction: unverified
asset_classes: [equities, options, futures, fx, crypto]
data_types: [prices-realtime, prices-delayed, prices-historical, tick-order-book, fundamentals, news, filings, alternative-data]
delivery: [api, streaming-feed, flat-files-sftp, mcp-server, python-sdk]
history_depth: Stocks since 2003, options since 2014, futures since 2017, FX/crypto since 2009 (company homepage, 2026-07-20)
latency: [real-time, delayed]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: unverified
redistribution: display-only
ai_use_terms: 'restricted: training, fine-tuning or distilling models on the data barred unless an Order Form permits it'
available_via: []
direct: 'true'
rating: 3
rating_note: Multi-year (2017) Polygon.io successor with real-time US feeds and a $2,499/mo business tier; no named hedge-fund clients found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Multi-asset market-data API provider (US stocks, options, indices, currencies, futures) that rebranded from Polygon.io to Massive.com effective 2025-10-30. The operating company is listed as Massive.com, Inc.; the rebrand is a name change of the same company, not an acquisition ([rebrand](../../raw/sources/2026-07-20-massive-rebrand-mcp.md)).

## Data & coverage

Per the company homepage (retrieved 2026-07-20): stocks 32,345+ tickers (since 2003), options 1.67M+ contracts (since 2014), indices 11,409+ (since 2023), forex/crypto 1,750+ pairs (since 2009), futures 361K+ contracts (since 2017); "no survivorship bias" is a company claim ([homepage](../../raw/sources/2026-07-20-massive-homepage.md)). The blog index lists additions: financials endpoints (2025-10-22), Benzinga analyst ratings/earnings (2025-06-06), ETF Global constituents and fund flows (2026-01-07), SEC filings endpoints (2026-03-06), a Labor Market API (2026-03-23) and futures APIs (2026-05-28). Point-in-time handling is unverified.

## Delivery & access

REST and WebSocket APIs, S3-style flat files, JSON/CSV, client libraries for Python, JavaScript, Go and Java, and a remote MCP server (homepage, 2026-07-20). Business plan page lists flat files and streaming fair-market-value/minute aggregates; real-time exchange add-ons (Full Market $1,999/month, Cboe EDGX, Nasdaq Basic) and a 15-minute-delayed Full Market add-on ($499/month) are sold separately ([pricing](../../raw/sources/2026-12-11-massive-pricing.md)). The company claims co-location and under 20 ms latency (homepage; unverified independently). Pricing as of 2026-12-11:

| Plan | Price |
|---|---|
| Stocks Advanced (individual use only) | $199/month |
| Stocks Business | $2,499/month |
| Enterprise | custom |

Annual billing saves 20%. No free tier is mentioned on the pricing pages fetched. Not found as sold through a listed aggregator.

## AI readiness

A remote MCP server exists; the blog describes a rewrite on 2026-03-30 with four composable tools, and earlier posts on use with GPT-5/Agent SDK and Claude ([rebrand and MCP](../../raw/sources/2026-07-20-massive-rebrand-mcp.md)). Licence: the Businesses ToS bars using the data to "train, fine-tune, or distill" ML/AI models unless an Order Form expressly permits it, and bars AI tools from using it for their own purposes; data given to an AI tool stays under the agreement. The ToS also allows derived models/analyses that do not contain the data, which sits in tension with the training bar ([terms](../../raw/sources/2026-12-11-massive-business-terms.md)).

## Traction

Customers named by the company: Google, Revolut, Robinhood and the SEC (2020 funding post); Google, Revolut, The Motley Fool, public.com, Gotrade and Stanford (homepage, 2026-07-20). No hedge-fund customers or AUM figures found. Inc 5000 rank #199 (2022). Company claims 3x revenue and user growth in the year to 2020-10 ([funding](../../raw/sources/2026-07-20-massive-funding.md)).

## Position

Developer-first US-centric API with institutional-style business and enterprise tiers, competing with Alpaca, Databento and other multi-asset APIs. Per the Businesses ToS, redistribution and data-feed substitution are barred, so it is a display/internal-use licence, not a redistributable one.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Funding history (seed 2019-06, Series A 2020) is consistent with an independent company; no ownership change found.
- Contradiction: the company /about page dates the Series A to September 2020 with Headline; the funding blog post dates it 2020-10-08 with e.ventures leading and Green Visor participating. The blog post is used here.
- Pricing pages show no free tier; the previous Polygon.io free tier, if any, is unverified.
- Latency and co-location claims are company-stated only.

## Sources

- [massive-funding](../../raw/sources/2026-07-20-massive-funding.md) (retrieved 2026-07-20; imported from the sibling wiki)
- [massive-homepage](../../raw/sources/2026-07-20-massive-homepage.md) (retrieved 2026-07-20; imported)
- [massive-rebrand-mcp](../../raw/sources/2026-07-20-massive-rebrand-mcp.md) (retrieved 2026-07-20; imported)
- [massive-pricing](../../raw/sources/2026-12-11-massive-pricing.md) (retrieved 2026-12-11)
- [massive-business-terms](../../raw/sources/2026-12-11-massive-business-terms.md) (retrieved 2026-12-11)

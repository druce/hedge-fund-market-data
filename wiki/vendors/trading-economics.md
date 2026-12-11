---
name: Trading Economics
slug: trading-economics
kind: vendor
aka: []
website: https://tradingeconomics.com/
company: null
parent_page: null
categories: [macro-economic]
subcategory: null
listed: true
status: independent
ownership_note: "No owner or investor named; investors page says the company is seeking capital (as of 2026-12-11)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Customers page logo filenames suggest Citadel, Point72, Millennium among others (inferred from image filenames, not captions), 2026-12-11"
asset_classes: [multi-asset]
data_types: [macro-economic, event-calendar, prices-delayed, fundamentals, news]
delivery: [api, streaming-feed, excel-add-in, python-sdk, mcp-server, web-app]
history_depth: "unverified (page says millions of rows of historical data; no range)"
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription, usage]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Widely used macro API and site with large customer-logo wall; hedge-fund use only inferred from logos; terms and owner unclear.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Macro-economic data service and API covering economic indicators, an economic calendar, market prices, company financials and proprietary forecasts for 196 countries, sold as subscriptions and API plans.

## Data & coverage

- Indicators: "20 Million indicators for 196 Countries" on the API page; the docs say "more than 15,000 series" (possibly different units; not reconciled). Both as of 2026-12-11.
- Economic calendar: around 1,600 events a month across 150+ countries (docs, 2026-12-11).
- Markets (currencies, stock indexes, commodities, bonds), company financials and news endpoints; forecasts from a proprietary macro model.
- Company says indicator data is based on official sources, not third-party providers.
- Point-in-time: a "Point in time" page exists under the calendar docs but is not described; history range and update cadence not stated.

## Delivery & access

REST API (JSON, CSV, HTML), streaming pages for calendar, markets, financials and news, Excel/Google Sheets/Tableau add-ins, a Python package on GitHub, and an MCP server. Not listed as carried by Bloomberg, FactSet, LSEG or marketplaces in anything cached. See [Macro & Economic Data](../categories/macro-economic.md).

## AI readiness

Offers an MCP server and ChatGPT/Claude integrations for live data in AI assistants (docs, 2026-12-11). Licence terms on AI use, training or RAG were not found; the website terms excerpt grants a "limited, personal, nontransferable, revocable license to analyse data".

## Traction

Customers page shows a logo wall; fetcher inferred names from image filenames (not captions), including Citadel, Point72, Millennium, Goldman Sachs, UBS, Morningstar. Treated as unconfirmed. Company says about 40% of revenue is subscriptions, about 40% API sales and about 20% advertising, and that it has been profitable since its first month (company claims, no figures).

## Position

Broad, low-friction macro and calendar feed with a large public web footprint; a cheaper alternative to [Haver Analytics](haver-analytics.md)-style curated databases, with less evidence of curation depth or vintage handling. Pricing is not published.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with sources: no owner or investor named, but ownership is not stated either.
- Indicator count contradiction: 20 million (API page) vs 15,000 series (docs).
- HQ contradictory in search results (Lisbon job listing vs CB Insights US); not on company pages, so left unverified.
- Hedge-fund customers inferred from logo filenames only.
- Redistribution, derived-data and AI-use terms not found; API licence terms unverified.
- Trial: 100,000 data points / 100 requests, no free tier described.

## Sources

- [API overview, about, pricing](../../raw/sources/2026-12-11-trading-economics-api-overview.md) (retrieved 2026-12-11)
- [Docs and customers](../../raw/sources/2026-12-11-trading-economics-docs-customers.md) (retrieved 2026-12-11)
- [Terms and investors](../../raw/sources/2026-12-11-trading-economics-terms-investors.md) (retrieved 2026-12-11)

---
name: Barchart
slug: barchart
kind: vendor
aka: [Barchart (incl. cmdty)]
website: https://www.barchart.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: independent
ownership_note: Private; no owner or parent named on company pages (2026-12-11)
verify_after: null
founded: 1995
hq: Chicago, IL
funding: unverified
hf_traction: unverified
asset_classes: [equities, options, futures, fx, crypto, funds-etfs, commodities]
data_types: [prices-realtime, prices-delayed, prices-historical, tick-order-book, options-analytics, fundamentals, corporate-actions, news, commodity-prices, weather]
delivery: [api, streaming-feed, flat-files-sftp, excel-add-in, terminal-desktop]
history_depth: unverified
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [usage, enterprise]
free_tier: Limited evaluation API key reported by a third-party profile (not confirmed by Barchart)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: 1995-founded Chicago vendor with exchange-direct feeds and named brokerage clients (StoneX); no named hedge-fund clients found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Market-data and technology vendor (Chicago, founded 1995) selling OnDemand web APIs, Barchart Stream low-latency feeds, Market Replay historical quote/trade archives and the cmdty commodity front-end and data products, alongside the free Barchart.com retail site. It serves finance, media and commodity firms; the seed sheet row is "Barchart (incl. cmdty)" ([company](../../raw/sources/2026-12-11-barchart-company-and-services.md)).

## Data & coverage

Per the company site (2026-12-11): equities, futures, options, indexes, mutual funds/ETFs, rates, forex, crypto, physical commodities and commodity fundamentals; also grain indexes and forecasts, news feeds, company data and weather/geospatial data. Historical series are available as tick, minute bars or end-of-day through getHistory ([OnDemand](../../raw/sources/2026-12-11-barchart-ondemand-api.md)). Market Replay is described as a quote-and-trade archive "for point-in-time data across asset classes"; the page gives no depth or coverage dates, so `history_depth` and `point_in_time` stay unverified ([company](../../raw/sources/2026-12-11-barchart-company-and-services.md)). Futures options history is sold separately via API or file services. Exchange coverage list: unverified.

## Delivery & access

- **OnDemand APIs:** GET, POST and SOAP; XML, JSON or CSV; hosted on AWS with Equinix-based hosting for low-latency needs. getQuote returns real-time, delayed or end-of-day data; the FAQ notes some by-exchange queries are cached and "may be delayed by up to 20 minutes". An Event-Based API (REST/Socket.IO) is available on request.
- **Barchart Stream:** consolidated, compressed streaming feeds in the vendor's proprietary format, derived from direct exchange feeds.
- **Market Replay:** API (web services) or file delivery by FTP; Market Replay Enterprise offers bulk datasets.
- **Front ends:** cmdtyView, Excel add-in, producerView CRM.
- **Pricing:** usage-based, quoted per package; no price list published. A third-party profile reports a limited free evaluation key and that real-time exchange data carries separate exchange fees (unverified) ([secondary](../../raw/sources/2026-12-11-barchart-secondary-coverage.md)).
- Not found sold through a listed aggregator.

## AI readiness

Unverified. No MCP server, LLM-use clause or AI-specific licence terms were found in the pages reached; the terms of service and exchange agreement were not read. Structured JSON/CSV API output makes the data machine-readable, but that is not a licence statement.

## Traction

Named clients on Barchart's own pages (2026-12-11): StoneX (brokerage), Passiv, MarketBeat, Finscreener, Financial Content, Money.net, TraderVue, Hedgepoint Global Markets (uses cmdtyView), Gate39, Rapunzl, Quicken's Simplifi. These are brokers, fintech and media platforms; no hedge fund is named. The financial-services page lists a research/backtesting use case, and a CME vendor-directory listing reportedly tags hedge funds as an audience (seen only as a search summary, unverified). Company claim: 4M+ monthly active users on Barchart.com ([company](../../raw/sources/2026-12-11-barchart-company-and-services.md)). Trade press coverage of OnDemand dates to 2014 ([secondary](../../raw/sources/2026-12-11-barchart-secondary-coverage.md)).

## Position

Long-running independent supplier whose business is mostly embedding data in other firms' websites, apps and brokerage platforms, with a commodity/agri specialty (cmdty). For a fund it is a lower-cost route to futures, options and commodity data plus replay archives, rather than a terminal or a tick-database specialist. Compare with [Massive](massive.md) in developer APIs.

## Flags

- Ownership not stated on any company page reached; the seed sheet's "Independent (private; ownership unverified)" stands (per the seed sheet, 2026-12-11).
- No named hedge-fund or asset-manager client found; CME listing audience tags unverified.
- Free-tier and redistribution terms come from a third-party profile only; Barchart's terms of service and exchange agreement were not read.
- The cmdty brand was launched 2017 and replaced the Commodity Research Bureau branding in 2019 per a search summary only; not cached.

## Sources

- [OnDemand API pages](../../raw/sources/2026-12-11-barchart-ondemand-api.md) (retrieved 2026-12-11)
- [Company and services](../../raw/sources/2026-12-11-barchart-company-and-services.md) (retrieved 2026-12-11)
- [Secondary coverage](../../raw/sources/2026-12-11-barchart-secondary-coverage.md) (retrieved 2026-12-11)

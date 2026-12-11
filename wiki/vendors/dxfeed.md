---
name: dxFeed
slug: dxfeed
kind: vendor
aka: []
website: https://dxfeed.com/
company: Devexperts
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: subsidiary
ownership_note: Subsidiary of Devexperts per dxFeed About page and Finance Magnates (2020-02-19), retrieved 2026-12-11
verify_after: null
founded: unverified
hq: Munich, Germany
funding: unverified
hf_traction: Stated target segment; joined oneZero network of 200+ participants incl. hedge funds (Finance Magnates, 2020-02); no named funds found
asset_classes: [equities, options, futures, fx, corporate-bonds, crypto, multi-asset]
data_types: [prices-realtime, prices-delayed, prices-historical, tick-order-book, options-analytics, reference-data, corporate-actions, news]
delivery: [api, streaming-feed, python-sdk]
history_depth: unverified
latency: [real-time, delayed]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Real multi-asset vendor with exchange and platform clients and awards; no named hedge fund customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Streaming and historical market-data vendor offering normalized real-time and delayed multi-asset data, reference data and options analytics, run as a managed ticker plant. It is a subsidiary of Devexperts, headquartered in Munich per its About page (retrieved 2026-12-11) ([source](../../raw/sources/2026-12-11-dxfeed-about.md)).

## Data & coverage

- Asset classes: equities and ETFs, futures, options, indices, fixed income, forex, crypto, spot.
- Coverage: US, Canada, EU, Turkey, APAC, Brazil, Australia, global. Instrument count is company-claimed and inconsistent across pages (about 3.5 million on About; 2.5 million on Market Data per a search summary).
- Products: real-time and delayed data, historical data (Historical Data Services, Data Lake, Market Replay), aggregated data, ORCS aggregation, news feed, reference data (fundamentals, corporate actions, trading schedules), options analytics (Greeks, implied volatility).
- Point-in-time handling, history depth and tick-level specifics: unverified.

Source: [market data](../../raw/sources/2026-12-11-dxfeed-market-data.md).

## Delivery & access

APIs in Java, C and .NET, JavaScript and REST, Python and FIX; dxLink is offered as infrastructure-as-a-service. Cloud delivery and multiple points of presence are mentioned. Latency is described only as "very low latency" with no figure, so it is not scored. Pricing is not published (contact sales). Also reachable through the oneZero ecosystem for brokers (2020-02). No aggregator in the wiki's `available_via` list is shown to carry it.

## AI readiness

Unverified. dxFeed markets an AI product (SummerFox market intelligence), but no licence clause on LLM or agent use, and no MCP server, was found.

## Traction

Home-page client logos: TD, TastyTrade, Peak6, Extrade, Benzinga (retrieved 2026-12-11). Company claims about 6 million end-users and 200,000 simultaneous streaming clients. Hedge funds appear only as a target segment and as participants in oneZero's network (2020-02-19) ([source](../../raw/sources/2026-12-11-dxfeed-onezero.md)). No named hedge fund customers found.

## Position

Mid-sized independent-style feed and tick vendor aimed at brokers, platforms, prop firms and fintechs more than at buy-side research desks. Competes with other normalized-feed providers in [Real-Time, Tick & Derivatives](../categories/realtime-tick-derivatives.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent (Devexperts group)". Sources show subsidiary of Devexperts; status set to subsidiary. Page footer attributes the brands to "dxFeed Solutions IE Limited or its affiliates"; the exact legal parent chain is unverified.
- Founded year, funding and licence terms (redistribution, AI use): unverified.
- Instrument count differs between pages.

## Sources

- [Market data and home page](../../raw/sources/2026-12-11-dxfeed-market-data.md) (retrieved 2026-12-11)
- [About](../../raw/sources/2026-12-11-dxfeed-about.md) (retrieved 2026-12-11)
- [oneZero announcement, Finance Magnates](../../raw/sources/2026-12-11-dxfeed-onezero.md) (retrieved 2026-12-11)

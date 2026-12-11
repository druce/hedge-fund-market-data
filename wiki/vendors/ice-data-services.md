---
name: ICE Data Services
slug: ice-data-services
kind: product
aka: []
website: https://www.ice.com/market-data
company: Intercontinental Exchange (ICE)
parent_page: ice
categories: [realtime-tick-derivatives, terminals-platforms]
subcategory: normalized-feeds-tick-platforms
listed: true
status: subsidiary
ownership_note: 'Business of Intercontinental Exchange (NYSE: ICE); Fixed Income and Data Services segment, FY2025 revenue $2.4B per ICE release, 2026-02-05'
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: 'ICE-wide company claim: 37 of the top global hedge funds subscribe to ICE Data Services solutions (Dec 2022 statistic, per ICE brochure); no named funds found'
asset_classes: [multi-asset, corporate-bonds, munis, govt-bonds, cds, equities, futures, fx, commodities]
data_types: [evaluated-pricing, prices-realtime, prices-historical, tick-order-book, reference-data, corporate-actions, index-data, sentiment, alternative-data]
delivery: [streaming-feed, api, flat-files-sftp, cloud-share, terminal-desktop, excel-add-in, mcp-server]
history_depth: unverified
latency: [real-time, eod, intraday]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 5
rating_note: Listed parent, $2.4B segment revenue; ICE claims 37 of top global hedge funds as clients (2022)
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Enterprise market-data, evaluated-pricing, indices and reference-data business of Intercontinental Exchange, sold as the ICE Data Services / Fixed Income & Data Services offering. [ICE](ice.md) is listed (NYSE: ICE) and reported $2.4B of Fixed Income and Data Services revenue for FY2025 ([source](../../raw/sources/2026-12-11-ice-fy2025-results-segment.md)). The market-data page covers fixed income, derivatives pricing and analytics, ICE Indices, mortgage data, and sentiment datasets, delivered through feeds, APIs, desktop and web tools ([source](../../raw/sources/2026-12-11-ice-data-services-market-data-page.md)). In this wiki it is the umbrella row for the platform-level offer; fixed income pricing detail sits on [ICE Pricing & Reference Data](ice-pricing-reference-data.md) and exchange tick history on [NYSE TAQ](nyse-taq.md).

## Data & coverage

As of 2026-12-11 per ICE's pages:

- Evaluated pricing: end-of-day and continuous evaluated pricing (CEP) for fixed income, plus derivatives curves and volatility surfaces.
- Streaming and historical pricing across fixed income, equities, derivatives, FX, commodities and crypto; corporate-action-adjusted equity pricing.
- Reference data on 35M+ instruments (fundamentals, sectors, sanctions, corporate actions); 6,050+ fixed income indices (ICE BofA families).
- Sentiment and signals: ICE Signals & Sentiment (back-testable up to 5 years), Polymarket event-probability signals; mortgage analytics.
- The Consolidated Feed's source count and the Reddit-based signal are known only from a search snippet and stay unverified.

All figures are ICE's own ([hedge-fund page](../../raw/sources/2026-12-11-ice-data-services-hedge-funds-page.md)).

## Delivery & access

- ICE Consolidated Data Feed: streaming feed over the ICE Global Network; ICE Consolidated History: cloud archive of historical tick data.
- ICE Data API suite, desktop and web platforms, widgets ([market-data page](../../raw/sources/2026-12-11-ice-data-services-market-data-page.md)).
- File-based delivery, Snowflake, colocation and hosting ([hedge-fund page](../../raw/sources/2026-12-11-ice-data-services-hedge-funds-page.md)). Excel add-in and files for evaluated pricing per the earlier [brochure extract](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md).
- Whether it is listed on the Snowflake Marketplace as a listing was not confirmed, so `available_via` is empty. Sold directly by ICE.

## AI readiness

ICE's market-data page says an MCP connector lets users run queries and build agents in LLM workflows with ICE data; the hedge-fund page mentions "support for LLM-based workflows". No licence clause on AI/LLM use, training or RAG was found: `ai_use_terms` unverified.

## Traction

ICE's brochure (statistics as of December 2022, covering ICE Data Services as a whole) claims 48 of the top 50 global asset managers, 45 of the top 50 banks and 37 of the top global hedge funds subscribe to its data solutions ([source](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md)). These are company claims; no hedge fund is named on ICE's hedge-fund page.

## Position

Large listed incumbent whose data business spans pricing, indices, reference data and tick history, with a hedge-fund-specific page and a signals/sentiment layer. It overlaps [Bloomberg](bloomberg.md) and other terminal/enterprise data vendors mainly in fixed income pricing and reference data. Revenue split between data and non-data lines is reported at segment level only ($1,234M Fixed Income Data and Analytics; $722M Data and Network Technology, FY2025).

## Flags

- Ownership confirmed: ICE release is by Intercontinental Exchange (NYSE: ICE); the fetched release text did not itself use the "ICE Data Services" brand, so the brand-to-parent link rests on the ice.com market-data pages.
- Per the seed sheet (2026-12-11): "Product of ICE (NYSE: ICE)". Consistent with the above.
- Category: moved from terminals-platforms to realtime-tick-derivatives by the curator, 2026-12-11 (enterprise feeds and pricing rather than a terminal); terminals-platforms kept as secondary.
- The 37-of-top-hedge-funds figure is a 2022 company claim; the ranking source is not given.

## Sources

- [ICE market data page](../../raw/sources/2026-12-11-ice-data-services-market-data-page.md) (retrieved 2026-12-11)
- [ICE hedge-fund page](../../raw/sources/2026-12-11-ice-data-services-hedge-funds-page.md) (retrieved 2026-12-11)
- [ICE FY2025 results, segment](../../raw/sources/2026-12-11-ice-fy2025-results-segment.md) (retrieved 2026-12-11)
- [ICE Pricing & Reference Data factsheet extract](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md) (retrieved 2026-12-11, written for another page)

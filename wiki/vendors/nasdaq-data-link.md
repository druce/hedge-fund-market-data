---
name: Nasdaq Data Link
slug: nasdaq-data-link
kind: vendor
aka: [Nasdaq Data Link (formerly Quandl)]
website: https://data.nasdaq.com/
company: Nasdaq
parent_page: null
categories: [developer-apis, terminals-platforms]
subcategory: multi-asset-rest-apis
listed: true
status: subsidiary
ownership_note: 'Unit of Nasdaq (Nasdaq: NDAQ); Nasdaq announced the Quandl acquisition 2018-12-04 (per trade press; Nasdaq IR page not fetchable); renamed Nasdaq Data Link 2021-09-08 (search summary).'
verify_after: null
founded: unverified (Quandl, Toronto-based)
hq: unverified (Quandl was Toronto-based at acquisition)
funding: unverified
hf_traction: 'Quandl: 8 of the world''s 10 largest hedge funds and 14 of the 15 largest banks as users, per Nasdaq/trade-press claim at 2018-12 acquisition (Waterstechnology); no current figure'
asset_classes: [multi-asset]
data_types: [alternative-data, macro-economic, prices-historical]
delivery: [api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium]
free_tier: Free datasets plus an API-key free tier (50,000 calls/day per Nasdaq docs summary, 2026-12-11)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: Nasdaq-owned Quandl platform; 8 of top 10 hedge funds claimed at 2018 deal; current buy-side use and pricing not sourced.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Data marketplace and delivery platform from Nasdaq for financial, economic and alternative datasets, built on the Quandl platform Nasdaq bought in 2018. It is listed here as a row and also serves as an `available_via` channel for datasets distributed through it. It was renamed from Quandl to Nasdaq Data Link on 2021-09-08 (per search summary of the Nasdaq launch release; page not fetched).

## Data & coverage

- Third-party description: "millions of time-series datasets from over 400 sources"; start dates vary by dataset ([source](../../raw/sources/2026-12-11-nasdaq-data-link-platform.md), retrieved 2026-12-11).
- At the 2018 acquisition Quandl had more than 350 datasets, and Nasdaq merged its Analytics Hub (about 25 alternative datasets) into it ([source](../../raw/sources/2026-12-11-nasdaq-data-link-quandl-acquisition.md)).
- Asset-class and data-type fields above are broad characterisations from these descriptions; the current catalogue was not browsed. Point-in-time support: unverified.

## Delivery & access

- REST API with an API key; free datasets are usable without payment, premium datasets need a key and subscription (third-party docs and search summary of Nasdaq docs).
- Documented limits (search summary, 2026-12-11): anonymous 50 calls/day; free key 50,000/day; premium 720,000/day ([source](../../raw/sources/2026-12-11-nasdaq-data-link-api-pricing.md)).
- Nasdaq has described expanded cloud delivery in the 2021 launch release (headline only). Snowflake or other marketplace listings: unverified. Python/Excel clients: unverified.

## AI readiness

Unverified. No licence clause on LLM, training or RAG use was found; terms vary by dataset. Nasdaq publishes an `llms.txt` index of its docs (existence only; contents not read).

## Traction

At the 2018 acquisition, trade press reported more than 30,000 active monthly users, 14 of the 15 largest banks and eight of the world's 10 largest hedge funds as users (Quandl/Nasdaq claim, [source](../../raw/sources/2026-12-11-nasdaq-data-link-quandl-acquisition.md)). Quandl won Best Alternative Data Provider at the 2019 Inside Market Data awards. No post-2021 customer evidence was retrieved.

## Position

Low-friction entry point for quants: free and a la carte premium datasets under one API, backed by an exchange group. Distinct from terminals and enterprise platforms: it resells and hosts many third-party datasets rather than bundling a full terminal workflow. Pricing is per dataset, so cost depends entirely on what is bought.

## Flags

- Per the seed sheet (2026-12-11): "Product of Nasdaq (Nasdaq: NDAQ); ex-Quandl, acq. 2018". Acquisition now sourced to trade press; Nasdaq's own release was not fetchable (403/timeout).
- Acquisition price was undisclosed; a figure above $100 million was attributed to an unnamed source: unverified.
- Pricing, rate limits and free-tier details come from a search summary of Nasdaq docs, because docs URLs redirect to a 404 page for the fetcher. Re-check.
- Category: moved from terminals-platforms to developer-apis by the curator, 2026-12-11 (dataset marketplace / API); terminals-platforms kept as secondary.

## Sources

- [Quandl acquisition](../../raw/sources/2026-12-11-nasdaq-data-link-quandl-acquisition.md) (retrieved 2026-12-11)
- [Platform and rebrand](../../raw/sources/2026-12-11-nasdaq-data-link-platform.md) (retrieved 2026-12-11)
- [API access and pricing](../../raw/sources/2026-12-11-nasdaq-data-link-api-pricing.md) (retrieved 2026-12-11)

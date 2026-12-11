---
name: CME DataMine
slug: cme-datamine
kind: vendor
aka: []
website: https://www.cmegroup.com/market-data/datamine-historical-data.html
company: CME Group
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: exchange-direct-historical
listed: true
status: subsidiary
ownership_note: 'Product of CME Group Inc. (Nasdaq: CME per SEC EDGAR record, 2026-12-11)'
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: CME states hedge funds are among its data customers (Google Cloud case study, undated, covers CME data generally, not DataMine specifically); named DataMine customers unverified
asset_classes: [futures, options]
data_types: [prices-historical, tick-order-book, trade-reporting]
delivery: [api]
history_depth: Time & Sales and End-of-Day from 1982 or contract inception; BBO from 1999-12; Market Depth from 2005 (CME support wiki, 2026-12-11)
latency: [eod]
point_in_time: unverified
pricing_model: [subscription, usage]
free_tier: unverified
redistribution: non-display
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: Exchange of record for CME futures/options history back to 1982; hedge-fund use cited only generically for CME data
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Self-service historical market-data service from CME Group, the futures and options exchange operator, selling time-and-sales, order-book and end-of-day files for CME-group exchange products. CME Group is listed on Nasdaq (ticker CME) per its SEC EDGAR record ([source](../../raw/sources/2026-12-11-cme-datamine-cme-group-sec-and-cloud.md)). Part of CME Group's data services business, which a 2022 WatersTechnology profile describes as distributing through over 300 third-party distributors ([source](../../raw/sources/2026-12-11-cme-datamine-waterstech-awards-2022.md)).

## Data & coverage

Per CME's support wiki (retrieved 2026-12-11), six datasets ([source](../../raw/sources/2026-12-11-cme-datamine-ordering-faq.md)):

| Dataset | Start date (or contract inception, if later) |
|---|---|
| Time & Sales | 1982-01-01 |
| End-of-Day (only set with EFP volume) | 1982-01-01 |
| Top of Book (BBO) | 1999-12-01 |
| Market Depth | 2005-01-01 |
| Spread Data | 1999-01-01 |
| Block Trades | 2008-01-02 |

Options include calls and puts; underlying futures are bought separately. Contract months cannot be selected: a product order covers all months. Trade bundling changed over time (bundled before 2011, unbundled afterwards, consolidated by aggressor, price and instrument after MDP 3.0 in 2015), which matters for tick-level research. A 2022 article dates the DataMine Query API's own history to January 2014 ([source](../../raw/sources/2026-12-11-cme-datamine-waterstech-awards-2022.md)); how that squares with the 1982 start dates is `unverified`.

## Delivery & access

- The support wiki states "All data is received via API delivery"; a CME Group Login and API ID are required.
- Subscriptions run one or twelve months, with files delivered daily once available; weekly or monthly updates can be requested. A WatersTechnology 2022 profile describes the Query API as on-demand dataset licensing without monthly or annual subscriptions.
- Search snippets mention SFTP, S3 transfer and Google Analytics Hub routes; these were not confirmed from an opened source (`unverified`).
- Sold directly by CME. No third-party aggregator listing for DataMine was found (Snowflake, Databricks, LSEG searches returned nothing).
- Related: CME's real-time cloud feed via Google Cloud is a separate product, not DataMine.

## AI readiness

Unverified. No AI/LLM licence terms were found; cmegroup.com returned 403 to fetchers.

## Traction

- CME's Google Cloud case study says its data customers include banks, hedge funds, retail investors and crypto traders; it concerns CME data generally, not DataMine ([source](../../raw/sources/2026-12-11-cme-datamine-cme-group-sec-and-cloud.md)).
- No named DataMine buy-side customers found.

## Position

Primary source for CME-group futures and options history, with depth to 1982 that vendors reselling CME data typically derive from this same exchange data. Tick users compare it with normalized platforms such as [Databento](databento.md). Rated 4: exchange-of-record scale and long history, but hedge-fund use of DataMine itself is not evidenced.

## Flags

- Per the seed sheet (2026-12-11): "Product of CME Group (Nasdaq: CME)". Parent listing confirmed by SEC EDGAR record; ownership per CME Group, no `parent_page` exists in the wiki for CME Group.
- Source conflict: support wiki says trades "will remain bundled until further notice" but also describes unbundling after 2011 and consolidation after 2015.
- Pricing amounts not found (sales-contact; price list not retrieved).
- Redistribution: End-of-Day and Time & Sales redistributable externally only after vendor registration; BBO and Market Depth not redistributable. Page-level value set to `non-display` is a simplification; verify.

## Sources

- [DataMine ordering and datasets](../../raw/sources/2026-12-11-cme-datamine-ordering-faq.md) (retrieved 2026-12-11)
- [WatersTechnology 2022 awards profile](../../raw/sources/2026-12-11-cme-datamine-waterstech-awards-2022.md) (retrieved 2026-12-11)
- [CME Group listing, cloud context](../../raw/sources/2026-12-11-cme-datamine-cme-group-sec-and-cloud.md) (retrieved 2026-12-11)

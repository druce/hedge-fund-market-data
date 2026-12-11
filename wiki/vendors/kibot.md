---
name: Kibot
slug: kibot
kind: vendor
aka: []
website: https://www.kibot.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, funds-etfs, futures, fx]
data_types: [prices-historical, tick-order-book]
delivery: [flat-files-sftp, api]
history_depth: Daily since 1962; 1-minute since 1998; tick with NBBO since 2009 (homepage, 2026-12-11)
latency: [eod, periodic]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: Free daily EOD for covered US stocks and ETFs; sample intraday files for IBM, OIH, IVE, WDC (buy page, 2026-12-11)
redistribution: 'display-only: internal use only; resale and redistribution barred, two computers (terms, 2026-12-11)'
ai_use_terms: 'permitted: own copy may be processed with AI tools; trained models and signals saleable if raw data cannot be reconstructed (terms, 2026-12-11)'
available_via: []
direct: 'true'
rating: 2
rating_note: Long-running budget historical-file vendor; institutional invoicing claimed but no named buy-side customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Downloadable historical market-data files (tick, 1-minute and daily bars) for US stocks, ETFs, futures, forex and indexes, sold by Kibot. It sells fixed bundles, custom file orders and a monthly Premium subscription, and describes itself as built for institutional buyers ([homepage and pricing](../../raw/sources/2026-12-11-kibot-homepage-pricing.md), 2026-12-11). Company details (owner, HQ, founding) are not stated on the pages read.

## Data & coverage

- **Instruments:** site claims 82K+ instruments; the All Stocks & ETFs bundle lists 25,800+; 83 continuous futures contracts; 1,100+ forex pairs; indexes sold separately.
- **History:** daily since 1962, 1-minute since 1998, tick with NBBO since 2009 (homepage, 2026-12-11).
- **Adjustments:** a third-party comparison lists unadjusted, split and split+dividend variants ([comparison](../../raw/sources/2026-12-11-kibot-marketparquet-comparison.md)).
- **Survivorship:** per the same source, citing Kibot's FAQ, packages include many delisted and bankrupt companies but not every former index member. Point-in-time handling is not documented: unverified.
- **Schema:** headerless CSV, `Date,Time,O,H,L,C,V`; timestamps default to US Eastern.

## Delivery & access

Bulk CSV download, FTP, a free Windows "Kibot Agent" and an HTTP API; per the comparison source the full API is Premium-only and cheaper plans get end-of-day only. Bundles give one year of download access, with daily updates for 45 days then quarterly updates; Premium ($139/month) adds daily updates. Files are historical, not a live feed. No aggregator channel found. Pricing examples (2026-12-11): All Stocks & ETFs $990, All Intraday & Daily $2,400, Ultimate $4,800, custom orders from $19. Purchases go through FastSpring; invoices, PO and wire are available.

## AI readiness

No MCP server found. Terms ([terms](../../raw/sources/2026-12-11-kibot-terms.md), 2026-12-11) allow the licensee to process their own copy with AI tools and services, and to sell signals, predictions and trained models provided the data cannot be reconstructed from them. Redistribution is barred, and the data may not go to a third party running its own service on it. Use is limited to the licensee's internal use on two computers, which constrains shared agent platforms.

## Traction

No customers are named. The homepage mentions hedge funds, university procurement and finance teams as buyers its invoicing supports; that is a target-market statement, not evidence of use. Unverified.

## Position

A low-cost, one-time-purchase alternative for backtesting data, positioned below [Databento](databento.md) and exchange-direct sources on tooling and licence breadth. Daily history to 1962 and 1-minute to 1998 is deep for the price; licence is internal-use only.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Ownership, HQ and founding date not found on Kibot's pages; status `independent` is the seed-sheet value only.
- A forum snippet reports third-party criticism of intraday stock data quality (not fetched, unverified).
- Free-tier and EOD-subscription details beyond the buy page were not confirmed.

## Sources

- [homepage and pricing](../../raw/sources/2026-12-11-kibot-homepage-pricing.md) (retrieved 2026-12-11)
- [terms](../../raw/sources/2026-12-11-kibot-terms.md) (retrieved 2026-12-11)
- [third-party comparison](../../raw/sources/2026-12-11-kibot-marketparquet-comparison.md) (retrieved 2026-12-11)

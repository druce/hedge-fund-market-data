---
name: OptionMetrics
slug: optionmetrics
kind: vendor
aka: []
website: https://optionmetrics.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: options-analytics
listed: true
status: acquired-pending
ownership_note: Reported sold by Leeds Equity Partners to Equality Asset Management; completion announced 2026-08-05 (Leeds release via mirror; wire page not opened); founder/CEO David Hait reinvested
verify_after: 2027-01-31
founded: 1999 (per vendor landing page and Leeds release)
hq: New York City
funding: 'PE-backed: Leeds Equity Partners invested 2021, sold to Equality Asset Management 2026-08-05; terms undisclosed'
hf_traction: unverified
asset_classes: [equities, options, futures]
data_types: [options-analytics, prices-historical, corporate-actions]
delivery: [flat-files-sftp, cloud-share]
history_depth: US options from January 1996 (2026-12-11); Europe from 2002 per WRDS
latency: [eod, intraday]
point_in_time: unverified
pricing_model: [unverified]
free_tier: 'unverified: sample data available for internal evaluation only'
redistribution: 'unverified: sample terms bar redistribution, external sharing and commercial use; full licence not seen'
ai_use_terms: unverified
available_via: [snowflake-marketplace, crsp-wrds]
direct: 'true'
rating: 4
rating_note: Academic and industry standard for historical options data since 1996; 300-350+ institutions claimed; no named hedge funds found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Historical options and futures-options database provider (IvyDB) covering end-of-day prices, implied volatilities and Greeks for US and international listed options. New York City-based; the vendor says it has served the market since 1999 ([homepage](../../raw/sources/2026-12-11-optionmetrics-homepage.md)). Also sells IvyDB TradeFlow, DividendView and Woodseer dividend forecasts.

## Data & coverage

- IvyDB US: every US exchange-traded equity and index option incl. ETFs and ADRs, 10,000+ underlyings, continuous from January 1996 (2026-12-11, [homepage](../../raw/sources/2026-12-11-optionmetrics-homepage.md)).
- Other databases: Europe (from 2002 per WRDS), Asia-Pacific (Hong Kong, Japan, Taiwan, South Korea, Australia), Canada, ETF options, global indices, IvyDB Futures (US and European futures options) ([Snowflake and WRDS](../../raw/sources/2026-12-11-optionmetrics-snowflake-wrds.md)).
- IvyDB US intraday: snapshots at 10:00, 14:00 and 15:45 ET (Hedgeweek, 2026-08-13). TradeFlow offers 5- and 30-minute snapshots per the homepage.
- Point-in-time handling: unverified. A daily patch file carries corrections.

## Delivery & access

Zipped text files in a relational structure loaded into the customer's own database, plus a daily patch file; also on Snowflake for customers with their own Snowflake licence ([homepage](../../raw/sources/2026-12-11-optionmetrics-homepage.md), [Snowflake and WRDS](../../raw/sources/2026-12-11-optionmetrics-snowflake-wrds.md)). Academic access via WRDS, which lists IvyDB US (updated annually, last 2026-06-06) and Europe; see [CRSP / WRDS](crsp-wrds.md) and [Snowflake Marketplace](snowflake-marketplace.md). Sold direct; no prices published. A search result (not opened) mentions FTP and a "Genie" loader with IvyDB US 7.0 (2026-02-19).

## AI readiness

No MCP server or API found. No AI/LLM licence terms seen; the sample terms bar copying, redistribution and commercial use. Unverified.

## Traction

Vendor claims 300+ (landing page) to 350+ (homepage) financial and academic institutions; hedge funds and asset managers are named only as target audience, no customers named (2026-12-11). Widely carried by university libraries and WRDS (academic standard). Hedge-fund adoption is unverified.

## Position

Specialist historical options dataset, long-running and widely used in academic research and quant work, sitting in the options-analytics niche alongside exchange-direct and tick vendors. End-of-day and a few intraday snapshots, not tick-level. Rated 4 on longevity, category-standard status and institutional breadth, held below 5 by absent named buy-side customers.

## Flags

- Ownership: per the Leeds Equity release (2026-08-05, read via a Webull mirror; the Business Wire/PR Newswire pages returned 403) and an FOW headline, Leeds Equity completed the sale to Equality Asset Management. No primary page opened, so treat as reported-closed; EAM site unchecked ([ownership](../../raw/sources/2026-12-11-optionmetrics-ownership.md)).
- Customer count differs between pages (300+ vs 350+).
- Seed sheet said "Independent"; contradicted by the sale record above (and earlier Leeds ownership from 2021).

## Sources

- [Homepage and IvyDB US page](../../raw/sources/2026-12-11-optionmetrics-homepage.md) (retrieved 2026-12-11)
- [Snowflake and WRDS](../../raw/sources/2026-12-11-optionmetrics-snowflake-wrds.md) (retrieved 2026-12-11)
- [Ownership](../../raw/sources/2026-12-11-optionmetrics-ownership.md) (retrieved 2026-12-11)

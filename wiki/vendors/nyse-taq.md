---
name: NYSE TAQ
slug: nyse-taq
kind: product
aka: []
website: https://www.nyse.com/market-data/historical
company: Intercontinental Exchange (ICE)
parent_page: ice
categories: [realtime-tick-derivatives]
subcategory: exchange-direct-historical
listed: true
status: subsidiary
ownership_note: NYSE market-data product of Intercontinental Exchange (ICE); NYSE documents carry ICE copyright (2022 fact sheet, 2026 price sheet), 2026-12-11
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [tick-order-book, prices-historical, trade-reporting]
delivery: [flat-files-sftp, cloud-share]
history_depth: 1993-present (milliseconds timestamps from 2003-10-24; nanoseconds on later files), per price sheet 2026-10
latency: [eod]
point_in_time: unverified
pricing_model: [subscription]
free_tier: none stated; sample data on NYSE FTP (per spec)
redistribution: unverified
ai_use_terms: unverified
available_via: [crsp-wrds]
direct: 'true'
rating: 4
rating_note: Exchange-sourced consolidated-tape history since 1993, standard for US equity tick research; buy-side use not documented.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Historical and next-day US equity trade-and-quote files built from the consolidated tape (CTA and UTP SIPs), sold by NYSE, part of [ICE](ice.md). Daily TAQ covers all issues traded on NYSE, Nasdaq and regional exchanges, one trading day per file set, with history back to 1993 ([fact sheet](../../raw/sources/2026-12-11-nyse-taq-fact-sheet.md)). NYSE also sells venue-specific "TAQ" products (NYSE, Arca, American, National, Texas) under the same name; this page is mainly about Daily TAQ.

## Data & coverage

- Files: Trades, Quotes, NBBO, Master, Limit-up/Limit-down trade and quote admin files, CTA and UTP admin messages ([fact sheet](../../raw/sources/2026-12-11-nyse-taq-fact-sheet.md)).
- Trades and quotes start 1993-01-01; NBBO 2003-09-10; LULD files 2013-04-08 (spec v3.3, 2020-05-20). Millisecond timestamps from 2003-10-24; the 2022 fact sheet says "time-stamped to the nanoseconds on a T+1 basis" (the spec dates nanosecond SIP timestamps from 2016-2017 onward) ([client spec](../../raw/sources/2026-12-11-nyse-taq-client-spec.md)).
- Scale per day (spec estimate): about 25 million trades and 682 million quotes; quotes about 17 GB gzip-compressed.
- Venue-specific TAQ products on the 2026-10 price sheet are separate, single-exchange products, for example NYSE Integrated Feed from 2015-12-07 and OpenBook from 2002-01-24 ([pricing](../../raw/sources/2026-12-11-nyse-taq-pricing.md)).
- Equities only for Daily TAQ; NYSE lists separate TAQ bond, short-sale and options volume products (names only, not researched here).

## Delivery & access

- Files are downloaded by SFTP from the NYSE Managed File Transfer site, gzip-compressed; SFTP is required for transport per spec v3.3. The fact sheet also lists AWS and "other 3rd parties"; NYSE's historical page carries an "available via AWS Cloud" heading ([client spec](../../raw/sources/2026-12-11-nyse-taq-client-spec.md)).
- Typical availability, US Eastern, per spec estimates: trades 8:30 PM, quotes 9:00 PM (deadline 2:00 AM), so next-day for research, not intraday.
- [CRSP / WRDS](crsp-wrds.md) lists the Daily TAQ product (from 2003-09-10) and millisecond TAQ products; WRDS is mainly an academic channel and refers pricing to NYSE data sales.
- Not seen carried by Bloomberg, FactSet, LSEG or Snowflake in the cached sources.

## AI readiness

Unverified. The NYSE data policies and contract pages were not readable; no clause on LLM, training or agent use was found. No MCP server found.

## Traction

hf_traction is unverified: no named hedge-fund customers found. The fact sheet lists backtesting and quantitative-model use cases. Academic use is documented through WRDS.

## Position

A source-of-record dataset for US equity tick history rather than a competitor to real-time vendors. Priced as a flat subscription: Daily TAQ is $3,800 per month with a 12-month minimum, including 12 months of back history and $500 per extra data month; one-time back-history purchase is $3,800 per month for the first 12 months then $500 ([pricing](../../raw/sources/2026-12-11-nyse-taq-pricing.md), sheet dated 2026-10). Alternatives for the same job include exchange-direct and normalized tick vendors in the [category](../categories/realtime-tick-derivatives.md).

## Flags

- Ownership: NYSE and ICE copyright on the cached documents supports the ICE parent; no separate ownership filing cached. Per the seed sheet: "Product of ICE (NYSE: ICE)".
- Usage, display and redistribution terms were not readable (linked "Data Policies, Contracts & Guidelines" page); `redistribution` and `ai_use_terms` stay unverified.
- Fact sheet (2022) and client spec (2020) may be older than current delivery details; the price sheet is dated 2026-10.
- Academic pricing is separate and not published.

## Sources

- [Daily TAQ fact sheet](../../raw/sources/2026-12-11-nyse-taq-fact-sheet.md) (retrieved 2026-12-11)
- [Historical market data pricing, 2026-10](../../raw/sources/2026-12-11-nyse-taq-pricing.md) (retrieved 2026-12-11)
- [Client spec v3.3 plus NYSE and WRDS pages](../../raw/sources/2026-12-11-nyse-taq-client-spec.md) (retrieved 2026-12-11)

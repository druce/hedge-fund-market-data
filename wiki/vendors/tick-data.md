---
name: Tick Data
slug: tick-data
kind: vendor
aka: []
website: https://www.tickdata.com/
company: OneMarketData (OneTick)
parent_page: onetick
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: subsidiary
ownership_note: Wholly owned subsidiary of OneMarketData since 2015 (acquisition announced 2015-11-03; OneMarketData merged with KX, announced 2025-09-15)
verify_after: null
founded: 1984 (per company site, via search summary)
hq: Hoboken, NJ, US
funding: unverified
hf_traction: Client types only (asset managers, investment banks, prop traders, universities), company description 2015-11-03; no named funds
asset_classes: [equities, futures, options, fx]
data_types: [tick-order-book, prices-historical, corporate-actions]
delivery: [flat-files-sftp, api, python-sdk]
history_depth: US equities Level I tick from 1993-01-01; NBBO from 2004-01-01 (other products unverified)
latency: [eod]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Long-running historical tick vendor (since 1984, per company) with OneTick parent; no named buy-side customers found
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Historical intraday market-data vendor selling cleaned tick and minute-bar history for equities, futures, options, FX and cash indices, with its own TickWrite software for building custom time series. Tick Data, LLC (Hoboken, NJ) is a wholly owned subsidiary of OneMarketData, the maker of [OneTick](onetick.md).

## Data & coverage

- Asset classes listed on the homepage: equities, futures, options, forex, cash indices; markets across the Americas, Europe, Africa, Asia and Australia (as of 2026-12-11).
- US equities: all NYSE, AMEX, NASDAQ and other CTA-participant listings, including inactive symbols. Level I quotes and trades tick-by-tick from 1993-01-01; NBBO quotes and one-minute quote bars from 2004-01-01. Timestamps are microsecond since 2015-09-01 (milliseconds earlier).
- Optional adjustment for splits, dividends and spin-offs; Ticker Mapping links symbols across changes; out-of-sequence and cancelled trades filtered by default.
- History depth for futures, options, FX and non-US markets: unverified (not read).
- Point-in-time status: unverified.

## Delivery & access

TickWrite 7 (Windows/Linux, local or cloud), TickWrite Web, TickAPI (data on demand), and Deep History Data files delivered locally or in the cloud. Files are zipped comma-delimited ASCII, with a daily update subscription for US equities. Sold directly; no aggregator listing found. Pricing is not published on the pages fetched, so `pricing_model: subscription` rests on the "daily update subscription" wording only. See [source](../../raw/sources/2026-12-11-tick-data-homepage.md).

## AI readiness

Unverified. No licence terms on redistribution or AI/LLM use were read; no MCP server or AI offering found.

## Traction

The 2015 acquisition release describes clients as large investment banks, asset managers, proprietary traders and universities using the data for back-testing, risk and execution modelling, post-trade analysis and academic research (company description, 2015-11-03). No named customers found.

## Position

Specialist for historical tick data used in back-testing, positioned on cleaned data plus its own tooling. Competes with exchange-direct and normalized tick sources in [Real-Time, Tick & Derivatives](../categories/realtime-tick-derivatives.md). Since 2015 it has supplied OneTick's historical intraday equities, futures and reference content (per the 2025-09-15 KX/OneTick release), so the parent's platform and this data sit in one group.

## Flags

- Ownership chain: OneMarketData acquired Tick Data (announced 2015-11-03; WatersTechnology via search summary says closed 2015-10-30; the seed sheet says 2015-10). Confirmed by the acquirer-side release. See [source](../../raw/sources/2026-12-11-tick-data-onemarketdata-acquisition.md).
- OneMarketData merged with KX, announced 2025-09-15 as completed in the Business Wire release; the tickdata.com homepage still says "subsidiary of OneMarketData". Whether Tick Data now sits under the KX brand is unverified. See [source](../../raw/sources/2026-12-11-tick-data-kx-onetick-merger.md).
- Founding year 1984 and 2005 sale to Penson Worldwide come from a search summary of the company site, not an opened page.
- No pricing, redistribution or AI terms found.

## Sources

- [homepage and US equities product](../../raw/sources/2026-12-11-tick-data-homepage.md) (retrieved 2026-12-11)
- [OneMarketData acquisition](../../raw/sources/2026-12-11-tick-data-onemarketdata-acquisition.md) (retrieved 2026-12-11)
- [KX and OneTick merger](../../raw/sources/2026-12-11-tick-data-kx-onetick-merger.md) (retrieved 2026-12-11)

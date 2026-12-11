---
name: OneTick
slug: onetick
kind: parent
aka: [OneTick (OneMarketData / KX)]
website: https://www.onetick.com/
company: OneMarketData, LLC (merged with KX, 2025-09)
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: pe-owned
ownership_note: OneMarketData, LLC (owner of OneTick) merged with KX on 2025-09-15 per the company press release; KX was acquired by TA Associates in 2025-07 (per the same release). Tick Data is a wholly-owned subsidiary since 2015-10.
verify_after: null
founded: 2004 or 2005 (sources conflict)
hq: New York, NY (release dateline); offices NY/NJ, London, Chicago, Yerevan per search summary
funding: unverified
hf_traction: Tudor Investment Corp rolling out OneTick (WatersTechnology, 2011-06); unnamed large NY hedge fund on OneTick Cloud since 2024, Tick History since 2019 (KX case study, undated); Citadel Securities CTO quoted in merger release (2025-09); company claims 130+/160+ clients (undated)
asset_classes: [equities, options, futures]
data_types: [tick-order-book, prices-historical, prices-realtime, reference-data, corporate-actions]
delivery: [api, python-sdk, flat-files-sftp, mcp-server, streaming-feed]
history_depth: Cloud data back to 1970; up to 30 years of trades, quotes and 1-minute bars (KX product page, 2026-12-11)
latency: [eod, real-time]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: 30-day free trial (KX product page, 2026-12-11)
redistribution: 'unverified: content entitlements system tracks usage; terms not stated'
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: Long-running tick database vendor, merged into KX (TA-backed); hedge-fund evidence dated or anonymous.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Tick-data management and analytics platform, plus a cloud historical tick-data service, for trading firms, banks and asset managers. OneTick (from OneMarketData, LLC) captures, stores and queries tick data and runs real-time event processing, surveillance and transaction-cost analysis. It is also the parent of the historical tick-data vendor [Tick Data](tick-data.md), and since 2025-09 it is part of KX.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| OneTick Tick Analytics Platform | [Real-time, Tick & Derivatives](../categories/realtime-tick-derivatives.md) | Software for tick collection, storage, streaming analytics and visualization (company description) | Yes (this is the vendor) |
| OneTick Cloud / Market Data on Demand | same | Hosted historical tick, reference and corporate-action data; API, Parquet, MCP; equities, futures, options from 200+ markets | Yes |
| OneTick RegTech | same | Surveillance, best-execution and TCA (incl. point-in-time TCA API), hosted or deployed | Yes |
| [Tick Data](tick-data.md) | same | Historical intraday equities, futures and reference data; subsidiary since 2015-10 | Yes (own page) |

Third-party content: the merger release says OneMarketData's historical intraday equities, futures and reference data come from Tick Data, LLC. The KX product page names identifier mappings (CUSIP, SEDOL, Bloomberg) but no other third-party datasets. Underlying exchange feeds are described only as "direct and aggregated feeds", not named. No other third-party bundle is sourced.

## Data & coverage

As of 2026-12-11 the company describes: equities, futures and options from "200+ global markets", Level 1 and Level 2 tick data, storage of L1/L2/L3 data, trades, quotes and 1-minute bars, history "back to 1970" and "up to 30 years" (the page gives both figures without reconciling them), plus identifier mappings, corporate actions and earnings dates. Updates: "daily T+1 updates and selected real-time datasets". Point-in-time status of the data: unverified (the RegTech suite advertises a point-in-time TCA API, which is a different thing).

## Delivery & access

Sold directly: the platform is deployed software; the cloud service is a hosted subscription "sold by market center or symbol list", with a 30-day free trial and no published prices (KX product page, 2026-12-11). Access via REST, SQL, Python (Pandas and directed-graph APIs), Parquet and open-format files. Surveillance is offered hosted or deployed. Not seen on any aggregator in the cached sources. Latency figures are not stated.

## AI readiness

OneTick Cloud has an MCP server (endpoint `mcp.cloud.onetick.com/mcp`). Its listed tools are documentation search, coverage search, schema/field listing, holiday and trading-hours calendars and connection instructions, to help write SQL and Python against the cloud service. The page does not say it returns market data itself. Licence terms for LLM or agent use, training or RAG are not stated on the pages read: `unverified`.

## Traction

- Tudor Investment Corp. was rolling out OneTick for back-testing and strategy development in 2011 ([WatersTechnology, 2011-06-13](../../raw/sources/2026-12-11-onetick-traction.md)); current status unverified.
- A KX case study (undated, customer unnamed) describes a large New York hedge fund consolidating historical and real-time data on OneTick Cloud in 2024, having used Tick History since 2019.
- Citadel Securities' CTO is quoted in the 2025-09 merger release.
- Company claims of 130+ and 160+ clients appear on undated pages; logos include Campbell and Millburn (relationship unverified).
- Funding: not sourced.

## Position

A long-standing tick-database specialist, closer to [kdb+/KX](../categories/realtime-tick-derivatives.md) than to pure data vendors such as [Databento](databento.md); the 2025 merger puts the two main tick-analytics engines under one owner. Buy the platform for in-house tick storage and analytics; buy the cloud or [Tick Data](tick-data.md) for historical data without running infrastructure. Overlap of OneTick and KX products during integration is an open question for buyers.

## Flags

- KX–OneMarketData merger: the company release (2025-09-15) says "has merged" with no separate closing date; treated as completed on the company's word, no independent filing seen.
- KX acquired by TA Associates in 2025-07: stated only in passing in the release; not independently sourced here. `status: pe-owned` rests on that.
- Founding year conflict: 2004 (management page) vs 2005 (site header, Preqin).
- Tick Data acquisition close: WatersTechnology says 2015-10-30; some aggregators say 2015-11-03.
- Latency, redistribution, point-in-time and AI-use terms are unverified.
- Hedge-fund evidence is old (Tudor, 2011) or anonymous (KX case study).

## Sources

- [KX–OneTick merger release](../../raw/sources/2026-12-11-onetick-kx-merger.md) (retrieved 2026-12-11)
- [Products, cloud coverage and MCP](../../raw/sources/2026-12-11-onetick-products-cloud.md) (retrieved 2026-12-11)
- [Tick Data acquisition, founding year](../../raw/sources/2026-12-11-onetick-tick-data-acquisition.md) (retrieved 2026-12-11)
- [Traction evidence](../../raw/sources/2026-12-11-onetick-traction.md) (retrieved 2026-12-11)

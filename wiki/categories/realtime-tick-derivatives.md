---
name: Real-Time, Tick & Derivatives Data
slug: realtime-tick-derivatives
cluster: prices-trading
csv_label: Real-Time, Tick & Derivatives Data
vendor_count: 18
last_verified: 2026-12-11
---

## Definition

Low-latency feeds, tick and order-book history, and options/derivatives datasets and analytics.

## Landscape

### Exchange-direct historical data

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Cboe DataShop](../vendors/cboe-datashop.md) | E-commerce data store of Cboe Global Markets for historical and subscription market data, centred on US… | subsidiary | true | — | 4 |
| [CME DataMine](../vendors/cme-datamine.md) | Self-service historical market-data service from CME Group, the futures and options exchange operator,… | subsidiary | true | — | 4 |
| [Deutsche Börse Market Data + Services](../vendors/deutsche-borse-market-data-services.md) | Exchange market-data distributor and analytics unit of Deutsche Börse Group, selling proprietary Xetra and… | subsidiary | true | — | 4 |
| [NYSE TAQ](../vendors/nyse-taq.md) | Historical and next-day US equity trade-and-quote files built from the consolidated tape (CTA and UTP SIPs),… | subsidiary | true | [CRSP / WRDS](../vendors/crsp-wrds.md) | 4 |

### Normalized feeds & tick platforms

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [ICE Data Services](../vendors/ice-data-services.md) | Enterprise market-data, evaluated-pricing, indices and reference-data business of Intercontinental Exchange,… | subsidiary | unverified | — | 5 |
| [BMLL](../vendors/bmll.md) | Historical Level 1, 2 and 3 order-book data and analytics provider for equities, ETFs, futures and US… | pe-owned | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md), [Databricks Marketplace](../vendors/databricks-marketplace.md) | 4 |
| [Databento](../vendors/databento.md) | Market data platform selling normalized real-time and historical exchange data (order book, trades, bars) for… | independent | true | — | 4 |
| [OneTick](../vendors/onetick.md) | Tick-data management and analytics platform, plus a cloud historical tick-data service, for trading firms,… | pe-owned | true | — | 4 |
| [AlgoSeek](../vendors/algoseek.md) | Historical and real-time US tick-data vendor covering equities (SIP/TAQ), equity options (OPRA), futures and… | independent | true | — | 3 |
| [Barchart](../vendors/barchart.md) | Market-data and technology vendor (Chicago, founded 1995) selling OnDemand web APIs, Barchart Stream… | independent | true | — | 3 |
| [dxFeed](../vendors/dxfeed.md) | Streaming and historical market-data vendor offering normalized real-time and delayed multi-asset data,… | subsidiary | true | — | 3 |
| [Exegy](../vendors/exegy.md) | Low-latency market data infrastructure vendor selling FPGA-based ticker plants, feed handlers and normalized… | pe-owned | true | — | 3 |
| [FirstRate Data](../vendors/firstrate-data.md) | Seller of historical intraday market data (stocks, ETFs, options, futures, indices, FX, crypto) as… | independent | true | — | 3 |
| [Tick Data](../vendors/tick-data.md) | Historical intraday market-data vendor selling cleaned tick and minute-bar history for equities, futures,… | subsidiary | true | — | 3 |
| [Kibot](../vendors/kibot.md) | Downloadable historical market-data files (tick, 1-minute and daily bars) for US stocks, ETFs, futures, forex… | independent | true | — | 2 |

### Options analytics

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [OptionMetrics](../vendors/optionmetrics.md) | Historical options and futures-options database provider (IvyDB) covering end-of-day prices, implied… | acquired-pending | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md), [CRSP / WRDS](../vendors/crsp-wrds.md) | 4 |
| [ORATS](../vendors/orats.md) | Options analytics and data vendor selling smoothed implied-volatility surfaces, Greeks and derived indicators… | independent | true | — | 3 |
| [Unusual Whales API](../vendors/unusual-whales-api.md) | Options-flow and market-data API selling US options trades (tagged ask/bid/mid), NBBO quotes, dark pool,… | independent | true | — | 3 |

### Unassigned

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|

## Aggregator vs direct

As of 2026-12-11, all 16 vendors in this category sell direct. The question is how much of the data also reaches funds through a bundle, and the pages show little.

- **Exchange-of-record history is direct only.** [CME DataMine](../vendors/cme-datamine.md) (searches of Snowflake, Databricks and LSEG found no listing) and [Cboe DataShop](../vendors/cboe-datashop.md) (no aggregator listing found) are sold by the exchange owners themselves. [NYSE TAQ](../vendors/nyse-taq.md) is also sold by NYSE. Its one sourced secondary route is [CRSP / WRDS](../vendors/crsp-wrds.md), which lists Daily TAQ and millisecond TAQ and sends pricing to NYSE data sales. WRDS is mainly an academic channel. The page found no carriage by [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md) or [Snowflake Marketplace](../vendors/snowflake-marketplace.md).
- **Warehouse marketplaces carry only two vendors.** [BMLL](../vendors/bmll.md) is listed on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) (three datasets since early 2024) and on Databricks. The Databricks route rests on trade press describing marketplace notebooks, and the [Databricks Marketplace](../vendors/databricks-marketplace.md) listing page was not opened. [OptionMetrics](../vendors/optionmetrics.md) is on Snowflake for customers with their own Snowflake licence, and on WRDS for academic access ([CRSP / WRDS](../vendors/crsp-wrds.md)).
- **No direct-versus-bundled choice is sourced for the other 11 vendors.** [Databento](../vendors/databento.md), [OneTick](../vendors/onetick.md), [Tick Data](../vendors/tick-data.md), [AlgoSeek](../vendors/algoseek.md), [Barchart](../vendors/barchart.md), [dxFeed](../vendors/dxfeed.md), [Exegy](../vendors/exegy.md), [FirstRate Data](../vendors/firstrate-data.md), [Kibot](../vendors/kibot.md), [ORATS](../vendors/orats.md) and [Unusual Whales API](../vendors/unusual-whales-api.md) show no aggregator channel. [dxFeed](../vendors/dxfeed.md) is reachable through the oneZero broker ecosystem (2020-02), which is not one of the wiki's aggregators.
- **Nothing sourced for Bloomberg, FactSet, LSEG, S&P, AlphaSense or Nasdaq Data Link.** No page in this category records one of them reselling these datasets. The pages do not say whether those bundles carry equivalent tick or options history. That gap is open, not evidence of absence.
- **Ownership still matters to the buyer.** [NYSE TAQ](../vendors/nyse-taq.md) belongs to ICE per document copyright. [OneTick](../vendors/onetick.md) and [Tick Data](../vendors/tick-data.md) sit in one group, so a fund buying both is buying from one owner.

## How to evaluate

1. **Match the data layer to the job.** The category mixes four things: raw exchange history ([CME DataMine](../vendors/cme-datamine.md) from 1982, [NYSE TAQ](../vendors/nyse-taq.md) from 1993, [Cboe DataShop](../vendors/cboe-datashop.md)), normalized multi-venue tick and order books ([Databento](../vendors/databento.md), [BMLL](../vendors/bmll.md), [AlgoSeek](../vendors/algoseek.md)), modelled options analytics ([ORATS](../vendors/orats.md), [OptionMetrics](../vendors/optionmetrics.md)), and infrastructure ([Exegy](../vendors/exegy.md) ticker plants, [OneTick](../vendors/onetick.md) software). The pages say Exegy handles feeds you license from exchanges, so it is not a data licensor. Decide which layer you are buying first.
2. **Latency and delivery against your use.** Several are next-day files: [NYSE TAQ](../vendors/nyse-taq.md) (trades about 8:30 PM ET, quotes about 9:00 PM) and [FirstRate Data](../vendors/firstrate-data.md) (end-of-day refresh, no live data). Others stream: [Databento](../vendors/databento.md) (the homepage claims a median of 590 microseconds over public cloud) and [AlgoSeek](../vendors/algoseek.md) (real-time multicast or TCP with co-location). Latency is unstated for [dxFeed](../vendors/dxfeed.md), [Exegy](../vendors/exegy.md) and [OneTick](../vendors/onetick.md). Cboe's latency is `unverified`. Test against your own timetable.
3. **Venue and history coverage, with unreconciled counts.** [BMLL](../vendors/bmll.md) quotes 100+ to 150+ venues across its own pages, and history varies by venue. [Cboe DataShop](../vendors/cboe-datashop.md) gives 2004 and 2010 as start years for options history. [FirstRate Data](../vendors/firstrate-data.md) has inconsistent history claims. [AlgoSeek](../vendors/algoseek.md) is US only. Request samples for your symbols and dates. Point-in-time handling is `unverified` on every page.
4. **Licence scope: display, redistribution and internal use.** [Databento](../vendors/databento.md) and [ORATS](../vendors/orats.md) are internal-business-use licences. [CME DataMine](../vendors/cme-datamine.md) lets Time & Sales and End-of-Day be redistributed only after vendor registration, while BBO and Market Depth cannot be. [AlgoSeek](../vendors/algoseek.md) needs a separate licence for display or resale. [Kibot](../vendors/kibot.md) limits use to two computers. Live use may add exchange or OPRA fees (for example [ORATS](../vendors/orats.md) live endpoints and [AlgoSeek](../vendors/algoseek.md) streaming).
5. **AI and agent readiness, and what the terms actually say.** MCP servers exist at [OneTick](../vendors/onetick.md) (documentation and schema tools only, not market data), [FirstRate Data](../vendors/firstrate-data.md) (beta), [ORATS](../vendors/orats.md) (local CLI) and [Unusual Whales API](../vendors/unusual-whales-api.md) (130+ tools on Basic). Written AI terms are rarer: [Kibot](../vendors/kibot.md) permits AI processing of your own copy and sale of trained models if the data cannot be reconstructed, and [FirstRate Data](../vendors/firstrate-data.md) allows internal models but is silent on training. Get written confirmation from the rest.

## Adjacent categories

- [Market Data Terminals & Enterprise Data Platforms](terminals-platforms.md)
- [Developer Market-Data APIs](developer-apis.md)

## Flags

- **Pending or unconfirmed deals (2026-12-11):**
  - [OptionMetrics](../vendors/optionmetrics.md) is `acquired-pending`, `verify_after` 2027-01-31. A sale by Leeds Equity Partners to Equality Asset Management is reported complete (2026-08-05) from a mirror of the release. No primary page was opened, and the seed sheet's "Independent" is contradicted.
  - [BMLL](../vendors/bmll.md): Nordic Capital's 2025-10-27 release says "agreement to acquire". BMLL and trade press say it was acquired by 2026-04. No completion notice is sourced, and the status is `pe-owned` anyway. The reported value of about $250M is press-sourced.
  - [OneTick](../vendors/onetick.md): the OneMarketData and KX merger (2025-09-15) rests on the company's own release. KX's 2025-07 acquisition by TA Associates is not independently sourced. [Tick Data](../vendors/tick-data.md) still calls itself a subsidiary of OneMarketData, and its place under KX is unverified.
  - [Exegy](../vendors/exegy.md): the NovaSparks acquisition is sourced to Exegy's own release (2026-01-14), with trade-press corroboration only via search snippets. Marlin Equity's current control is not restated.
- **Ratings-evidence gaps:** [Cboe DataShop](../vendors/cboe-datashop.md), [NYSE TAQ](../vendors/nyse-taq.md), [CME DataMine](../vendors/cme-datamine.md), [OptionMetrics](../vendors/optionmetrics.md) and [BMLL](../vendors/bmll.md) are rated 4 on source-of-record standing or scale, with no named hedge-fund customer. [Databento](../vendors/databento.md) (rated 4) has mostly company-claimed fund evidence. [OneTick](../vendors/onetick.md) (rated 4) has fund evidence that is dated (Tudor, 2011) or anonymous. The 3-rated vendors have no named funds, or only old ones ([Exegy](../vendors/exegy.md): AQR, 2012).
- **Conflicting figures, none reconciled:** BMLL venue counts; Cboe options-history start year (2004 vs 2010); OptionMetrics customer count (300+ vs 350+); AlgoSeek client count (280+ vs 1,855+); FirstRate Data history claims, and its FAQ saying commercial use is permitted against licence text saying private use only; CME DataMine trade bundling statements; OneTick founding year (2004 vs 2005); Unusual Whales endpoint count (200+ vs 100+).
- **AI-use terms:** `unverified` on 14 of 16 pages. Only [FirstRate Data](../vendors/firstrate-data.md) and [Kibot](../vendors/kibot.md) state terms. No Databento, ORATS or Unusual Whales terms mention AI. Redistribution is also `unverified` for several (BMLL, NYSE TAQ, Barchart, dxFeed, Exegy, OneTick, Tick Data).
- **Pricing gaps:** [Databento](../vendors/databento.md) live-plan prices rest on a 2024-12 blog post. [CME DataMine](../vendors/cme-datamine.md) has no price list sourced. [OptionMetrics](../vendors/optionmetrics.md) and [FirstRate Data](../vendors/firstrate-data.md) have `pricing_model` set to `unverified`.
- **Marketplace evidence:** BMLL's Databricks listing is inferred from trade press, not from an opened listing page.
- **Possible mis-categorisation:** [Exegy](../vendors/exegy.md) calls itself infrastructure adjacent to the category, not a data licensor. No better category is sourced, so it stays here. [Barchart](../vendors/barchart.md) is multi-asset, with fundamentals, news and weather data types and an API-first model. [developer-apis](developer-apis.md) may fit it, but its page does not say so. [Unusual Whales API](../vendors/unusual-whales-api.md) is a retail-origin options-flow signal feed, with GEX signals. Its page calls it a signal feed to evaluate beside options data. Curator to decide.
- **Subcategory state:** `taxonomy.yaml` defines three subcategories, but the generated Landscape lists all 16 as Unassigned. The `subcategory` field on the vendor pages (BMLL's, for example) and the CSV Subcategory column are still empty.
- **Size:** 16 vendors, under the 20-vendor guideline. [Databento](../vendors/databento.md), [ORATS](../vendors/orats.md) and [OneTick](../vendors/onetick.md) pages record their own subcategory proposals.
- **Moved (curator, 2026-12-11):** [ICE Data Services](../vendors/ice-data-services.md) moved here from [Market Data Terminals & Enterprise Data Platforms](terminals-platforms.md); the prose sections above predate the move and do not yet discuss it.

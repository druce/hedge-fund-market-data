---
name: Cboe DataShop
slug: cboe-datashop
kind: vendor
aka: [Cboe DataShop / LiveVol]
website: https://datashop.cboe.com/
company: Cboe Global Markets
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: exchange-direct-historical
listed: true
status: subsidiary
ownership_note: 'Product of Cboe Global Markets (Cboe: CBOE); Cboe Holdings acquired Livevol, LLC in 2015 per Cboe release (2017-01-06)'
verify_after: null
founded: Livevol, Inc. 2009; DataShop 2016-2017 (per Cboe releases)
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [options, equities, futures, fx, funds-etfs]
data_types: [prices-historical, tick-order-book, options-analytics, index-data, trade-reporting]
delivery: [api, flat-files-sftp, streaming-feed]
history_depth: Options/equity/ETF history from 2004 per Cboe (2017); option quotes/EOD/trades from 2010, VIX values from 1992, FX trades from 2005 per FAQ
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription, usage]
free_tier: All Access API 14-day trial, 500 points/day, card required (2026-12-11); academic discount on select datasets
redistribution: 'redistribution-licensed: non-SIP data under separate redistribution pricing; SIP data from SIP providers'
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: Exchange-owned source of record for Cboe options/VIX history; buy-side use not named in cached sources.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

E-commerce data store of Cboe Global Markets for historical and subscription market data, centred on US options quotes, trades and end-of-day analytics, plus Cboe futures, index and FX data. It also hosts the LiveVol brand, which Cboe acquired in 2015 (per Cboe release, 2017-01-06). Buyers are quants, options traders, researchers and academics.

## Data & coverage

- Options: Option EOD Summary, Option Quotes, Option Trades, Open-Close Volume Summary, Enhanced US Options Trade-by-Trade Execution Detail. Futures: CFE Futures Trades. Indices: Cboe Global Indices Feed (1,600+ indices). Equities, ETFs and FX are listed as asset classes ([home](../../raw/sources/2026-12-11-cboe-datashop-home-and-history.md)).
- History: Cboe said in 2017 that options, equity and ETF data run from 2004 (some products to 1990 after absorbing the MDX historical business). The FAQ gives option quotes/EOD/trades from January 2010, VIX values from January 1992, FX trades from January 2005, with listed gaps ([FAQ](../../raw/sources/2026-12-11-cboe-datashop-faqs.md)). The two statements differ on options start year (2004 vs 2010); likely different datasets, unresolved.
- Implied volatility and Greeks are computed by Cboe with a binomial tree and discrete dividends. Point-in-time status: unverified.

## Delivery & access

- Direct from Cboe. Daily CSV files via SFTP (typically posted 12:05-3:00 a.m. ET next day, kept 30 days), downloads, and REST All Access APIs ([FAQ](../../raw/sources/2026-12-11-cboe-datashop-faqs.md)). A streaming Global Indices Feed is listed.
- All Access API (monthly, 2026-12-11): free trial 500 points/day for 14 days; Tier 3 $2,499 (1.25M points); Tier 4 $4,599 (4M points); overage per point ([API page](../../raw/sources/2026-12-11-cboe-datashop-all-access-api.md)). Live/delayed prices need separate SIP subscriptions.
- No aggregator listing found in cached sources.

## AI readiness

REST API exists; no MCP server or LLM-specific terms found. AI/derived-use terms are not addressed in the FAQ or API page; the LiveVol Platform and All Access API need separate usage agreements. Unverified.

## Traction

No named customers on the pages checked. Cboe says it serves institutional and individual traders, researchers and academics (search result summary of Cboe pages, not a cached customer list). Hedge-fund use unverified.

## Position

Primary-source options history from the exchange family that lists the largest US index options (SPX/VIX), so a natural comparison to [Databento](databento.md) and OPRA-derived vendors. Cboe-only venue coverage versus consolidated tape should be checked per dataset. Buy here for Cboe-specific data and options analytics; elsewhere for consolidated multi-venue tick.

## Flags

- Per the seed sheet (2026-12-11): "Product of Cboe Global Markets (Cboe: CBOE)". Ownership consistent with Cboe's 2017 release on Livevol; current Cboe corporate filing not cached.
- Options history start year differs between sources (2004 vs 2010).
- Redistribution and AI-use terms need the contract documents (not cached).
- Rating 4 reflects exchange-source standing; buy-side adoption not evidenced in cached sources.

## Sources

- [DataShop home and 2017 consolidation](../../raw/sources/2026-12-11-cboe-datashop-home-and-history.md) (retrieved 2026-12-11)
- [FAQs](../../raw/sources/2026-12-11-cboe-datashop-faqs.md) (retrieved 2026-12-11)
- [All Access API](../../raw/sources/2026-12-11-cboe-datashop-all-access-api.md) (retrieved 2026-12-11)

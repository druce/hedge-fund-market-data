---
name: FirstRate Data
slug: firstrate-data
kind: vendor
aka: []
website: https://firstratedata.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2017
hq: Chicago (founded); fully remote, US and Europe staff per 2026-12-11 About page
funding: small round from a family office and a seed-stage VC, amount unstated (2023)
hf_traction: 'Company claim only: audience listed as traders, hedge funds, academic institutions and AI teams (site, 2026-12-11); no named funds'
asset_classes: [equities, options, futures, fx, crypto, funds-etfs]
data_types: [prices-historical, tick-order-book, options-analytics, fundamentals, short-interest]
delivery: [flat-files-sftp, api, mcp-server, web-app]
history_depth: Stocks/ETFs from 2000; futures 2008; US indices 2005; FX 2010 (per site; tick and intraday depth statements inconsistent)
latency: [eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: two-week sample per ticker
redistribution: 'display-only: private use of Subscriber and affiliates; raw data may not be redistributed or resold; derivative works allowed'
ai_use_terms: 'permitted: may incorporate data into own models; licence text silent on AI/LLM training'
available_via: []
direct: 'true'
rating: 3
rating_note: Sold-direct historical intraday CSVs since 2017, hedge funds cited as audience; no named funds, small scale.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Seller of historical intraday market data (stocks, ETFs, options, futures, indices, FX, crypto) as downloadable CSV files, bought per ticker or as bundles. Founded in Chicago in 2017 by two traders; the site names traders, hedge funds, academic institutions and AI teams as its audience ([homepage](../../raw/sources/2026-12-11-firstrate-data-homepage.md)).

## Data & coverage

- Intraday OHLCV bars (1-minute to 1-day) plus tick data; options with bid/ask quotes and Greeks; fundamentals bundle (financials, earnings, short interest). Bundle sizes per the site: Stocks Complete 10,000+ tickers, ETF Complete 5000+, options 5800+ tickers, futures 130 most active, FX 70 majors, crypto 50 most active.
- History starts: stocks and ETF minute data 2000, futures 2008, US indices 2005, international indices 2007, FX 2010. The homepage also says intraday "15 years" and tick "10 years", which does not match its "25 Years" headline.
- Stocks and ETFs come unadjusted, split-adjusted and split-plus-dividend adjusted; futures as continuous series. Sources per the FAQ: exchanges where possible, enterprise vendors for delisted tickers, CBOE feed for options, four money-center banks for FX ([about/FAQ](../../raw/sources/2026-12-11-firstrate-data-about-faq.md)).
- Point-in-time status: unverified.

## Delivery & access

- Sold direct: zipped CSV download after purchase; API for bundles only. Not offered through any aggregator in the sources read (none cached).
- Pricing: one-time purchase with full history and one month of daily updates; optional updates about $99 per year per ticker or $59-119 per month per bundle (FAQ, 2026-12-11). Two-week sample per ticker.
- Daily end-of-day refresh, usually by about 11:30pm US Eastern. The company states it provides no live or streaming data.

## AI readiness

- Beta MCP server (included with the Fundamentals bundle; 60 requests per minute) works with Claude, ChatGPT, Cursor and VS Code; covers daily prices, financials, short interest and reference data ([license/AI/MCP](../../raw/sources/2026-12-11-firstrate-data-license-ai.md)).
- Licence: perpetual, worldwide, royalty-free; derivative works and incorporation into internal models allowed; raw data may not be redistributed or resold, or made available outside the organisation. The licence text does not mention AI or LLM training specifically.

## Traction

No named customers. Audience claim only (hedge funds among them), company-stated. Funding: self-funded to early 2023, then a small round from a family office and a seed-stage fund, amount not stated (recorded, not scored).

## Position

Low-cost, flat-file alternative for backtesting data, comparable in niche to [Databento](databento.md) on tick depth but with end-of-day delivery only and file-based purchase. Suits quant research and small funds; not a live feed or institutional-grade source of record.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the About page (self-funded, then a small round); status set to independent.
- Contradiction: the FAQ says commercial use is permitted, but the licence text says the data is "for the private use of the Subscriber only". Funds should get written confirmation.
- Homepage history claims ("25 Years", "15 years" intraday, "10 years" tick) are internally inconsistent.
- No hedge-fund customer named in any source.

## Sources

- [Homepage](../../raw/sources/2026-12-11-firstrate-data-homepage.md) (retrieved 2026-12-11)
- [About page and FAQ](../../raw/sources/2026-12-11-firstrate-data-about-faq.md) (retrieved 2026-12-11)
- [Licence, AI licensing and MCP pages](../../raw/sources/2026-12-11-firstrate-data-license-ai.md) (retrieved 2026-12-11)

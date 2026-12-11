---
name: Yahoo Finance
slug: yahoo-finance
kind: vendor
aka: [Yahoo Finance (yfinance, unofficial)]
website: https://finance.yahoo.com/
company: Yahoo
parent_page: null
categories: [developer-apis]
subcategory: unofficial-scraped
listed: true
status: pe-owned
ownership_note: Yahoo is Apollo-controlled per a 2021 deal report (Verizon kept 10%); not re-verified as of 2026-12-11
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, fx, crypto, funds-etfs, futures]
data_types: [prices-realtime, prices-delayed, prices-historical, news]
delivery: [web-app, python-sdk]
history_depth: unverified
latency: [real-time, delayed]
point_in_time: unverified
pricing_model: [free]
free_tier: unverified
redistribution: display-only
ai_use_terms: unverified
available_via: []
direct: 'false'
rating: 3
rating_note: Ubiquitous free quote source behind the unofficial yfinance library (26k GitHub stars); no licensed API and no fund adoption evidence.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Free consumer web quote and news portal whose unofficial data endpoints are scraped by the open-source `yfinance` Python library. The register row is for that route: "Yahoo Finance (yfinance, unofficial)". Yahoo's own help page lists the exchanges it covers and the third-party data providers behind its data ([source](../../raw/sources/2026-12-11-yahoo-finance-exchanges-providers.md)).

## Data & coverage

- Coverage is set by exchange: per Yahoo's help page (retrieved 2026-12-11), Nasdaq, TSX, Cboe Canada, Dow Jones and S&P indices are real-time; NYSE and Cboe indices, HKEX and Euronext Paris 15 minutes delayed; LSE, Tokyo and ASX 20 minutes; Shanghai, Shenzhen, NYMEX and SIX 30 minutes.
- Underlying providers named by Yahoo include ICE Data Services, Morningstar, Benzinga, [LSEG](lseg.md) Data and Analytics, [S&P Global](sp-global.md) Market Intelligence, ISS, Coinbase and CoinMarketCap.
- `yfinance` exposes tickers, history (dividend-adjusted by default), search, sector/industry and a screener ([source](../../raw/sources/2026-12-11-yahoo-finance-yfinance-github.md)). Fundamentals, estimates and history depth were not checked: `unverified`.

## Delivery & access

- No official, supported market-data API was found. `yfinance` (Apache-2.0) is not affiliated with or endorsed by Yahoo and calls Yahoo's public endpoints; it also has WebSocket streaming classes.
- Yahoo's formal developer API terms are revocable, bar income derived from the APIs without written permission, and leave rate limits to Yahoo ([source](../../raw/sources/2026-12-11-yahoo-finance-api-terms-and-ownership.md)). Whether they govern the endpoints `yfinance` uses was not established.
- Not sold through any aggregator in the vocab; `available_via` is empty.

## AI readiness

Unverified. No MCP server or AI-use clause found. The developer API terms are silent on AI training; they claim Yahoo's rights over API "output". The help page forbids redistribution.

## Traction

`hf_traction: unverified`. Evidence of scale is retail and developer use: `yfinance` had about 26.1k GitHub stars as of 2026-12-11. No fund or asset-manager adoption was sourced.

## Position

A zero-cost prototyping and research source. It carries no licence for redistribution or commercial use, no SLA, and the endpoints can change without notice, so it does not substitute for licensed feeds in production. Compare [Developer Market-Data APIs](../categories/developer-apis.md).

## Flags

- Per the seed sheet (2026-12-11): "Unofficial open-source library; data from Yahoo". Consistent with the sources above.
- Licensing: the library's README says the API is "intended for personal use only" and Yahoo says users "must not redistribute"; commercial fund use is a compliance question to put to Yahoo.
- Ownership (Apollo, 2021) is from a single dated press report; current ownership not re-verified.

## Sources

- [Exchanges and data providers](../../raw/sources/2026-12-11-yahoo-finance-exchanges-providers.md) (retrieved 2026-12-11)
- [yfinance GitHub README](../../raw/sources/2026-12-11-yahoo-finance-yfinance-github.md) (retrieved 2026-12-11)
- [API terms and ownership](../../raw/sources/2026-12-11-yahoo-finance-api-terms-and-ownership.md) (retrieved 2026-12-11)

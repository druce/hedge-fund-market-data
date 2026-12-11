---
name: Tiingo
slug: tiingo
kind: vendor
aka: []
website: https://www.tiingo.com/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2014 (per QuantConnect dataset page; Tiingo says only 'ten years ago')
hq: Alexandria, VA (company about page, 2026-12-11)
funding: unverified
hf_traction: 'Company claim relayed by QuantConnect: News API used by quant funds, hedge funds, pension funds; no named funds found (2026-12-11)'
asset_classes: [equities, funds-etfs, fx, crypto]
data_types: [prices-realtime, prices-historical, tick-order-book, fundamentals, news, corporate-actions]
delivery: [api, streaming-feed]
history_depth: EOD 30+ years; IEX intraday from 2017-08; fundamentals 5 years (Starter) or 15+ years (Power); news 3 months standard, up to 15 years on request (pricing and IEX pages, 2026-12-11)
latency: [real-time, eod]
point_in_time: unverified
pricing_model: [freemium, subscription, usage]
free_tier: 'Starter $0: 500 unique symbols/month, 50 requests/hour, 1,000/day, 1 GB/month; internal use only (pricing page, 2026-12-11)'
redistribution: 'display-only: listed plans are internal use only; separate redistribution packages (IEX page: $250/mo start-up, $500/mo enterprise) via sales'
ai_use_terms: 'unverified: terms page returned 403 and could not be read'
available_via: []
direct: 'true'
rating: 2
rating_note: Multi-year developer API with IEX feed and low-cost commercial plan; no named hedge-fund clients, claims only.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Developer API for end-of-day and real-time US equity, fund, forex and crypto prices, fundamentals and news, sold by Tiingo Inc. of Alexandria, VA. It offers a free individual tier, a $30 Power plan and a $50/month internal-commercial plan, with separate redistribution packages through sales. Hedge-fund use is claimed by the vendor's reseller listing, not documented by named funds.

## Data & coverage

- **Securities:** 110,836 global securities, of which 49,659 US and Chinese stocks and 61,177 ETFs and mutual funds; price history 30+ years ([pricing](../../raw/sources/2026-12-11-tiingo-pricing.md), 2026-12-11).
- **Real-time:** an IEX exchange feed (3,800-4,000 tickers quoted daily; IEX is about 4.5% market share, so thin names are enriched by a proprietary algorithm flagged in a `tngoLast` field), plus 24x5 consolidated and BOATS overnight products, forex and crypto ([IEX and docs](../../raw/sources/2026-12-11-tiingo-iex-docs.md)). IEX intraday history runs from 2017-08.
- **Fundamentals:** 30,505 stocks and 45,546 funds/ETFs, 5 years of history on the free plan and 15+ on Power; sold as an add-on supplied through a third-party provider.
- **News:** NLP-tagged news feed; 3 months queryable by default, up to 15 years for commercial clients on request.
- **Also:** dividends, splits, fund fees. Point-in-time handling and adjustment methodology are not documented on the pages read: unverified.

## Delivery & access

REST (JSON or CSV) and websockets; limits are per hour, per day and monthly bandwidth, with no per-minute or per-second caps ([docs](../../raw/sources/2026-12-11-tiingo-iex-docs.md)). Tiingo says it runs on Equinix Metal with a cross-connect to IEX at NY5 but publishes no numeric latency. Sold direct; no aggregator channel found. QuantConnect carries Tiingo data as a dataset ([about and third party](../../raw/sources/2026-12-11-tiingo-about-and-third-party.md)); that is not one of the tracked aggregators.

## AI readiness

No official MCP server found; Truthifi says none is published, and community servers exist on PyPI and GitHub with unverified maintainers (2026-12-11). The terms page returned 403, so the licence position on AI, LLM or RAG use is unverified. Listed plans bar displaying or sharing data with another person or organization, which would constrain agent outputs shared outside the licensee.

## Traction

Vendor claim, relayed on QuantConnect's dataset page: the News API is used by quant funds, hedge funds and pension funds. No named funds or asset managers found. The about page names no customers. The founder's bio cites a prior role at a quant hedge fund (MoneyShow, via search result). Funding unverified.

## Position

A low-cost developer API in the same tier as [Alpha Vantage](alpha-vantage.md), [Finnhub](finnhub.md) and [EODHD](eodhd.md), distinguished by a direct IEX feed and a published $50/month commercial plan. It positioned itself as an alternative after IEX Cloud closed on 2024-08-31 (Tiingo's own blog, promotional). Fits prototyping and secondary-source use; internal-use licensing means redistribution needs a separate package.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Tiingo Inc. is the copyright holder but no ownership or funding document was found.
- Terms of service at app.tiingo.com returned 403; redistribution and AI-use clauses rest on pricing-page statements only.
- IEX Cloud (named in the seed README, not a sheet row) is relevant here: Tiingo's blog says IEX Cloud closed 2024-08-31 (vendor claim, not primary-sourced here).
- Redistribution limit figures on the IEX page could not be mapped to plans; confirm with sales.

## Sources

- [pricing page](../../raw/sources/2026-12-11-tiingo-pricing.md) (retrieved 2026-12-11)
- [IEX product page and API docs](../../raw/sources/2026-12-11-tiingo-iex-docs.md) (retrieved 2026-12-11)
- [about page and third-party](../../raw/sources/2026-12-11-tiingo-about-and-third-party.md) (retrieved 2026-12-11)

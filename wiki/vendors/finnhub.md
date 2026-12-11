---
name: Finnhub
slug: finnhub
kind: vendor
aka: []
website: https://finnhub.io/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: New York, NY (per 2020-09-18 press release)
funding: unverified
hf_traction: Company claims hedge funds, mutual funds, investment banks as clients; no named funds found (own site and 2020 press release)
asset_classes: [equities, fx, crypto, funds-etfs, govt-bonds, corporate-bonds]
data_types: [prices-realtime, prices-historical, tick-order-book, fundamentals, estimates, ownership-holdings, filings, transcripts, news, sentiment, event-calendar, corporate-actions, alternative-data]
delivery: [api, streaming-feed, python-sdk]
history_depth: Bulk US tick/trade files from 1992-01, BBO from 1994-01; non-US from 2021-01; TRACE trades from 2002-07 (per pricing page data, 2026-12-11)
latency: [real-time, eod]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: Free plan for personal use only (company site, 2026-12-11); call limit unverified on page
redistribution: 'display-only: terms bar sharing data or derived results without written approval; plans are personal-use unless stated'
ai_use_terms: 'unverified: terms do not mention AI, ML or LLM use'
available_via: []
direct: 'true'
rating: 2
rating_note: Developer API with free tier; hedge-fund use only claimed, no named funds; terms restrict plans to personal use.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Developer API for stock, forex and crypto prices, company fundamentals, estimates and alternative data, sold to fintech builders and investors. It has a free personal-use tier and paid plans priced per data product. The company says its clients range from hedge funds to investment banks, but no named buy-side customers were found.

## Data & coverage

- **Market data:** real-time stock, forex and crypto APIs; the company site lists global exchanges, 10 forex brokers and 15+ crypto exchanges. A 2020 press release cites ActivFinancial and EDI as market-data partners ([about & partners](../../raw/sources/2026-12-11-finnhub-about-and-partners.md)).
- **Bulk history:** monthly downloadable files of trades, 1-minute OHLC and BBO. US trades from 1992-01 and BBO from 1994-01; Germany, LSE, TSX and Euronext from 2021-01; TRACE trades from 2002-07, all to 2026-10 ([pricing](../../raw/sources/2026-12-11-finnhub-pricing.md)).
- **Fundamentals and estimates:** standardized financials, financials as reported, ownership, dividends, price targets, recommendation trends, EPS and revenue estimates, IPO and earnings calendars (company site, undated).
- **Alternative and content:** earnings-call transcripts with audio from 2000, M&A, supply chain, real-estate pricing; filings and presentations announced on the pricing page, 2026-12-11.
- Point-in-time handling: unverified.

## Delivery & access

REST API plus websocket streaming; SDKs in Python, JavaScript, Ruby, PHP, Go and Kotlin (GitHub org, 2026-12-11). Sold direct; no aggregator channel found.

Pricing page data (2026-12-11) holds these price points, units and plan labels not shown: market data 49.99 to 199.99, fundamentals 50 and 200, estimates 75 and 200, ETF 500 and 1000, bond 99.99, economic 50, all-access 3500. A search snippet reports a free plan at 60 calls per minute and an all-in-one plan at $2500 per month; secondary sites disagree on lower tiers. Unverified. The terms add a 30 calls per second cap on top of plan limits ([terms](../../raw/sources/2026-12-11-finnhub-terms.md)).

## AI readiness

API and SDKs exist; no MCP server found in the GitHub org (2026-12-11). The terms say nothing on AI, ML, LLM use or training, so `ai_use_terms` stays unverified. The redistribution clause bars sharing data "or derived results" without written approval, which would matter for RAG outputs shared beyond the licensee.

## Traction

Company-stated: clients "ranging from hedge funds, mutual funds to investment banks and S&P companies"; 100,000+ users of its news feeds (2020 press release, self-reported). The site also cites academic users. No named funds or asset managers found. Funding unverified.

## Position

A low-cost developer API in the same tier as [Alpha Vantage](alpha-vantage.md) and [Financial Modeling Prep](financial-modeling-prep.md), notable for bulk tick history and transcripts. The terms make plans personal-use unless a business gets written approval, so a fund needs a negotiated licence. Institutional use looks like a prototyping or secondary source, not a system of record.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Not independently sourced; no ownership document found.
- Founding year 2018 appears only in a search snippet of a third-party profile; unverified.
- Plan names, call limits and billing periods could not be read: the pricing page is JavaScript-rendered. Re-check in a browser.
- Terms say personal-use plans cannot be used by any business, even internally, without written approval; business plan terms not found.

## Sources

- [pricing page data](../../raw/sources/2026-12-11-finnhub-pricing.md) (retrieved 2026-12-11)
- [terms of service](../../raw/sources/2026-12-11-finnhub-terms.md) (retrieved 2026-12-11)
- [about, GitHub and 2020 press release](../../raw/sources/2026-12-11-finnhub-about-and-partners.md) (retrieved 2026-12-11)

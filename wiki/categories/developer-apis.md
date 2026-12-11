---
name: Developer Market-Data APIs
slug: developer-apis
cluster: prices-trading
csv_label: Developer Market-Data APIs
vendor_count: 16
last_verified: 2026-12-11
---

## Definition

Self-serve REST/websocket APIs for prices and basic fundamentals, priced for developers and small funds.

## Landscape

### Multi-asset REST APIs

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Nasdaq Data Link](../vendors/nasdaq-data-link.md) | Data marketplace and delivery platform from Nasdaq for financial, economic and alternative datasets, built on… | subsidiary | true | — | 4 |
| [Alpha Vantage](../vendors/alpha-vantage.md) | Freemium REST API and spreadsheet add-on service for US-centric stock, options, FX, crypto, commodity,… | independent | true | — | 3 |
| [Financial Modeling Prep](../vendors/financial-modeling-prep.md) | Self-serve REST API for US and global equity prices, fundamentals, ratios, transcripts and 13F ownership… | independent | true | — | 3 |
| [Intrinio](../vendors/intrinio.md) | Developer-oriented US market-data platform selling equities, options, fundamentals, ETF, estimates and index… | independent | true | — | 3 |
| [Massive](../vendors/massive.md) | Multi-asset market-data API provider (US stocks, options, indices, currencies, futures) that rebranded from… | independent | true | — | 3 |
| [Twelve Data](../vendors/twelve-data.md) | Multi-asset market-data API (REST and WebSocket) covering stocks, forex, crypto, ETFs and funds, with basic… | independent | true | — | 3 |
| [Xignite](../vendors/xignite.md) | Cloud market-data API catalog covering real-time, historical, reference and fundamental data across asset… | acquired | true | — | 3 |
| [EODHD](../vendors/eodhd.md) | Low-cost developer API for global end-of-day, intraday and fundamental market data, sold by self-serve… | independent | true | — | 2 |
| [Finnhub](../vendors/finnhub.md) | Developer API for stock, forex and crypto prices, company fundamentals, estimates and alternative data, sold… | independent | true | — | 2 |
| [marketstack](../vendors/marketstack.md) | Self-serve REST API for end-of-day and intraday stock prices, splits, dividends and index data, sold by… | subsidiary | true | — | 2 |
| [Tiingo](../vendors/tiingo.md) | Developer API for end-of-day and real-time US equity, fund, forex and crypto prices, fundamentals and news,… | independent | true | — | 2 |
| [Valyu](../vendors/valyu.md) | Search and retrieval API that gives AI agents cited access to SEC filings, financial data, research papers… | independent | true | — | 2 |

### Broker & FX APIs

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md) | Foreign-exchange rates API from OANDA, an FX broker and data group, delivering spot, historical, average and… | subsidiary | true | — | 3 |
| [Alpaca Market Data API](../vendors/alpaca-market-data-api.md) | Developer market-data API from Alpaca, a US brokerage-infrastructure company, covering US equities and… | independent | true | — | 2 |

### Unofficial / scraped sources

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Yahoo Finance](../vendors/yahoo-finance.md) | Free consumer web quote and news portal whose unofficial data endpoints are scraped by the open-source… | pe-owned | false | — | 3 |
| [Stocksera](../vendors/stocksera.md) | Retail-oriented alternative-data aggregator and Python API client built around Reddit/WallStreetBets… | unverified | true | — | 1 |

### Unassigned

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|

## Aggregator vs direct

As of 2026-12-11, every vendor in this category is sold direct and none has a sourced aggregator route. All 15 pages have `available_via` empty. No page shows carriage through [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) or [Nasdaq Data Link](../vendors/nasdaq-data-link.md). The pages say so explicitly for [Financial Modeling Prep](../vendors/financial-modeling-prep.md), [Intrinio](../vendors/intrinio.md), [Twelve Data](../vendors/twelve-data.md), [EODHD](../vendors/eodhd.md), [Finnhub](../vendors/finnhub.md), [Tiingo](../vendors/tiingo.md), [Alpaca Market Data API](../vendors/alpaca-market-data-api.md) and [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md).

- **Self-serve, published prices:** [Alpha Vantage](../vendors/alpha-vantage.md) (premium from $49.99/month), [Intrinio](../vendors/intrinio.md) ($150/month Individual; Startup from $333/month; Enterprise from $1,250/month), [Massive](../vendors/massive.md) (Stocks Business $2,499/month), [Twelve Data](../vendors/twelve-data.md), [EODHD](../vendors/eodhd.md) and [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md) ($450/month and up) publish rate cards. [Financial Modeling Prep](../vendors/financial-modeling-prep.md) pricing comes from a third-party transcription dated 2026-10-28, because its own pages returned 403. [Finnhub](../vendors/finnhub.md) plan names and limits could not be read.
- **Licence is the real gate.** The cheap plans are mostly personal or internal-use. [Alpha Vantage](../vendors/alpha-vantage.md) treats use on behalf of a firm as commercial and needs a written agreement. [Finnhub](../vendors/finnhub.md) bars any business use of personal plans without written approval. [Tiingo](../vendors/tiingo.md) listed plans are internal-use only, with separate redistribution packages via sales. [Twelve Data](../vendors/twelve-data.md) individual plans are internal or personal, and client display needs a business plan. A fund should budget for the negotiated or business tier, not the headline price.
- **Wrappers and indirect sources:** [marketstack](../vendors/marketstack.md) resells US data from Tiingo and IEX, so it is a wrapper, not an original source. [Tiingo](../vendors/tiingo.md) data is also carried by QuantConnect, which is not one of the tracked aggregators.
- **No licensed route at all:** [Yahoo Finance](../vendors/yahoo-finance.md) has no official supported data API (`direct: false`). Fund use of the unofficial `yfinance` library is a compliance question for Yahoo. [Stocksera](../vendors/stocksera.md) appears dormant, and its hosted service may be unreachable.
- **Not clearly on offer as a separate product:** [Xignite](../vendors/xignite.md) now redirects to QUODD, and whether its APIs are still sold separately is unverified.

## How to evaluate

1. **Licence scope before price.** Check whether the plan allows commercial or firm use, internal use only, or display and redistribution. [Alpha Vantage](../vendors/alpha-vantage.md), [Finnhub](../vendors/finnhub.md), [Tiingo](../vendors/tiingo.md) and [Twelve Data](../vendors/twelve-data.md) default to personal or internal-use terms. [Massive](../vendors/massive.md) bars redistribution and data-feed substitution. [Intrinio](../vendors/intrinio.md) separates plans by display rights (Individual has none; Startup includes them). Ask for the business-tier terms in writing.
2. **AI and agent use terms.** Nearly every page has `ai_use_terms` unverified, so this is a negotiation point. [Massive](../vendors/massive.md) is the only page with explicit terms: training, fine-tuning or distilling on the data is barred unless an Order Form permits it. [Finnhub](../vendors/finnhub.md) bars sharing "derived results" without approval, which affects RAG outputs. MCP servers exist for [Alpha Vantage](../vendors/alpha-vantage.md), [Intrinio](../vendors/intrinio.md) (OAuth, scoped to entitlements), [EODHD](../vendors/eodhd.md), [Alpaca Market Data API](../vendors/alpaca-market-data-api.md) and [Twelve Data](../vendors/twelve-data.md). Having a server does not mean the licence permits LLM use.
3. **Coverage, history depth and point-in-time.** Depth is stated very differently (for example [Massive](../vendors/massive.md) stocks since 2003 and options since 2014, [Intrinio](../vendors/intrinio.md) US fundamentals back to 2006, [Tiingo](../vendors/tiingo.md) fundamentals 5 years on Starter). Point-in-time fundamentals are unverified on every page that covers fundamentals. Test with your own universe and backtest dates.
4. **Latency and exchange entitlements.** Real-time US data is usually an add-on or a paid tier ([Massive](../vendors/massive.md) exchange add-ons, [Alpha Vantage](../vendors/alpha-vantage.md) `entitlement=realtime`, [Twelve Data](../vendors/twelve-data.md) exchange add-ons). Latency claims are mostly company-stated: [Massive](../vendors/massive.md) says under 20 ms, and [Tiingo](../vendors/tiingo.md) publishes no numeric latency. Measure it yourself.
5. **Source of record and support.** Several pages say the data is not suited as a system of record. [EODHD](../vendors/eodhd.md) disclaims it. [Yahoo Finance](../vendors/yahoo-finance.md) has no SLA, and its endpoints can change without notice. [marketstack](../vendors/marketstack.md) is resold. Check upstream sources, SLAs and ownership, for example the [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md) ownership change to FTMO, closed 2025-12-01.

## Adjacent categories

- [Market Data Terminals & Enterprise Data Platforms](terminals-platforms.md)
- [Real-Time, Tick & Derivatives Data](realtime-tick-derivatives.md)

## Flags

- **Hedge-fund traction is unverified or only claimed for all 15 vendors (2026-12-11).** Customer names are company claims: [Intrinio](../vendors/intrinio.md) (Vanguard, Robinhood, RBC, ARK, Broadridge), [Massive](../vendors/massive.md) (Google, Revolut, Robinhood and others). [Finnhub](../vendors/finnhub.md) and [Tiingo](../vendors/tiingo.md) claim funds without naming any. This caps the ratings: eight vendors are rated 3, six are rated 2 and one is rated 1.
- **AI-use terms** are unverified for every vendor except [Massive](../vendors/massive.md), which restricts training. [Twelve Data](../vendors/twelve-data.md) is partly unclear: its terms do not mention AI, and it directs queries to legal.
- **Primary sources unreadable:** [Financial Modeling Prep](../vendors/financial-modeling-prep.md) pricing, terms, docs and about pages returned 403, so figures rest on a third-party transcription (2026-10-28). [Tiingo](../vendors/tiingo.md) terms returned 403. The [Finnhub](../vendors/finnhub.md) pricing page is JavaScript-rendered and its plan limits are unread. [marketstack](../vendors/marketstack.md) licence agreements were not retrieved, and only its v1 docs (legacy) were reviewed.
- **Conflicting figures, not reconciled:**
  - [Massive](../vendors/massive.md): Series A dated September 2020 (Headline) versus 2020-10-08 (e.ventures led).
  - [Twelve Data](../vendors/twelve-data.md): 500K+ instruments across 80+ exchanges versus 250+ exchanges, and conflicting founding years and legal entities.
  - [Valyu](../vendors/valyu.md): the docs state free credits but the pricing page states none, and the HQ differs by source.
  - [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md): real-time streaming versus five-second updates.
  - [Financial Modeling Prep](../vendors/financial-modeling-prep.md): founded 2016, 2018 or 2019, and conflicting HQs.
- **Ownership and status items:**
  - [Intrinio](../vendors/intrinio.md): CB Insights lists it as "Acquired" (2023-12) from a search snippet only. No primary source was found, so status stays independent.
  - [Xignite](../vendors/xignite.md): the QUODD acquisition was announced 2023-02-16 and is treated as done on the acquirer's own announcement. The brand redirects to quodd.com, so it may need a rename or `status: defunct`.
  - [Yahoo Finance](../vendors/yahoo-finance.md): Apollo control is from a single 2021 report and not re-verified.
  - [Alpha Vantage](../vendors/alpha-vantage.md): independent status and Nasdaq vendor-list status are unverified.
  - The `independent` status of [Finnhub](../vendors/finnhub.md), [Tiingo](../vendors/tiingo.md), [Twelve Data](../vendors/twelve-data.md) and [EODHD](../vendors/eodhd.md) rests on the seed sheet only.
  - The [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md) deal is closed (2025-12-01), so there is no pending flag.
- **Possible mis-categorisation:** [Valyu](../vendors/valyu.md) is an agent retrieval layer (search, filings and research with citations), which the page says competes with web-search APIs and MCP offerings more than with market-data feeds. `agent-platforms` or `research-qa` may fit better, so this is a curator decision. [Stocksera](../vendors/stocksera.md) is a social-sentiment and alt-data tool, so `alternative-data` or `news-sentiment` fits better. It is also possibly defunct: its domain redirects to a for-sale page and the status is left unverified. [Yahoo Finance](../vendors/yahoo-finance.md) is a consumer portal, kept here only through the unofficial library.
- **Category size:** 15 vendors, under the 20-vendor guideline, and the three approved subcategories are in use. Subcategory assignment is still unset on every vendor page (`subcategory: null`).
- **Register note:** [Tiingo](../vendors/tiingo.md) mentions IEX Cloud closing on 2024-08-31 (vendor claim, not primary-sourced). IEX Cloud has no page and belongs in `out-of-scope.md` once verified.
- **Moved (curator, 2026-12-11):** [Nasdaq Data Link](../vendors/nasdaq-data-link.md) moved here from [Market Data Terminals & Enterprise Data Platforms](terminals-platforms.md); the prose sections above predate the move and do not yet discuss it.

---
name: Free and low-cost stack
slug: free-and-low-cost-stack
kind: comparison
last_verified: 2026-12-11
---

**A small or new fund can cover filings, macro, short interest, futures positioning, identifiers and basic fundamentals from free public sources, and prices, news and AI research from low-cost APIs, but nearly every low-cost plan the wiki sourced is personal-use or internal-use only, and real-time data, securities lending, expert calls, sell-side research and deep point-in-time history still sit with enterprise vendors.**

All prices are list prices as stated on the linked vendor pages, dated 2026-12-11 unless noted. "Personal" or "internal" licences matter: a fund using data commercially usually needs a higher plan or a written agreement. Where a page says the licence is unverified, so does this page. For where the same datasets come bundled through [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md) or [LSEG](../vendors/lseg.md), see the wiki's aggregator comparison.

## 1. Prices and tick history ([developer APIs](../categories/developer-apis.md), [real-time and tick](../categories/realtime-tick-derivatives.md))

| Source | Free tier | Paid entry (monthly unless stated) | Licence limits |
|---|---|---|---|
| [Alpha Vantage](../vendors/alpha-vantage.md) | 25 requests/day | $49.99 to $249.99 by request rate | Personal, non-commercial; commercial use needs a written agreement |
| [Tiingo](../vendors/tiingo.md) | Starter $0: 500 unique symbols/month, 1,000 requests/day | $30 Power plan; $50 internal-commercial plan | Listed plans internal use only; redistribution packages start at $250/month via sales (IEX page) |
| [EODHD](../vendors/eodhd.md) | 20 calls/day, 1 year EOD history, 15-minute delayed live | $19.99, $29.99, $59.99, $99.99 | Commercial/B2B terms not retrieved (unverified) |
| [Twelve Data](../vendors/twelve-data.md) | Basic $0: 800 requests/day, internal non-display | Grow $29-$79; Pro $99-$229 | Individual plans personal or internal only; showing data to clients needs a business plan |
| [Financial Modeling Prep](../vendors/financial-modeling-prep.md) | Basic $0: 250 calls/day, end-of-day (third-party transcription, 2026-10-28) | $29 / $69 / $139 as transcribed | Licence terms unverified |
| [Marketstack](../vendors/marketstack.md) | 100 requests/month, EOD, 1 year, non-commercial | $9.99, $49.99, $149.99 | Free tier non-commercial |
| [Alpaca Market Data](../vendors/alpaca-market-data-api.md) | Basic: IEX-only equities, indicative options, 15-minute historical limit | Algo Trader Plus $99 (all US exchanges and OPRA) | Terms unverified |
| [Nasdaq Data Link](../vendors/nasdaq-data-link.md) | Free datasets; free key 50,000 calls/day (search summary of Nasdaq docs) | Per dataset | Depends on dataset |
| [Yahoo Finance (yfinance)](../vendors/yahoo-finance.md) | Free, unofficial scraping route | n/a | Help page forbids redistribution; whether API terms govern the endpoints was not established |
| [Databento](../vendors/databento.md) | $125 credits on signup, expire after 6 months | Historical per GB with no subscription; live Standard $199 (announced 2024-12) | Internal business use only; redistribution needs approval |
| [Kibot](../vendors/kibot.md) | Free daily EOD for covered US stocks and ETFs; a few sample intraday files | Bundles from $990 (All Stocks & ETFs); Premium $139/month | Internal use only; resale barred |
| [Massive](../vendors/massive.md) | None on pages fetched | Stocks Advanced $199 (individual use only); Business $2,499 | Business terms bar training or distilling models on the data |

Cheap tiers give delayed or end-of-day data. Real-time consolidated and full-depth feeds are priced as add-ons (Massive lists Full Market at $1,999/month) and carry exchange licences.

## 2. Fundamentals, estimates and transcripts

| Source | Free tier | Paid entry | Notes |
|---|---|---|---|
| [Koyfin](../vendors/koyfin.md) | Free plan: 2Y financials | $39 and $79 per month (individual plans) | No documented API or bulk delivery; point-in-time unverified |
| [TIKR](../vendors/tikr.md) | Free, U.S. only: 5Y financials, 90-day transcripts, 1Y estimates | Up to $119.95/month | Capital IQ-derived per homepage; no API documented |
| [ROIC.ai](../vendors/roic-ai.md) | Free: 5 req/min, 2 years, 2 quarters of transcripts | Individual $24, Professional $74 (billed annually); homepage shows $29 / $89 / $599 | Free and Individual personal use only; pricing pages disagree |
| [Fiscal.ai](../vendors/fiscal-ai.md) | API/MCP trial: 250 calls/day on 105 companies | Unverified here | Trial limited list |
| [Sharadar](../vendors/sharadar.md) | Free set: 30 Dow Jones companies | Subscription (amounts not stated here) | Personal-use licence; no feeds or APIs; commercial terms by contact |
| [Financial Datasets](../vendors/financial-datasets.md) | None; $20 one-time credits | Personal $200 (personal licence); Professional $1,000 (commercial licence) | Pricing page inconsistent on overage and caps |
| [Quartr](../vendors/quartr.md) | Free mobile app | Pro and API not published | Contact sales |
| [Zacks](../vendors/zacks-data.md), [Estimize](../vendors/estimize.md) | Estimize free for contributors | Feeds: none stated | Enterprise |

## 3. Filings and ownership ([SEC filings and ownership](../categories/sec-filings-ownership.md))

| Source | Cost | Notes |
|---|---|---|
| [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) | Free, no key; about 10 requests/second | Information may be copied or redistributed without SEC permission; latency under a second (Submissions) and under a minute (XBRL). Ownership-form and 13F access via these APIs is unverified |
| [XBRL US](../vendors/xbrl-us-api.md) | Free tools; database needs membership | Database access for private, non-commercial R&D; commercial providers asked to contact XBRL US |
| [sec-api.io](../vendors/sec-api-io.md) | Free: 100 calls total; Personal $49; Business $199 | Personal and Business internal use only; redistribution is Enterprise only |
| [WhaleWisdom](../vendors/whalewisdom.md) | Free: past 2 years of 13F | Standard $90 per quarter; Pro $150 per quarter | 13F only, quarterly and lagged |
| [Calcbench](../vendors/calcbench.md) | 2-week trial; free for CFA charterholders | Not published | Third-party price claims not used |
| [Last10K](../vendors/last10k.md) | Free plan, no downloads | Subscription | Terms bar scraping and data mining |

## 4. Macro, short interest, positioning and reference IDs

| Need | Source | Cost and cadence | Licence limits |
|---|---|---|---|
| Macro | [FRED](../vendors/fred.md) | Free; API key from a FRED account; ALFRED vintages for US data | Third-party series need owner permission for non-personal use; terms silent on AI |
| Short interest | [FINRA short interest](../vendors/finra-short-interest.md) | Free; twice monthly, published about 7 business days after settlement | Website terms: non-commercial personal or professional use, no database building; API fee page shows Firm credentials at $1,650/month and Public at $0, dataset-level access unverified |
| Short interest, borrow | [Ortex](../vendors/ortex.md) | Free account and TEST key; Basic $49/month | Consumer terms bar AI/ML training on API data; sources disagree on tiers |
| Positioning | [CFTC Commitments of Traders](../vendors/cftc-commitments-of-traders.md) | Free; weekly, Tuesday positions | Terms unverified |
| Legal-entity IDs | [GLEIF](../vendors/gleif.md) | Free, CC0 | Chatbot outputs may not train AI/ML without written permission |
| Instrument IDs | [OpenFIGI](../vendors/openfigi.md) | Free; 25 mapping requests/minute without a key, 250 with a free key | Bloomberg is registration authority; CUSIP, ISIN and SEDOL are separate, proprietary identifiers |
| Bonds | [FINRA TRACE](../vendors/finra-trace.md), [MSRB EMMA](../vendors/msrb-emma.md) | Free delayed display and personal use; EMMA free on the web | Redistribution is paid: TRACE vendor feed $1,500/month; EMMA real-time $11,000/year |

## 5. News, AI research and tools

| Source | Free tier | Paid entry | Licence limits |
|---|---|---|---|
| [Marketaux](../vendors/marketaux.md) | 25 requests/day, 3 articles per request | $29 to $199 | Personal, non-commercial unless endorsed |
| [NewsAPI.org](../vendors/newsapi-org.md) | Developer: 100 requests/day, 24-hour delay | Subscription | Dev/testing only; no public release |
| [Event Registry](../vendors/event-registry.md) | 2,000 tokens one time | $90 to $3,000 | No resale of raw data; AI processing permitted if providers do not retain data to train |
| [Webz.io](../vendors/webz-io.md) | $5 credits per month | Pay-as-you-go | Terms unverified |
| [Benzinga APIs](../vendors/benzinga-apis.md) | Basic News API free on AWS Data Exchange | Enterprise | Terms unverified |
| [CapRelay](../vendors/caprelay.md) | Free trial | $59 | Display-only; MCP agent access included |
| [Stockinsights.ai](../vendors/stockinsights-ai.md) | Free plan: 10 summaries, 10 searches | Pro $17 | Inputs not used for training; no named institutional customers |
| [Hudson Labs](../vendors/hudson-labs.md) | 14-day trial, card required | From $99 (25 queries/day) | Customer data not used to train models (company statement) |
| [Tenzing Memo](../vendors/tenzing-memo.md) | Free trial for approved professionals | $250 (annual) or $300 | Buy-side evidence limited to small managers |
| [OpenBB](../vendors/openbb.md) | Community Edition free; ODP open source (Apache 2.0) | Pro and enterprise | Underlying data licence set by each provider |
| [Fira](../vendors/fira.md) | MCP free to try | No price list | No paid tiers published |

## 6. Sample stacks (monthly, stated prices only)

| Stack | Components | Monthly cost |
|---|---|---|
| Free | [SEC EDGAR](../vendors/sec-edgar-apis.md), [FRED](../vendors/fred.md), [FINRA short interest](../vendors/finra-short-interest.md), [CFTC COT](../vendors/cftc-commitments-of-traders.md), [GLEIF](../vendors/gleif.md), [OpenFIGI](../vendors/openfigi.md), [Koyfin](../vendors/koyfin.md) free plan, [Alpha Vantage](../vendors/alpha-vantage.md) free | $0 (personal or non-commercial licences) |
| Entry | [Tiingo](../vendors/tiingo.md) $50 + [Koyfin](../vendors/koyfin.md) $39-$79 + [Ortex](../vendors/ortex.md) $49 + [Marketaux](../vendors/marketaux.md) $29, plus the free tier above | $167 to $207 |
| Fuller | Entry stack with [Databento](../vendors/databento.md) live Standard $199, [sec-api.io](../vendors/sec-api-io.md) Business $199, [Hudson Labs](../vendors/hudson-labs.md) $99 and Marketaux Standard $49 (Koyfin $79) | $724 (Tiingo 50, Databento 199, Koyfin 79, sec-api.io 199, Ortex 49, Marketaux 49, Hudson 99) |

The Fuller total assumes the $199 Databento price announced in 2024-12 is still current (the page lists no live prices for higher plans) and excludes Databento historical per-GB charges, exchange licence fees, and any commercial-use upgrade the licence terms above may require. Koyfin, Ortex and Marketaux terms for commercial fund use are unverified or non-commercial on the pages.

## 7. What you cannot get cheaply

| Need | Where it sits | Stated cost or barrier |
|---|---|---|
| Integrated terminal, real-time multi-asset, analytics | [Bloomberg Terminal](../vendors/bloomberg-terminal.md) | About $31,980 per terminal in 2025 (secondary trade summaries) |
| Enterprise fundamentals, estimates, ownership workstation | [FactSet](../vendors/factset.md), [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md), [LSEG Workspace](../vendors/lseg-workspace.md) | List prices unverified; sold by enterprise contract |
| Securities lending and borrow data | [S3 Partners](../vendors/s3-partners.md), [EquiLend DataLend](../vendors/equilend-datalend.md) | Pricing not published; enterprise via sales |
| Expert-call transcripts | [Tegus](../vendors/tegus.md) (part of [AlphaSense](../vendors/alphasense.md)) | No price list published |
| Corporate and municipal bond pricing, redistribution | [TRACE](../vendors/finra-trace.md), [EMMA](../vendors/msrb-emma.md), [ICE Pricing](../vendors/ice-pricing-reference-data.md) | Vendor feed $1,500/month; EMMA $11,000/year; ICE negotiated |
| Point-in-time US history for backtests | [CRSP via WRDS](../vendors/crsp-wrds.md) | Academic-oriented access; price not stated |
| Tick and derivatives analytics | [OptionMetrics](../vendors/optionmetrics.md) (acquisition pending), [ORATS](../vendors/orats.md), [Cboe DataShop](../vendors/cboe-datashop.md) | ORATS offers no free trial; OptionMetrics samples are evaluation-only; Cboe trial needs a card |

## Caveats

- Prices are list prices captured 2026-12-11 (FMP's from a third-party transcription dated 2026-10-28). Plans change; enterprise and commercial-use prices are mostly unpublished.
- Most low-cost plans are personal, internal-use or non-commercial. The wiki did not verify whether a small fund's own use counts as personal; read each licence before relying on it.
- Terms on AI and model training are unverified for many vendors on this page (marked in vendor pages as unverified).
- Finnhub's pricing, Hudson Labs' institutional price, Calcbench's price and FactSet, LSEG and Capital IQ list prices are not stated in cached sources and are omitted.
- The sample stack totals add list prices only; they exclude data volume charges, exchange fees, taxes and the cost of engineering time.
- Pending deals: [OptionMetrics](../vendors/optionmetrics.md) is flagged acquisition-pending; [Accern](../vendors/accern.md) is acquired-pending and its data product is unclear. Neither is part of a recommended stack.
- Quality, survivorship handling and point-in-time treatment of most low-cost fundamentals sources are unverified on their pages.

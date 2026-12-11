---
name: Macro & Economic Data
slug: macro-economic
cluster: macro-commodities-weather
csv_label: Macro & Economic Data
vendor_count: 8
last_verified: 2026-12-11
---

## Definition

Economic time series, surveys (PMI/ISM), nowcasts and high-frequency price indices.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [CEIC Data](../vendors/ceic-data.md) | Macroeconomic and emerging-markets time-series database covering 200+ countries and regions, sold by CEIC, a… | pe-owned | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [FRED](../vendors/fred.md) | Free online database of economic time series run by the Research Division of the Federal Reserve Bank of St | public-good | true | — | 4 |
| [ISM Report On Business](../vendors/ism-report-on-business.md) | Monthly survey-based purchasing-managers indexes for US manufacturing and services (the PMI and the… | public-good | true | — | 4 |
| [Macrobond](../vendors/macrobond.md) | Macro and economic time-series platform that aggregates data from roughly 2,000 sources into one database… | pe-owned | true | — | 4 |
| [S&P Global PMI](../vendors/sp-global-pmi.md) | Monthly business-survey indicators (Purchasing Managers' Index, PMI) for manufacturing and services across… | subsidiary | true | [LSEG](../vendors/lseg.md) | 4 |
| [Haver Analytics](../vendors/haver-analytics.md) | Macro and economic time-series database service for strategy, research and quant teams, sold as DLX software… | independent | unverified | — | 3 |
| [PriceStats](../vendors/pricestats.md) | Daily online-price inflation and purchasing-power-parity (PPP) data service, built from web-scraped retailer… | acquired | unverified | — | 3 |
| [Trading Economics](../vendors/trading-economics.md) | Macro-economic data service and API covering economic indicators, an economic calendar, market prices,… | independent | true | — | 3 |

## Aggregator vs direct

As of 2026-12-11, all eight vendors in this category can be licensed direct, and the pages show little resale through the big terminals.

- **Sold direct, no aggregator channel sourced.** [FRED](../vendors/fred.md) is a free public source with a REST API and an official MCP connector. [ISM Report On Business](../vendors/ism-report-on-business.md), [Haver Analytics](../vendors/haver-analytics.md), [Trading Economics](../vendors/trading-economics.md) and [PriceStats](../vendors/pricestats.md) each have an empty `available_via`. [Macrobond](../vendors/macrobond.md) is also sold direct. Its page lists a Bloomberg Connector and a FactSet integration, and Snowflake and Databricks data feeds. It says whether it is on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) was not checked.
- **Some bundling exists.** [CEIC Data](../vendors/ceic-data.md) is on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) (listing launched 2023-09-28) and is also sold direct. [S&P Global PMI](../vendors/sp-global-pmi.md) is sold by S&P (Capital IQ Pro and the S&P Global Marketplace) and redistributed by [LSEG](../vendors/lseg.md). Carriage by Bloomberg, FactSet or Macrobond is unverified.
- **Reaching a series through a macro-data vendor.** [ISM Report On Business](../vendors/ism-report-on-business.md) historical data is paywalled. The page says Haver and Moody's Analytics carry the series, and that the St. Louis Fed removed all 22 ISM series from [FRED](../vendors/fred.md) on 2016-06-24 at ISM's request. A 2014 claim of Bloomberg distribution rests on a search snippet, so it is not recorded. [PriceStats](../vendors/pricestats.md) is now reached through State Street, and no aggregator listing was found.
- **Not shown on any page:** a [Bloomberg](../vendors/bloomberg.md) or [FactSet](../vendors/factset.md) route for any of these datasets, a Databricks Marketplace listing, a [Nasdaq Data Link](../vendors/nasdaq-data-link.md) listing, or WRDS carriage.

## How to evaluate

1. **Vintage and point-in-time handling.** Backtests need data as first reported, not as revised. [Haver Analytics](../vendors/haver-analytics.md) has as-reported (vintage) databases and [Macrobond](../vendors/macrobond.md) is described as revision-aware, and both are marked `partial`. [FRED](../vendors/fred.md) includes ALFRED vintages (also `partial`). [Trading Economics](../vendors/trading-economics.md) is `unverified` and its page says there is less evidence of vintage handling. Test a few revised series before you buy.
2. **Coverage against your mandate.** Compare geography and series type, not headline counts. [CEIC Data](../vendors/ceic-data.md) is strongest on Asia and emerging markets. [S&P Global PMI](../vendors/sp-global-pmi.md) and [ISM Report On Business](../vendors/ism-report-on-business.md) are survey indicators. [PriceStats](../vendors/pricestats.md) is a daily online-price inflation measure. Series counts conflict: CEIC 40 million vs 22 million vs 7.3 million, Trading Economics 20 million vs 15,000, Haver 250+ vs 290+ databases. Treat them all as company claims.
3. **Delivery fit.** Check that it fits your stack: Excel, Python and SQL, SFTP or cloud share, or an MCP server. [Macrobond](../vendors/macrobond.md) lists the widest set, including a Snowflake and Databricks feed. [CEIC Data](../vendors/ceic-data.md) offers Snowflake. [Haver Analytics](../vendors/haver-analytics.md) offers DLX software and a REST API. [Trading Economics](../vendors/trading-economics.md) offers an API and add-ins.
4. **Licence scope and AI use.** Redistribution is `unverified` or display-only on most pages, and ISM bars incorporating its reports into an index or derivative without authorisation. Only [Macrobond](../vendors/macrobond.md) states an AI position: a separate AI Data Feed licence entitlement is required, and the Acceptable AI Use Policy text was not seen. [FRED](../vendors/fred.md) terms are silent on AI use. Treat AI use as a negotiation point.
5. **Price and evidence of use.** Only [ISM Report On Business](../vendors/ism-report-on-business.md) has a price on its page: a 2014 figure of $2,500 a year. [Trading Economics](../vendors/trading-economics.md) has a trial of 100,000 data points and no published price. The other pages say pricing is `unverified`. Ask for named buy-side references, because no page names a hedge-fund customer with a caption.

## Adjacent categories

- [Commodity Price Reporting & Physical Flows](commodities-physical-flows.md)
- [Weather Data](weather.md)

## Flags

- **Hedge-fund use is not sourced for any vendor (2026-12-11).** [CEIC Data](../vendors/ceic-data.md) and [Macrobond](../vendors/macrobond.md) rest on company claims (200+ asset managers and hedge funds; 800+ organisations). [Trading Economics](../vendors/trading-economics.md) rests on customer-logo filenames, not captions. [FRED](../vendors/fred.md), [ISM Report On Business](../vendors/ism-report-on-business.md), [S&P Global PMI](../vendors/sp-global-pmi.md), [Haver Analytics](../vendors/haver-analytics.md) and [PriceStats](../vendors/pricestats.md) are `unverified`. FRED, ISM and S&P Global PMI are rated 4 on source-of-record status and scale, not on named users.
- **Macrobond ownership:** Francisco Partners agreed to acquire it from Nordic Capital (release 2023-07-10), and no primary close announcement was found. A team page and aggregators suggest it closed, and a report that Nordic Capital remains a minority owner is unverified. [Macrobond](../vendors/macrobond.md) is treated as `pe-owned`.
- **CEIC ownership:** Montagu control is confirmed (2020-11-16 release). Some aggregator snippets name Trustar Capital, which is unresolved ([CEIC Data](../vendors/ceic-data.md)).
- **Haver ownership** is unverified ([Haver Analytics](../vendors/haver-analytics.md)). **PriceStats** (now State Street) was announced 2025-11-10. The release describes the deal as completed but gives no closing date, and the product page showed a "page not found" banner ([PriceStats](../vendors/pricestats.md)).
- **Conflicting figures:** series counts for CEIC and Trading Economics, database counts for Haver, and Trading Economics HQ (Lisbon vs US). None are reconciled.
- **AI-use terms are unverified for six of the eight vendors:** CEIC, FRED, ISM, S&P Global PMI, Haver and PriceStats. CEIC, FRED and [Trading Economics](../vendors/trading-economics.md) offer MCP access without stated terms. Only Macrobond states a licensing position.
- **Evidence gaps:** [ISM Report On Business](../vendors/ism-report-on-business.md) terms and current price were not read from primary pages (ismworld.org redirects to a login). S&P Global PMI's own sites returned 403, so its pricing and licence terms are unsourced.
- **Categorisation:** [PriceStats](../vendors/pricestats.md) (scraped retail prices) and part of [CEIC Data](../vendors/ceic-data.md) overlap with `alternative-data` (both list it as a data type). Macro is the primary fit, so no move is proposed.
- **Size:** 8 vendors, under the <20 guideline. No subcategories are defined for this category.

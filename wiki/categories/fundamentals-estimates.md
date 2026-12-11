---
name: Fundamentals & Estimates
slug: fundamentals-estimates
cluster: fundamentals-filings
csv_label: Fundamentals & Estimates
vendor_count: 12
last_verified: 2026-12-11
---

## Definition

Standardized and as-reported financials, KPIs, consensus and granular estimates, and academic/backtest-grade history.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [CRSP / WRDS](../vendors/crsp-wrds.md) | Historical US stock database and index provider (CRSP, now owned by Morningstar), paired here with WRDS, the… | acquired | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Visible Alpha](../vendors/visible-alpha.md) | Consensus-estimates and financial-model dataset built bottom-up from sell-side analysts' working spreadsheet… | acquired | true | [S&P Global](../vendors/sp-global.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Wall Street Horizon](../vendors/wall-street-horizon.md) | Corporate event-calendar dataset covering earnings dates, dividends, splits, spinoffs, options expirations,… | acquired | true | [FactSet](../vendors/factset.md) | 4 |
| [Canalyst](../vendors/canalyst.md) | Provider of pre-built, analyst-maintained financial models of public companies, with KPIs, for equity research | acquired | true | — | 3 |
| [Daloopa](../vendors/daloopa.md) | AI-assisted fundamental data service that extracts company financials and KPIs from filings, presentations… | independent | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 3 |
| [Estimize](../vendors/estimize.md) | Crowdsourced earnings-estimates platform and dataset, run by ExtractAlpha | subsidiary | true | — | 3 |
| [Financial Datasets](../vendors/financial-datasets.md) | Fundamentals, filings and insider/ownership data API built for AI agents, with an MCP server, sold on… | independent | true | — | 3 |
| [Fiscal.ai](../vendors/fiscal-ai.md) | AI-era financial data provider (formerly FinChat) selling global listed-equity fundamentals, estimates, KPIs… | independent | unverified | — | 3 |
| [Quiver Quantitative](../vendors/quiver-quantitative.md) | Alternative-data platform and API for US equities that aggregates public datasets (congressional trades,… | independent | true | — | 3 |
| [Sharadar](../vendors/sharadar.md) | Independent US-equity dataset vendor selling fundamentals, end-of-day prices, corporate actions, insider and… | independent | true | — | 3 |
| [Zacks Data](../vendors/zacks-data.md) | Institutional equity data feeds from Zacks Investment Research: consensus estimates and recommendations,… | independent | true | — | 3 |
| [roic.ai](../vendors/roic-ai.md) | Fundamentals and earnings-transcript API with a REST interface, a hosted MCP server and a web research app,… | independent | true | — | 2 |

## Aggregator vs direct

As of 2026-12-11, all twelve vendors in this category are marked `direct: true` except [Fiscal.ai](../vendors/fiscal-ai.md), where direct availability is unverified. Aggregator carriage is thin and uneven:

- **Via S&P Global and Snowflake.** [Visible Alpha](../vendors/visible-alpha.md) is sold direct by S&P Global Market Intelligence, as an add-on inside [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md), and is tagged as available via [S&P Global](../vendors/sp-global.md) and [Snowflake Marketplace](../vendors/snowflake-marketplace.md). Whether it is listed on Snowflake itself, rather than delivered into a customer's Snowflake by S&P, is unconfirmed. [Daloopa](../vendors/daloopa.md) is on Snowflake Marketplace since 2026-11-18, and the page says it can be bought against committed Snowflake spend. [CRSP / WRDS](../vendors/crsp-wrds.md) lists Snowflake Marketplace alongside WRDS, flat files and file transfer. Its commercial hedge-fund licence terms are unverified.
- **Via FactSet.** [Wall Street Horizon](../vendors/wall-street-horizon.md) event data was listed on the Open:FactSet Marketplace on 2019-11-19. The current listing status was not re-checked.
- **Bundled inside a content platform.** [Canalyst](../vendors/canalyst.md) models are part of the Tegus content set, now inside [AlphaSense](../vendors/alphasense.md). The Canalyst site still markets it directly, and whether it can be licensed standalone is not confirmed.
- **Direct only, no aggregator found.** [Estimize](../vendors/estimize.md), [Financial Datasets](../vendors/financial-datasets.md), [Fiscal.ai](../vendors/fiscal-ai.md), [Quiver Quantitative](../vendors/quiver-quantitative.md), [Sharadar](../vendors/sharadar.md), [Zacks Data](../vendors/zacks-data.md) and [roic.ai](../vendors/roic-ai.md) have an empty `available_via`. Two secondary routes sit outside the list of aggregators. Estimize and Zacks estimates are also on WRDS as partner datasets. The seed sheet says Sharadar is distributed via [Nasdaq Data Link](../vendors/nasdaq-data-link.md), but the page could not confirm it.
- **Neither route evidenced.** No Bloomberg, LSEG or Databricks listing is sourced for any vendor here. The pages describe Bloomberg-, FactSet- and Capital IQ-style headline fundamentals as the bundled alternative to these specialists, but the category pages do not cover them in detail.

## How to evaluate

1. **Point-in-time and revision history.** Backtests need data as it was known at the time. Only [Sharadar](../vendors/sharadar.md) and [Zacks Data](../vendors/zacks-data.md) are marked `partial`. The Zacks claim is the vendor's own and untested. Every other page is `unverified`, including [Visible Alpha](../vendors/visible-alpha.md), [Daloopa](../vendors/daloopa.md) and [Financial Datasets](../vendors/financial-datasets.md). Ask [Wall Street Horizon](../vendors/wall-street-horizon.md) for point-in-time revision history on event dates.
2. **Depth and shape of the data.** Pick by what you model. Driver-level broker consensus is [Visible Alpha](../vendors/visible-alpha.md). Line-item and KPI detail with source links is [Daloopa](../vendors/daloopa.md). Pre-built analyst models are [Canalyst](../vendors/canalyst.md). Crowd estimates are [Estimize](../vendors/estimize.md). Event calendars are [Wall Street Horizon](../vendors/wall-street-horizon.md). Research-grade US return history is [CRSP / WRDS](../vendors/crsp-wrds.md), with over 100 years per Morningstar. Coverage and history figures are largely company claims, so test on your own universe.
3. **Delivery route and fit with your stack.** Check for an API, bulk files, Excel or marketplace delivery. [Daloopa](../vendors/daloopa.md) offers an API, an Excel add-in, MCP and Snowflake. [Zacks Data](../vendors/zacks-data.md) offers JSON APIs and SFTP or cloud-storage files. [Estimize](../vendors/estimize.md) names a daily Excel file and raw feeds on request, with no API mentioned.
4. **Licence scope and AI-use terms.** Published low-cost plans are personal-use. [Sharadar](../vendors/sharadar.md), [roic.ai](../vendors/roic-ai.md), [Quiver Quantitative](../vendors/quiver-quantitative.md) and [Financial Datasets](../vendors/financial-datasets.md) all separate personal from commercial or enterprise terms. Sharadar's personal licence bars model training and limits hosted-AI use to short excerpts. Most pages say AI-use terms are `unverified`. Ask for redistribution and LLM/RAG rights in writing before building agent workflows.
5. **Evidence of institutional use.** Named hedge-fund customers are rare in this category. [Daloopa](../vendors/daloopa.md) has a hedge-fund investor (Squarepoint Capital). [Canalyst](../vendors/canalyst.md) has PM testimonials from named managers. The AI-first APIs ([Fiscal.ai](../vendors/fiscal-ai.md), [roic.ai](../vendors/roic-ai.md), [Financial Datasets](../vendors/financial-datasets.md)) are young and unproven with funds. Treat them as supplements to a terminal-grade feed until references and provenance are checked.

## Adjacent categories

- [SEC Filings, Ownership & Regulatory Data](sec-filings-ownership.md)

## Flags

- **Pending or unconfirmed carriage (2026-12-11):** [Visible Alpha](../vendors/visible-alpha.md)'s Snowflake listing is unconfirmed. [Sharadar](../vendors/sharadar.md)'s Nasdaq Data Link channel comes from the seed sheet only. [Wall Street Horizon](../vendors/wall-street-horizon.md)'s FactSet listing dates from 2019 and has not been re-checked. [Canalyst](../vendors/canalyst.md) may be licensable only inside AlphaSense, and the page treats `direct: true` as a judgement.
- **Deals and sourcing:** [CRSP / WRDS](../vendors/crsp-wrds.md) closed with Morningstar on 2026-02-02. The page cites Morningstar's own release, but the consideration figures ($375M announced, $365M at completion, $363.0M in a later 10-Q) come partly from search summaries. The Wall Street Horizon close (2022-11-09) is sourced to a law-firm note, not a TMX release. The Canalyst chain (Tegus 2022, AlphaSense 2024-07-08) rests on a deal note, and the 2022 date is unverified from a primary source. [Estimize](../vendors/estimize.md) is described as acquired by ExtractAlpha in one source and as a merger in another.
- **Conflicting figures, none reconciled:** Visible Alpha coverage (7,300+ vs 8,000+ companies; 200+ vs 250+ brokers). Wall Street Horizon coverage (7,500 / 9,000 / 11,000). [Financial Datasets](../vendors/financial-datasets.md) pricing page (overage and caps). [roic.ai](../vendors/roic-ai.md) homepage vs pricing page prices. [Fiscal.ai](../vendors/fiscal-ai.md) HQ (Toronto vs London).
- **Ratings-evidence gaps:** No named fund customers are sourced for most vendors. Several pages record `hf_traction: unverified` ([Estimize](../vendors/estimize.md), [Financial Datasets](../vendors/financial-datasets.md), [Fiscal.ai](../vendors/fiscal-ai.md), [Sharadar](../vendors/sharadar.md)). The rating 4 for [Wall Street Horizon](../vendors/wall-street-horizon.md) is a judgement call without named funds. The CRSP rating rests on source-of-record status, with a mostly academic base.
- **AI-use terms are unverified** on every page except [Sharadar](../vendors/sharadar.md), which has restrictive personal-licence terms. Terms pages returned errors or were not read for [Financial Datasets](../vendors/financial-datasets.md) (404), [Fiscal.ai](../vendors/fiscal-ai.md) (429), [Quiver Quantitative](../vendors/quiver-quantitative.md) (404) and [roic.ai](../vendors/roic-ai.md) (403). Point-in-time, pricing and redistribution are also unverified for most pages.
- **Possible mis-categorisation:** [Quiver Quantitative](../vendors/quiver-quantitative.md) is flagged on its own page as alternative and filings-derived data. The curator may wish to move it to `alternative-data`. [Wall Street Horizon](../vendors/wall-street-horizon.md) (event calendars) and [CRSP / WRDS](../vendors/crsp-wrds.md) (price and index history, with WRDS also a distributor of other vendors' data) fit the category only loosely. CRSP and WRDS are separate organisations combined in one row.
- **Register URL:** the [Zacks Data](../vendors/zacks-data.md) register URL redirect-looped for the fetcher and may need updating.
- **Category size:** 12 vendors, under the 20-vendor guideline. No subcategories are defined.

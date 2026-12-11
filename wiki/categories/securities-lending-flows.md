---
name: Securities Lending, Short Interest & Fund Flows
slug: securities-lending-flows
cluster: reference-index-risk
csv_label: Securities Lending, Short Interest & Fund Flows
vendor_count: 8
last_verified: 2026-12-11
---

## Definition

Borrow cost and utilization, short interest, positioning (COT) and fund-flow data.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [CFTC Commitments of Traders](../vendors/cftc-commitments-of-traders.md) | Weekly US government report of futures and options-on-futures positions by trader category, published by the… | public-good | true | — | 4 |
| [EPFR](../vendors/epfr.md) | Fund-flow and asset-allocation dataset tracking money moving into and out of mutual funds and ETFs by… | pe-owned | true | — | 4 |
| [EquiLend DataLend](../vendors/equilend-datalend.md) | Securities-lending market data service run by EquiLend, drawing on transaction data from agent lenders, prime… | pe-owned | true | — | 4 |
| [FINRA short interest](../vendors/finra-short-interest.md) | Twice-monthly aggregate short interest report for US exchange-listed and OTC equities, collected by FINRA… | public-good | true | — | 4 |
| [S&P Global Securities Finance](../vendors/sp-global-securities-finance.md) | Securities-lending and short-interest dataset covering equity and fixed income lending flow: supply, demand,… | subsidiary | true | — | 4 |
| [S3 Partners](../vendors/s3-partners.md) | Short interest, securities-finance and long/short positioning data provider, with web analytics and… | independent | true | [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Hazeltree](../vendors/hazeltree.md) | Cloud treasury and liquidity-management software for hedge funds and other alternative asset managers,… | independent | unverified | — | 3 |
| [ORTEX](../vendors/ortex.md) | Short-interest and securities-lending analytics provider, with options, signals, fundamentals and news… | independent | true | [Nasdaq Data Link](../vendors/nasdaq-data-link.md) | 3 |

## Aggregator vs direct

As of 2026-12-11, five of the eight pages in this category are marked direct. Only two have an aggregator channel recorded in `available_via`.

- **Public-good sources are free and direct.** [CFTC Commitments of Traders](../vendors/cftc-commitments-of-traders.md) is published free, weekly (Tuesday data, released Friday), with a machine-readable endpoint. [FINRA short interest](../vendors/finra-short-interest.md) is published twice monthly. Its API fee page lists $1,650 per month for Firm and Organization credentials, but what each credential gets for this dataset is unverified. Neither page records an aggregator or marketplace channel. The pages say commercial vendors repackage COT series, but no cached source shows it. FINRA's site and API terms restrict commercial reuse and redistribution.
- **Lender-sourced securities-lending data is sold direct.** [S&P Global Securities Finance](../vendors/sp-global-securities-finance.md) is sold by S&P Global Market Intelligence ([S&P Global](../vendors/sp-global.md)). It is delivered by SFTP, API, Excel toolkit and web portal, and its factsheets also list "3rd party platforms" without naming them. [EquiLend DataLend](../vendors/equilend-datalend.md) shows no aggregator channel. EquiLend's separate Orbisa product was released on the Bloomberg App Portal on 2024-04-16, and the page does not confirm that this is DataLend ([Bloomberg](../vendors/bloomberg.md)).
- **Only two vendors are carried by aggregators.** [S3 Partners](../vendors/s3-partners.md) lists [Bloomberg](../vendors/bloomberg.md) (Data License, announced 2025-09-16), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md) and [Snowflake Marketplace](../vendors/snowflake-marketplace.md), and also sells direct. [ORTEX](../vendors/ortex.md) is carried by [Nasdaq Data Link](../vendors/nasdaq-data-link.md). Its page also names Benzinga Data Marketplace, Exchange Data International and Smartkarma as distributors.
- **Neither route is shown for [EPFR](../vendors/epfr.md).** It is sold directly by ISI Markets, and distribution through Bloomberg, FactSet, LSEG or marketplaces is unverified. [Hazeltree](../vendors/hazeltree.md) is SaaS sold directly, with no resale found, and its `direct` field is unverified. No Databricks Marketplace or WRDS listing is recorded for any vendor in this category.

## How to evaluate

1. **Source of the borrow data.** Lender-contributed datasets ([EquiLend DataLend](../vendors/equilend-datalend.md), [S&P Global Securities Finance](../vendors/sp-global-securities-finance.md)) differ from modelled estimates ([ORTEX](../vendors/ortex.md)). The S&P page says borrow-cost data is restricted to contributing clients, and a third-party profile says DataLend is give-to-get, which no primary source confirms. Ask which fields your fund would get, and use the backtests and sample files the vendors offer.
2. **Latency against the question you are asking.** [FINRA short interest](../vendors/finra-short-interest.md) lags about seven business days and gives only gross counts. [CFTC Commitments of Traders](../vendors/cftc-commitments-of-traders.md) is Tuesday data released Friday. S&P Global Securities Finance feeds arrive twice daily, and [S3 Partners](../vendors/s3-partners.md) is listed as end-of-day. Latency is unverified for [EPFR](../vendors/epfr.md) and DataLend.
3. **Delivery route and who you already pay.** S3 Partners is on [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md) and [Snowflake Marketplace](../vendors/snowflake-marketplace.md). ORTEX is on [Nasdaq Data Link](../vendors/nasdaq-data-link.md), with an API, SFTP and an MCP server. Check whether an existing entitlement already covers the data before signing a direct contract. Pricing is unpublished or unverified on most pages, so budget for a sales process. ORTEX publishes tiers, from $49 per month.
4. **Licence scope and AI use.** Redistribution is `display-only` for ORTEX and FINRA, and unverified elsewhere. ORTEX's consumer terms bar AI/ML training and benchmarking on API data (clause 6.4(c)), and its institutional terms were not seen. Every other page has `ai_use_terms` unverified, so treat AI and LLM use as a negotiation item.
5. **Fit of the product to the job.** Positioning (CFTC), flows ([EPFR](../vendors/epfr.md)), borrow cost and short interest are different datasets, so match the dataset to the signal. [Hazeltree](../vendors/hazeltree.md) is a treasury workflow tool and not a data feed, so do not use it as a lending-data source.

## Adjacent categories

- [Reference Data, Corporate Actions & Entities](reference-data.md)
- [Index Constituent Licensing](index-constituents.md)
- [Risk & Factor Models](risk-factor-models.md)

## Flags

- **Ratings evidence (2026-12-11):** no page in the category names a hedge-fund customer. S3 Partners (500+ firms) and EquiLend (250+ clients) are company claims. EPFR's hedge-fund use is claimed only generically. The CFTC, FINRA, S&P, ORTEX and EquiLend `hf_traction` entries are unverified or unnamed. Hazeltree's 300+ clients and logos are also company claims. Pages: [CFTC](../vendors/cftc-commitments-of-traders.md), [FINRA](../vendors/finra-short-interest.md), [EPFR](../vendors/epfr.md), [S3 Partners](../vendors/s3-partners.md), [Hazeltree](../vendors/hazeltree.md).
- **AI-use terms** are unverified on every page except [ORTEX](../vendors/ortex.md), where consumer terms bar AI/ML training and benchmarking. FINRA's page found no AI clause but flags its use restrictions, and its commercial reuse rights are unclear ([FINRA short interest](../vendors/finra-short-interest.md)).
- **Pending rule change:** FINRA's proposal SR-FINRA-2026-012 would move to weekly short-interest reporting. Approval and effective date were not established as of 2026-12-11 ([FINRA short interest](../vendors/finra-short-interest.md)).
- **Ownership and deals to confirm:**
  - [EquiLend DataLend](../vendors/equilend-datalend.md): the Welsh, Carson, Anderson & Stowe stake size is undisclosed. The Finadium acquisition (2026-05-12) reads as completed per EquiLend, though some secondary outlets mention closing conditions.
  - [EPFR](../vendors/epfr.md): the Montagu/Informa closing date is not directly sourced.
  - [Hazeltree](../vendors/hazeltree.md): the Siman Systems acquisition rests on trade press, because the original release returned 403. Ownership and founding year conflict across sources.
  - [S3 Partners](../vendors/s3-partners.md): independent status rests on the seed sheet alone.
- **Conflicting figures:** [S&P Global Securities Finance](../vendors/sp-global-securities-finance.md) factsheets conflict on history (15 vs 16 years). They date from 2020 and 2022, and its product page returned 403 to the fetcher. [ORTEX](../vendors/ortex.md) pricing tiers disagree across sources.
- **Blurred offerings:** DataLend, Orbisa and Real-Time Data are distinct EquiLend products, and sources mix them up. DataLend delivery and pricing are unverified ([EquiLend DataLend](../vendors/equilend-datalend.md)).
- **Possible mis-categorisation:** [Hazeltree](../vendors/hazeltree.md) is a treasury, collateral and liquidity workflow SaaS. Its page calls the fit with this category borderline and leaves placement to the curator. No better-fitting category is named on the page, and the taxonomy has no obvious workflow category.
- **Category size:** 8 vendors, under the <20 guideline. No subcategories are defined.

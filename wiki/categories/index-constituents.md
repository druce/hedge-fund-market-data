---
name: Index Constituent Licensing
slug: index-constituents
cluster: reference-index-risk
csv_label: Index Constituent Licensing
vendor_count: 7
last_verified: 2026-12-11
---

## Definition

Index levels, constituents and weights licensed from index providers for benchmarking and product creation.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [FTSE Russell](../vendors/ftse-russell.md) | Index provider licensing equity, fixed income and multi-asset benchmark indices, including the Russell US… | subsidiary | true | [LSEG](../vendors/lseg.md) | 5 |
| [MSCI indexes](../vendors/msci-indexes.md) | Equity (and some fixed-income, commodity and private-asset) benchmark index family, licensed to asset… | public | true | — | 5 |
| [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md) | Index provider and licensor behind the S&P 500 and the Dow Jones Industrial Average, supplying index levels,… | subsidiary | unverified | — | 5 |
| [Bloomberg Indices](../vendors/bloomberg-indices.md) | Benchmark index family (fixed income, equity, currency, commodity, multi-asset, digital-asset, ESG and… | subsidiary | true | — | 4 |
| [Solactive](../vendors/solactive.md) | Index provider that designs, calculates and licenses benchmark, thematic, ESG and customized indices, mainly… | independent | true | — | 4 |
| [STOXX](../vendors/stoxx.md) | Index provider that publishes and licenses benchmark and custom equity-led indices (over 10,000 per its own… | subsidiary | true | — | 4 |
| [Morningstar Indexes](../vendors/morningstar-indexes.md) | Index family and index-services business of Morningstar, covering broad equity benchmarks (the former CRSP… | subsidiary | true | — | 3 |

## Aggregator vs direct

As of 2026-12-11, every provider in this category is a licensor of its own indices and can be licensed direct. Bundled distribution is thinly sourced.

- **Direct, with no aggregator channel sourced.** [MSCI indexes](../vendors/msci-indexes.md) licenses constituent files and add-on data modules itself; the delivery channel (SFTP, API, cloud) is unverified. FactSet adopted MSCI's Integrated Client File format in 2011, but current carriage through [FactSet](../vendors/factset.md) or [Bloomberg](../vendors/bloomberg.md) is unverified. [Solactive](../vendors/solactive.md) is licensed direct, with file delivery by FTP or email per a FAQ excerpt. A Bloomberg/Refinitiv ticker mention on its site is not evidence of resale.
- **Bundled through a house platform.** [FTSE Russell](../vendors/ftse-russell.md) data is integrated into [LSEG](../vendors/lseg.md) data products, and its page records `available_via: lseg`. Whether Bloomberg or FactSet carries it is unverified. [Bloomberg Indices](../vendors/bloomberg-indices.md) is sold direct by Bloomberg and on the Terminal, and is not shown on Snowflake or Databricks marketplaces.
- **Mixed.** [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md) is redistributed by ICE Data Services ([ICE](../vendors/ice.md): ICE Connect, Consolidated Feed, ICE Data API and files; history from 1995-01). Direct SFTP/API licensing and an S&P Global Marketplace listing are snippet-level only, so its `direct` flag is unverified. CME Group is reported to license most real-time index data, and an LSEG listing was not confirmed. [STOXX](../vendors/stoxx.md) licenses product issuers directly. A 2022-08 Deutsche Boerse sheet says real-time data reaches clients via CEF Core and data vendors, but whether Bloomberg, FactSet or LSEG sell it is unverified.
- No Snowflake Marketplace, Databricks Marketplace, WRDS or Nasdaq Data Link listing was sourced for any vendor in this category.

## How to evaluate

1. **Use case: benchmark, product creation or data.** Most vendors here sell mainly to ETF issuers and asset managers, so a hedge fund usually meets them as benchmarks or derivative underlyings. [FTSE Russell](../vendors/ftse-russell.md) and [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md) are reference benchmarks, and CME holds the futures and options licence on FTSE Russell indexes. [Solactive](../vendors/solactive.md) and [Bloomberg Indices](../vendors/bloomberg-indices.md) offer custom or bespoke benchmarks. Decide whether you are buying constituent files or only benchmark rights.
2. **Constituent and history depth.** Check constituent and weight files, event history and point-in-time handling. [MSCI indexes](../vendors/msci-indexes.md) documents constituent event history from 2007 and real-time index history from 2002. [FTSE Russell](../vendors/ftse-russell.md) documents constituents quarterly in arrears for selected indices. Point-in-time constituent history is unverified on every page, so ask for it explicitly.
3. **Delivery and latency.** Compare real-time against end-of-day. [FTSE Russell](../vendors/ftse-russell.md) documents 15- and 60-second snapshots and streaming. [Bloomberg Indices](../vendors/bloomberg-indices.md) documents post-close email or SFTP. [STOXX](../vendors/stoxx.md) lists end-of-day values, divisors and corporate actions. Delivery is unverified for MSCI and S&P DJI.
4. **Licence structure and display/non-display use.** Check whether you need a firm, product or index-family licence ([Bloomberg Indices](../vendors/bloomberg-indices.md)). Check whether an exchange or CME licensing agent is involved ([S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md)). Check whether identifiers such as CUSIP/ISIN need separate licensing when buying via ICE. Pricing and redistribution are unverified for all six vendors.
5. **AI use.** Every page has `ai_use_terms: unverified`. Bloomberg restricts use of its benchmarks as regulated benchmarks without a usage licence. Treat LLM or agent use of index data as a negotiation point.

## Adjacent categories

- [Reference Data, Corporate Actions & Entities](reference-data.md)
- [Risk & Factor Models](risk-factor-models.md)
- [Securities Lending, Short Interest & Fund Flows](securities-lending-flows.md)

## Flags

- **Pending deal:** Deutsche Boerse agreed on 2026-02-11 to buy General Atlantic's remaining 20% of ISS STOXX (EUR 1.1bn). No primary close notice was found as of 2026-12-11. [STOXX](../vendors/stoxx.md) stays a Deutsche Boerse subsidiary either way. The page status is `subsidiary`, but the deal is agreed, not closed.
- **Ownership contradiction:** the seed sheet calls [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md) a division of S&P Global. The sourced structure is a joint venture, 73% S&P Global and 27% CME Group (factbook). CME's 27% (up from 24.4% in 2013-04) is from a search summary only.
- **Source gaps:** spglobal.com and bloomberg.com/professional returned 403, so S&P DJI and Bloomberg Indices text comes from search summaries and mirrors. The [MSCI indexes](../vendors/msci-indexes.md) FY2025 results were read via search excerpts, so verify the figures against the 10-K.
- **Ratings evidence:** no named hedge-fund client for any of the six. Ratings of 5 for [FTSE Russell](../vendors/ftse-russell.md), [MSCI indexes](../vendors/msci-indexes.md) and [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md) rest on benchmark scale. [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md) also has `hf_traction: unverified`. Under the rating rule that caps the rating at 3, so its 5 conflicts with the CLAUDE.md tie-break. Review it. [STOXX](../vendors/stoxx.md) is rated 4 with `hf_traction: unverified`, and [Solactive](../vendors/solactive.md) is rated 4 with its traction field "unverified", which also exceeds the cap. Curator to confirm.
- **Conflicting or stale figures:** FTSE Russell benchmarked assets ($18.1T all FTSE Russell vs $11.8T Russell US) are company claims with different scopes. [Bloomberg Indices](../vendors/bloomberg-indices.md) counts 50,000+ indices (all) against about 40,000 (fixed income). [Solactive](../vendors/solactive.md)'s $26B ETF figure is from 2021. Its ownership is unverified.
- **AI-use terms and pricing** are unverified for all six vendors, and the redistribution terms are unverified as well.
- **Categorisation:** all six fit the category. [Bloomberg Indices](../vendors/bloomberg-indices.md) is a fixed-income-led benchmark family, but it still belongs here. No mis-categorised vendor was found.
- **Size:** 6 vendors, within the < 20 guideline. No subcategories are defined.

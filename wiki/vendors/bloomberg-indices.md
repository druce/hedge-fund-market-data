---
name: Bloomberg Indices
slug: bloomberg-indices
kind: product
aka: []
website: https://www.bloomberg.com/professional/products/indices/
company: Bloomberg L.P.
parent_page: bloomberg
categories: [index-constituents]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Run by Bloomberg Index Services Limited (BISL), a Bloomberg L.P. unit; Bloomberg L.P. is private (see the Bloomberg page)."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Bloomberg lists hedge funds among institution types served (category list, no named funds), 2026-12-11; ETF Express 2026-11-26: ~550 ETFs, USD 1.5T+ track its fixed income indices"
asset_classes: [multi-asset, corporate-bonds, govt-bonds, equities, fx, commodities, crypto]
data_types: [index-data]
delivery: [terminal-desktop, flat-files-sftp, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Runs the Bloomberg US Aggregate family; ~550 ETFs/USD 1.5T+ track its fixed income indices; hedge-fund use not named.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Benchmark index family (fixed income, equity, currency, commodity, multi-asset, digital-asset, ESG and thematic) administered by Bloomberg Index Services Limited, licensed for benchmarking, product creation and off-Terminal data use. Bloomberg says it calculates 50,000+ indices daily across 120 countries and 42 currencies ([product and licensing](../../raw/sources/2026-12-11-bloomberg-indices-product-licensing.md)). The business grew from Bloomberg's 2015 agreement to buy Barclays' index business, for about GBP 520 million (Wikipedia, secondary, per [Bloomberg ownership notes](../../raw/sources/2026-12-11-bloomberg-ownership-scale.md)); the Bloomberg US Aggregate Bond Index is named as a flagship by trade press ([scale](../../raw/sources/2026-12-11-bloomberg-indices-regulation-scale.md)). Part of the [Bloomberg](bloomberg.md) bundle.

## Data & coverage

- Asset classes listed by Bloomberg (2026-12-11): equity, fixed income, currency, digital assets, ESG & climate, commodities, multi-asset, fixings and reference rates, thematic. Equity indices cover more than 99% of free-float market cap in 40+ countries; 500+ climate, ESG and sustainable-debt indices.
- Fixed income: about 40,000 standard and bespoke indices daily, over 100,000 securities, over USD 80 trillion market value (ETF Express, 2026-11-26).
- Custom and bespoke benchmarks: design, methodology, back-testing and documentation offered.
- History depth, constituent/weight file contents and point-in-time handling: unverified.

## Delivery & access

- On the Terminal: index analytics, research and publications; portfolio analytics via PORT.
- Off the Terminal: the Bloomberg Index Product License gives off-Terminal data access, with "automated email or SFTP" delivery after market close, or through authorized redistributors; a data portal login is mentioned. Delivery is stated as post-close; `latency` stays unverified because no source labels it.
- Licensing structure per a search summary (unopened): firm-level license by business unit, indices licensed as families, and a separate product license for ETFs, funds, ETNs and OTC derivatives.
- Sold direct by Bloomberg; also via the Terminal. Not shown on Snowflake or Databricks marketplaces.

## AI readiness

Unverified. No cached source gives AI/LLM terms for index data. Bloomberg's regulation page restricts use of its benchmarks, and of levels created with Terminal functions, as regulated benchmarks without a BISL usage license.

## Traction

Bloomberg's page lists ETF issuers, sell-side desks, insurers, asset managers, asset owners and, in a category list, hedge funds; no named funds. ETF Express (2026-11-26) reports about 550 ETFs holding more than USD 1.5 trillion track its fixed income indices (trade press repeating Bloomberg-supplied figures; ETF AUM is not hedge-fund use). Bloomberg's own analysis reportedly puts it at 55% of passive fixed-income ETF AUM (search summary only).

## Position

One of the established global index providers alongside [FTSE Russell](ftse-russell.md), [MSCI indexes](msci-indexes.md), [S&P Dow Jones Indices](sp-dow-jones-indices.md) and [STOXX](stoxx.md), with fixed income as its core. For a hedge fund the use is mostly benchmarking and custom benchmark/ swap-reference indices rather than constituent-data sourcing. Category: [Index Constituent Licensing](../categories/index-constituents.md).

## Flags

- Bloomberg's own pages (www.bloomberg.com/professional) return HTTP 403; page text above comes from the professional.bloomberg.com mirror via fetcher summaries and a Bloomberg-supplied ETF Express article, not verbatim reads.
- Index counts differ by page: 50,000+ all indices (Bloomberg) versus about 40,000 fixed income (ETF Express); likely different scopes, not reconciled.
- Barclays-acquisition history is Wikipedia only; no primary source cached. Licence prices not published.
- Rating tension: category-standard fixed income benchmark (supports 5) versus no named hedge-fund users and unsourced AI/redistribution terms; rated 4 by the lower-tier rule.
- ESMA recognition effective 2026-01-01 and FCA authorisation 2019-10-16 are from Bloomberg's own page (summary).

## Sources

- [Product and licensing](../../raw/sources/2026-12-11-bloomberg-indices-product-licensing.md) (retrieved 2026-12-11)
- [Regulation and scale](../../raw/sources/2026-12-11-bloomberg-indices-regulation-scale.md) (retrieved 2026-12-11)
- [Bloomberg ownership notes (Barclays index deal)](../../raw/sources/2026-12-11-bloomberg-ownership-scale.md) (retrieved 2026-12-11)

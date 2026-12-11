---
name: S&P Dow Jones Indices
slug: sp-dow-jones-indices
kind: product
aka: []
website: https://www.spglobal.com/spdji/en/
company: S&P Global
parent_page: sp-global
categories: [index-constituents]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Joint venture S&P Dow Jones Indices LLC, established 2012-06: S&P Global 73%, CME Group 27% (S&P Global investor factbook, retrieved 2026-12-11)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [index-data]
delivery: [unverified]
history_depth: "From 1995-01 via ICE redistribution; S&P DJI own depth unverified"
latency: [eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 5
rating_note: "Owner of the S&P 500 and DJIA; benchmark standard for index licensing. Fund-level adoption not sourced; rated on category-defining scale."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---
## What it is

Index provider and licensor behind the S&P 500 and the Dow Jones Industrial Average, supplying index levels, constituents and index data to asset managers, ETF sponsors and data vendors. It is a joint venture, S&P Dow Jones Indices LLC, established in 2012-06 and owned 73% by S&P Global and 27% by CME Group (per the [S&P Global investor factbook](../../raw/sources/2026-12-11-sp-dow-jones-indices-ownership-factbook.md)). It is a product line of [S&P Global](sp-global.md).

## Data & coverage

- Index data covering the S&P 500 and Dow Jones Industrial Average, global coverage; as redistributed by ICE, history runs from 1995-01 at daily end-of-day frequency ([ICE catalog](../../raw/sources/2026-12-11-sp-dow-jones-indices-ice-catalog.md)).
- Per search-result summaries only (S&P pages returned 403 to the fetcher): end-of-day data covers equity, fixed income, commodity, ESG, factor and thematic indices, with levels, constituents and corporate actions. Unconfirmed from page text.
- Point-in-time constituent history: unverified.

## Delivery & access

- Via ICE Data Services ([ICE](ice.md)): ICE Connect, Consolidated History, Consolidated Feed, ICE Data API and ICE Data Files; native or normalized format. CUSIP/ISIN identifiers may need separate licensing (ICE catalog, retrieved 2026-12-11).
- Direct channels (snippet-level, unconfirmed): SFTP and APIs from S&P DJI; an "S&P Dow Jones Indices via Xpressfeed" listing on the S&P Global Marketplace. CME Group is reported to act as licensing agent for most real-time index data, with S&P DJI licensing end-of-day, historical and derived data itself.
- A third-party LSEG listing for S&P DJI exists in search results, but the LSEG page fetched did not mention S&P DJI, so `lseg` is not recorded in `available_via`.
- Pricing, free tier: unverified.

## AI readiness

Unverified. No API, MCP or LLM/agent licence terms were retrieved.

## Traction

- ICE describes S&P DJI as covering more index-based assets than any other provider; this is a vendor-side claim relayed by ICE.
- CME's 2011 release on the planned venture cited about $6 trillion benchmarked (2011, dated, not current; reported via search summary).
- Named hedge-fund customers: unverified.

## Position

Category-defining index owner: the S&P 500 and DJIA are reference benchmarks for passive products, derivatives and performance measurement, so most funds touch the data even without a direct licence. Peers: MSCI, FTSE Russell ([LSEG](lseg.md)), and ICE indices. For constituent and level data, buying through an existing platform such as ICE is possible; real-time and derivative use runs through CME licensing. Fees and terms were not sourced.

## Flags

- Ownership (S&P Global 73% / CME 27%) now sourced from the S&P Global factbook. CME's 27% (raised from 24.4% in 2013-04) comes from a search summary only.
- Seed sheet (2026-12-11): "Division of S&P Global (NYSE: SPGI)": partly contradicted. It is a majority-owned JV with CME Group, not wholly owned. Status recorded as `subsidiary` (majority-owned) on that basis.
- spglobal.com returned 403 to the fetcher; licensing, delivery and data-scope statements are snippet-only and left out of structured fields.
- Redistribution, AI-use terms and pricing: unverified.

## Sources

- [Ownership, S&P Global investor factbook](../../raw/sources/2026-12-11-sp-dow-jones-indices-ownership-factbook.md) (retrieved 2026-12-11)
- [ICE catalog listing and licensing search summary](../../raw/sources/2026-12-11-sp-dow-jones-indices-ice-catalog.md) (retrieved 2026-12-11)

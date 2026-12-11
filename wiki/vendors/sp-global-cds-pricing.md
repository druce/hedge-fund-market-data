---
name: S&P Global CDS pricing
slug: sp-global-cds-pricing
kind: product
aka: [S&P Global CDS pricing (ex-Markit)]
website: https://www.spglobal.com/market-intelligence/en/solutions/products/cds-pricing
company: S&P Global
parent_page: sp-global
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of S&P Global (NYSE: SPGI); IHS Markit merger completed 2022-02-28 per S&P press release"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [cds]
data_types: [prices-historical, evaluated-pricing, prices-realtime]
delivery: [flat-files-sftp, api, excel-add-in, web-app]
history_depth: "Single-name CDS from 2001, credit indices from 2004 (company brochure)"
latency: [real-time, intraday, eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Markit-origin independent CDS pricing; 700+ customers incl. major dealers (company claim); no named hedge funds found."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Independent CDS pricing and liquidity service covering single names, credit indices, tranches, options and sector curves, originated at Markit and now sold by S&P Global Market Intelligence. It is used for valuation (IPV, NAV), risk (CVA/XVA, FRTB, VaR), research and compliance, per the company brochure ([source](../../raw/sources/2026-12-11-sp-global-cds-pricing-brochure.md)).

## Data & coverage

Per the company brochure (PDF last modified 2022-04-25; figures may have moved since):

- Single names: about 3,800 entities, of which about 2,200 priced from observable data and about 1,600 evaluated from bond pricing; full term structure (14 tenors, 0m-30y), all tiers, doc clauses and currencies, real and standard recovery.
- Indices: all major credit indices including CDX and iTraxx (about 400 observable, 1,500 priced from constituents), plus tranches, options and sector curves.
- Inputs: company says 4M+ daily data points from 20+ market makers (books of record, live quotes, clearing submissions); updates every minute.
- History: single names from 2001, indices from 2004. Point-in-time treatment: unverified.
- Related Markit-branded products (ICE Clear, LCH, JSCC settlement prices, CDS sensitivities, RED reference data) exist; not researched here.

## Delivery & access

Delivered by SFTP flat files, API, Excel add-in and the Price Viewer web portal; feeds are EOD, same-day, intraday and live (CDS Live) ([brochure](../../raw/sources/2026-12-11-sp-global-cds-pricing-brochure.md)). Sold directly by [S&P Global](sp-global.md) (no public pricing found; pricing model unverified). S&P's own Marketplace lists the dataset ([listing](../../raw/sources/2026-12-11-sp-global-cds-pricing-marketplace-listing.md)); a Snowflake release (2024-10-09) appears only in search snippets, so no Snowflake channel is recorded. No free tier found.

## AI readiness

Unverified. No MCP server or LLM/RAG licence clause found for this dataset.

## Traction

Company claim: "700+ customers including all major market makers" (brochure, undated, file modified 2022-04-25). No named hedge-fund customers found. An S&P case study about a sovereign wealth fund using CDS-derived signals exists (search result, not opened: page blocked). `hf_traction` stays unverified.

## Position

A source of record for CDS curves and the Markit-origin standard for CDX/iTraxx and RED-linked CDS data, alongside dealer and clearing-house sources. Peers in this category are on the [CDS, Loans & Ratings](../categories/cds-loans-ratings.md) page. Buyers wanting only evaluated credit spreads from bonds may compare [S&P Global evaluated bond pricing](sp-global-evaluated-bond-pricing.md).

## Flags

- Seed sheet (2026-12-11) said "Product of S&P Global (NYSE: SPGI); IHS Markit merged 2022-02": confirmed by the S&P press release (merger completed 2022-02-28). The product page URL in the register (`.../solutions/products/cds-pricing`) was not confirmed; live S&P pages for this product are `.../single-name-pricing-data` and `.../credit-index-pricing-data` (both returned 403 to the fetcher; seen in search results only). Website field left as scaffolded.
- spglobal.com and the SEC returned 403 to the fetcher; current pricing, feed list and customer count could not be re-verified against a 2026 page.
- Snowflake availability (2024-10-09 release; 2026-02-03 listing update) is snippet-only: unverified.

## Sources

- [Brochure: CDS Pricing Data](../../raw/sources/2026-12-11-sp-global-cds-pricing-brochure.md) (retrieved 2026-12-11)
- [S&P Global Marketplace listing](../../raw/sources/2026-12-11-sp-global-cds-pricing-marketplace-listing.md) (retrieved 2026-12-11)
- [S&P Global / IHS Markit merger completion release](../../raw/sources/2026-12-11-sp-global-cds-pricing-ihs-markit-merger-release.md) (retrieved 2026-12-11)

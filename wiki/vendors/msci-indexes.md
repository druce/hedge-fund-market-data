---
name: MSCI indexes
slug: msci-indexes
kind: product
aka: []
website: https://www.msci.com/indexes
company: MSCI
parent_page: msci
categories: [index-constituents]
subcategory: null
listed: true
status: public
ownership_note: "MSCI Inc., SEC registrant (CIK 0001408198); 10-K for FY2025 filed 2026-02-06. NYSE ticker per seed sheet only."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Company-reported hedge fund subscription run-rate growth of 13% (all MSCI products, not index-specific), Q4 2025 call summary, 2026-01; no named funds"
asset_classes: [equities, multi-asset]
data_types: [index-data]
delivery: [unverified]
history_depth: "Real-time index history from 2002; constituent event history from 2007 (per MSCI data-modules page, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 5
rating_note: "Index provider of record: USD 22.8T AUM benchmarked (company, 2026-06) and USD 770.7M FY2025 asset-based fees; no named hedge funds."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Equity (and some fixed-income, commodity and private-asset) benchmark index family, licensed to asset managers, ETF issuers, exchanges and data vendors. MSCI's index page lists nine categories: Market Cap, Climate, Sustainability, Factors, Fixed Income, Thematic, Custom, Private Assets and Commodities. It is the index-licensing product of [MSCI](msci.md); the risk and factor line is [MSCI Barra](msci-barra.md). See [Index Constituent Licensing](../categories/index-constituents.md).

## Data & coverage

- MSCI states 239,000+ equity indexes, 18,700+ calculated in real time, and 4,004 equity indexes in its public index search (as of 2026-12-11) ([overview](../../raw/sources/2026-12-11-msci-indexes-overview.md)).
- Add-on index data modules: constituent event history (since 2007), real-time index history (from 2002, ~10,000 benchmark indexes), index fundamentals (31 data points, monthly, ACWI IMI), and a Real Assets module (250+ indexes) ([data modules](../../raw/sources/2026-12-11-msci-indexes-data-modules.md)).
- Custom indexes are offered on request. Constituent and methodology lookups are public on the website; full constituent files are licensed (terms not published).

## Delivery & access

- Public web tools: real-time index data, index profile tool, constituents lookup, ticker-code spreadsheet.
- Channel for licensed files (SFTP, API, cloud) is not stated on the pages cached; MSCI directs enquiries to client service. Delivery format and API: unverified.
- Third-party carriage: FactSet adopted MSCI's Integrated Client File format in 2011 (WatersTechnology, 2011-02-07), a dated data point; current availability through [FactSet](factset.md), [Bloomberg](bloomberg.md) or others is unverified.

## AI readiness

Unverified. No licence clause on LLM, RAG or agent use was found in cached sources.

## Traction

- Company reports USD 22.8 trillion of AUM benchmarked to MSCI indexes (as of 2026-06-30) and USD 2.8 trillion in linked equity ETFs.
- FY2025 asset-based fees were USD 770.7M (+17.2%), driven by ETFs and non-ETF indexed funds; run rate USD 852M per a call summary ([FY2025 results](../../raw/sources/2026-12-11-msci-indexes-fy2025-results.md)). These fees are paid by fund sponsors, not by hedge-fund data buyers.
- Hedge fund subscription run-rate growth of 13% is reported for MSCI overall, not the index line. No named hedge-fund customers were found.

## Position

Category-standard benchmark provider: most buy-side performance, ETF and derivative benchmarking references MSCI indexes. For a hedge fund the practical purchase is constituent/weight files and index data modules for benchmarking and factor work, or custom indexes. Often bundled with [MSCI Barra](msci-barra.md) analytics under the [MSCI](msci.md) relationship.

## Flags

- Ticker "NYSE: MSCI" is per the seed sheet (2026-12-11) and not shown on a cached source; the registrant (MSCI Inc.) and 10-K filing are sourced.
- The FY2025 results excerpt was read via search excerpts because the wire page returned 403; verify figures against the release or 10-K.
- Pricing, redistribution and AI-use terms are not public on pages reviewed: unverified.

## Sources

- [MSCI indexes overview](../../raw/sources/2026-12-11-msci-indexes-overview.md) (retrieved 2026-12-11)
- [MSCI index data modules](../../raw/sources/2026-12-11-msci-indexes-data-modules.md) (retrieved 2026-12-11)
- [MSCI FY2025 results and 10-K](../../raw/sources/2026-12-11-msci-indexes-fy2025-results.md) (retrieved 2026-12-11)

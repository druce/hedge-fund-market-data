---
name: FTSE Russell
slug: ftse-russell
kind: product
aka: []
website: https://www.lseg.com/en/ftse-russell
company: London Stock Exchange Group (LSEG)
parent_page: lseg
categories: [index-constituents]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Trading name of several LSEG entities, including Frank Russell Company (LSEG, 2025-10 source)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Hedge funds listed among target client groups on FTSE Russell site (search snippet, 2026-12-11); no named funds found"
asset_classes: [equities, corporate-bonds, govt-bonds, commodities, multi-asset]
data_types: [index-data, reference-data, corporate-actions]
delivery: [flat-files-sftp, streaming-feed, web-app]
history_depth: unverified
latency: [real-time, eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [lseg]
direct: "true"
rating: 5
rating_note: Russell 2000 and FTSE benchmarks; company claims ~$18.1T benchmarked (2025); near-universal index standard; no named HF clients
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Index provider licensing equity, fixed income and multi-asset benchmark indices, including the Russell US indices and the FTSE global indices, as constituent, weight and level data.

FTSE Russell is part of [LSEG](lseg.md). Its site lists 11 index categories: equity, fixed income, real estate, infrastructure, digital assets, benchmark rates, dividend, sustainable investment, factor and smart beta, Shariah-compliant, and multi-asset ([overview](../../raw/sources/2026-12-11-ftse-russell-overview.md)). The Russell 2000 launched in 1984 as the first small-cap benchmark ([CME licence and Russell 2000](../../raw/sources/2026-12-11-ftse-russell-cme-licence-russell2000.md)).

## Data & coverage

- Asset classes on the LSEG indices page: equity, fixed income, FX, commodities, alternatives; plus multi-asset ([delivery](../../raw/sources/2026-12-11-ftse-russell-data-delivery.md)).
- Equity families: global, regional, ESG, factor-based, diversity. Fixed income: government, corporate, inflation-linked, emerging market.
- Data products: end-of-day index performance and constituent-level data with notices and corporate-action tracking; Daily Events Monitor; Russell US Indices Characteristics (30+ characteristics for Russell 3000 / 3000E security files); real-time valuations for over 1,000 indices.
- History: Russell index levels updated daily; FTSE monthly levels and returns updated quarterly; constituents and weights for selected indices quarterly in arrears. ESG data back to 2002 and point-in-time ESG scores from 2017 (LSEG page). Depth for other indices is not publicly documented.
- Russell 2000 moves from annual (June) to twice-yearly (June and December) reconstitution starting June 2026 (LSEG, as of 2026-12-11).
- Total index count: unverified (an LSEG page shows "1 million+" without saying what it counts).

## Delivery & access

- Per the subscribe page: FTP, web portals or third-party platforms; real-time via GDS or third-party providers. 15- and 60-second pulsed snapshots plus streaming updates. No API is mentioned on that page. A search snippet of another LSEG page mentions API, Excel, SFTP and CSV/JSON/XML, but was not confirmed on an opened page.
- Index data is also integrated into [LSEG](lseg.md) data products. Whether it is carried by [Bloomberg](bloomberg.md) or [FactSet](factset.md) is unverified.
- Pricing: unverified (no public price list found).
- Point-in-time for constituents: unverified.

## AI readiness

Unverified. LSEG states that use and distribution of its data require a licence from LSEG or its licensors; no AI-specific clause was found.

## Traction

- Company claim (2025-10-15): about $18.1 trillion benchmarked to FTSE Russell indexes. Separate LSEG claim: about $11.8 trillion tied to Russell US indexes at end-2024, roughly 15% to the Russell 2000.
- CME Group holds an exclusive licence for futures and options on FTSE Russell indexes, extended in 2025-10 by 12 years; over 573 million contracts traded since 2015 and YTD average daily volume of 306,000 contracts (company press release).
- Hedge funds appear among the target client groups on the vendor site; no named hedge-fund licensees found.

## Position

Russell and FTSE benchmarks are reference indices for passive funds, derivatives and performance measurement, so a front office usually meets them as benchmark constituents and index-derivatives underlyings rather than as a data purchase. Competes with index providers such as [MSCI](msci.md) and [S&P Global](sp-global.md) in [Index Constituent Licensing](../categories/index-constituents.md).

## Flags

- Ownership set from the curator's parent map and consistent with the LSEG source ("trading name of several LSEG entities"); no acquisition date sourced here.
- Per the seed sheet (2026-12-11): "Product of LSEG (LSE: LSEG)". Consistent with the LSEG pages.
- Benchmarked-asset figures ($18.1T all FTSE Russell; $11.8T Russell US) cover different scopes and dates and are company claims.
- Pricing, point-in-time, API availability and AI-use terms unverified.

## Sources

- [FTSE Russell overview](../../raw/sources/2026-12-11-ftse-russell-overview.md) (retrieved 2026-12-11)
- [CME licence extension and Russell 2000](../../raw/sources/2026-12-11-ftse-russell-cme-licence-russell2000.md) (retrieved 2026-12-11)
- [Data delivery and packages](../../raw/sources/2026-12-11-ftse-russell-data-delivery.md) (retrieved 2026-12-11)

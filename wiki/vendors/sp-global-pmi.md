---
name: S&P Global PMI
slug: sp-global-pmi
kind: product
aka: []
website: https://www.pmi.spglobal.com/
company: S&P Global
parent_page: sp-global
categories: [macro-economic]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of S&P Global (NYSE: SPGI); line came via the 2022 IHS Markit merger, per S&P release 2023-05-22."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [macro-economic]
delivery: [terminal-desktop, api, flat-files-sftp, cloud-share, excel-add-in]
history_depth: "From 1992 per LSEG catalogue listing; S&P-direct depth unverified"
latency: [periodic]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [lseg]
direct: "true"
rating: 4
rating_note: Widely followed headline survey indicator (40+ countries), carried by S&P CIQ Pro and LSEG; named fund use unsourced.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Monthly business-survey indicators (Purchasing Managers' Index, PMI) for manufacturing and services across 40+ countries, published by S&P Global Market Intelligence. The series came to S&P Global through the 2022 merger with IHS Markit ([S&P release, 2023-05-22](../../raw/sources/2026-12-11-sp-global-pmi-capiq-pro-release.md)). It is a macro data product under [S&P Global](sp-global.md), in [Macro & Economic Data](../categories/macro-economic.md).

## Data & coverage

- More than 40 countries, monthly (S&P release, 2023-05-22).
- Per the LSEG catalogue listing: North America, Asia/Pacific, EMEA, Latin America & Caribbean; measures include output, new orders, employment, supplier delivery times and price pressures where available; monthly; history from 1992 ([LSEG catalogue](../../raw/sources/2026-12-11-sp-global-pmi-lseg-catalogue.md)).
- S&P research says flash estimates (typically 85-90% of final responses) appear about a week before the final release (search-snippet level; [findings](../../raw/sources/2026-12-11-sp-global-pmi-search-findings.md)).
- Point-in-time / revision history: unverified.

## Delivery & access

- Headline indicators on S&P Capital IQ Pro and on the S&P Global Marketplace (S&P release, 2023-05-22).
- Direct data requests: the PMI release site points to economics@spglobal.com (snippet-level; not opened).
- Redistributed by [LSEG](lseg.md), whose catalogue lists many delivery methods (API, SFTP, cloud, Snowflake, Excel and others) for its PMI entry; LSEG states no pricing or terms ("contact LSEG").
- Carriage by Bloomberg, FactSet, Macrobond: unverified.

## AI readiness

Unverified. No licence clause on LLM, agent or RAG use was found.

## Traction

S&P describes the PMI as "globally well-known and closely followed by the market" (S&P executive quote, 2023-05-22; company claim). S&P publishes research on PMI-based sector-rotation and allocation backtests (2023-09, 2025-08), which are its own claims. No named hedge-fund or asset-manager customers found.

## Position

A source of record for survey-based activity indicators, with broad market visibility, sold by S&P directly and via LSEG. Rated 4: scale and category standing are strong, but named buy-side customers are unsourced.

## Flags

- Per the seed sheet (2026-12-11): "Product of S&P Global (NYSE: SPGI)". Ownership by S&P Global is consistent with the 2023-05-22 S&P release; the NYSE listing is not sourced here.
- Pricing, licence terms, point-in-time availability and AI-use terms are not public in anything retrieved. The spglobal.com and pmi.spglobal.com sites returned 403 to the fetcher; the marketplace page returned only its title.

## Sources

- [S&P release on PMI headline indicators in Capital IQ Pro](../../raw/sources/2026-12-11-sp-global-pmi-capiq-pro-release.md) (retrieved 2026-12-11)
- [LSEG catalogue listing](../../raw/sources/2026-12-11-sp-global-pmi-lseg-catalogue.md) (retrieved 2026-12-11)
- [Search findings: access route and research claims](../../raw/sources/2026-12-11-sp-global-pmi-search-findings.md) (retrieved 2026-12-11)

---
name: Intex
slug: intex
kind: vendor
aka: [Intex (structured credit / CLO)]
website: https://www.intex.com/
company: null
parent_page: null
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: independent
ownership_note: "Describes itself as privately held and independent (company site, 2026-12-11); owner and any investors not identified."
verify_after: null
founded: 1985
hq: "Needham, Massachusetts (near Boston); offices in London and Shanghai"
funding: unverified
hf_traction: unverified
asset_classes: [structured-credit, loans]
data_types: [credit-intelligence, reference-data]
delivery: [api, excel-add-in]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Structured-finance cashflow model library (50,000+ deals) embedded in Aladdin, FactSet, MSCI, ICE; direct hedge-fund use not sourced"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Cashflow-model and analytics provider for securitized debt (RMBS, ABS, CMBS, CLO), selling deal models through its own software, APIs and Excel plug-ins and through third-party platforms. Intex describes itself as independent, privately held and founded in 1985 ([source](../../raw/sources/2026-12-11-intex-company-products.md)).

## Data & coverage

- Models for more than 50,000 deals built and maintained over about 30 years, covering nearly all public and many private global securitizations (company claim, 2026-12-11).
- Company claims close to 100% coverage of US-issued deals in supported sectors and of UK and continental European structured fixed-income securities; expanding into Australia, China, Japan and Latin America.
- Sectors named: RMBS, ABS, CMBS, CLO (also TruPS, CDO, CLN).
- Intex takes in data and models from others, including Andrew Davidson & Co., ICE/AFT, CoStar, European Data Warehouse, IHS Markit, Kroll Bond Rating Agency, Morningstar Credit Ratings and Solve ([partners](../../raw/sources/2026-12-11-intex-partners.md)).
- History depth and point-in-time behaviour: unverified.

## Delivery & access

Company site lists user-interface platforms, client-resident and web-service APIs, Excel plug-ins, and integrations in third-party products. Latency is not stated.

The partners page lists platforms that embed Intex functionality, including Aladdin by BlackRock, [FactSet](factset.md), MSCI, ICE, SS&C, Numerix PolyPaths, Murex and Nasdaq Calypso. Bloomberg is not named on that page, so no `available_via` slug is set: [FactSet](factset.md) is the only listed integrator that is an aggregator slug, and the page says integration, not resale of the dataset, so it is left out pending a source on how it is sold.

## AI readiness

Unverified. No licence, redistribution or AI-use terms found on public pages.

## Traction

Customer types per the company site: investors, issuers, underwriters, arrangers, dealers and rating agencies. No named hedge-fund customers found in cached sources (searched 2026-12-11). Embedding in widely used buy-side systems (see Delivery) is evidence of market-standard status for structured-credit cashflows, not of hedge-fund direct use.

## Position

Specialist source for deal-level structured-credit cashflow modelling, used as an engine inside portfolio, risk and trading systems as well as directly. Complements evaluated pricing and ratings in [CDS, Loans & Ratings](../categories/cds-loans-ratings.md). Rated 4: long-running, many named platform integrations, but buy-side direct adoption and pricing are unsourced.

## Flags

- Per the seed sheet (2026-12-11): "Independent (unverified)". Company site says privately held and independent; no third-party confirmation of ownership or investors.
- Pricing, licence terms and customer names unverified.
- Coverage figures are company claims.

## Sources

- [Intex company and products](../../raw/sources/2026-12-11-intex-company-products.md) (retrieved 2026-12-11)
- [Intex partners](../../raw/sources/2026-12-11-intex-partners.md) (retrieved 2026-12-11)

---
name: Trepp
slug: trepp
kind: vendor
aka: []
website: https://www.trepp.com/
company: null
parent_page: null
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: acquired-pending
ownership_note: "Fitch Group agreed 2026-04-30 to acquire Trepp from Rothermere Continuation Holdings (parent of DMGT); close unconfirmed as of 2026-12-11."
verify_after: 2027-01-31
founded: "1979 (per Cherre vendor listing)"
hq: "New York (offices in New York and London per Cherre listing)"
funding: unverified
hf_traction: unverified
asset_classes: [structured-credit, loans]
data_types: [credit-intelligence, entity-data, fundamentals]
delivery: [unverified]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: 'Long-established CMBS/CRE data provider (since 1979, ~USD 1B Fitch deal); named hedge-fund users not found.'
rating_date: 2026-12-11
seed_refs: [curator-addition-2026-12-11]
last_verified: 2026-12-11
---

## What it is

Data, analytics and software provider for commercial mortgage-backed securities (CMBS), commercial real estate (CRE) and bank-lending markets, founded 1979 and based in New York with a London office (per the [Cherre listing](../../raw/sources/2026-12-11-trepp-cherre-listing.md)).

## Data & coverage

- Loan Universe: securitized CRE loan and property data, "all US CMBS properties" per the Cherre listing; property types include hotel, industrial, medical, multifamily, office, retail, storage, student and senior housing.
- TreppData Feed: CMBS loan and property data with property-level operating-expense detail; CRE income-statement aggregates by property type, market and state.
- TreppWire daily CMBS/CRE credit commentary exists per a search snippet only (not opened at source). History depth and point-in-time handling: unverified.

Source: [Cherre listing](../../raw/sources/2026-12-11-trepp-cherre-listing.md).

## Delivery & access

Unverified. A "TreppData Feed" is named, but no source states format, API or frequency. A WatersTechnology article (date uncertain, see sources) says Trepp CMBS Analytics runs on Bloomberg Professional; current Bloomberg availability not checked. Pricing: unverified; the Cherre listing routes to a "Request More Info" form. trepp.com could not be fetched.

## AI readiness

Unverified. A search snippet quotes a Trepp executive describing a shift toward an "AI-powered insights and analytics platform"; no source on MCP, API or AI licence terms was found.

## Traction

No named hedge-fund customers found. A third-party blog snippet says products target institutional bond investors, broker-dealers and hedge funds (weak, unopened at source). Scale evidence: Fitch Group's agreed deal, reported at about USD 1 billion in cash per Baker McKenzie via the [deal release](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-trepp-deal.md).

## Position

Specialist CMBS/CRE credit-data vendor, adjacent to ratings and credit-research products; if the deal closes it becomes a wholly owned subsidiary of Fitch Solutions, alongside [Fitch Solutions ratings data](fitch-solutions-ratings-data.md). Category: [CDS, Loans & Ratings](../categories/cds-loans-ratings.md).

## Flags

- Deal: Fitch Group signed a definitive agreement 2026-04-30 to acquire Trepp, with close expected Q2 2026 subject to Hart-Scott-Rodino clearance. Searches on 2026-12-11 found no closing announcement and no report of the deal being blocked. Kept as `acquired-pending`; verify close.
- Rating note: scale is shown by age and deal size, but no buy-side adoption evidence was found, so 3 rather than 4.
- Delivery, API, pricing and licence terms are unsourced (trepp.com blocked to fetchers).

## Sources

- [Fitch Group agreement to acquire Trepp](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-trepp-deal.md) (retrieved 2026-12-11)
- [Cherre vendor listing](../../raw/sources/2026-12-11-trepp-cherre-listing.md) (retrieved 2026-12-11)
- [Trade press and search leads](../../raw/sources/2026-12-11-trepp-trade-press.md) (retrieved 2026-12-11)

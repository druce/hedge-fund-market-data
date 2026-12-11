---
name: Hazeltree
slug: hazeltree
kind: vendor
aka: []
website: https://www.hazeltree.com/
company: null
parent_page: null
categories: [securities-lending-flows]
subcategory: null
listed: true
status: independent
ownership_note: "Minority growth investors FINTOP Capital and Hamilton Lane (2022-08); no PE control sourced."
verify_after: null
founded: unverified
hq: "New York, NY (2022 release; not on current homepage)"
funding: "$14M strategic round led by FINTOP Capital with Hamilton Lane (2022-08)"
hf_traction: "Homepage logos incl. Neuberger Berman, KKR, BlackRock, EQT, Barclays; 300+ clients claimed (company claim, 2026-12-11)"
asset_classes: [multi-asset]
data_types: [securities-lending]
delivery: [web-app]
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
rating_note: Established treasury/liquidity SaaS, 300+ clients and large-manager logos (company claims); a workflow tool, not a data feed.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Cloud treasury and liquidity-management software for hedge funds and other alternative asset managers, covering cash, margin, collateral and financing, with a securities-finance module. It is workflow software rather than a data feed: buyers are fund treasury, operations and finance teams ([homepage](../../raw/sources/2026-12-11-hazeltree-homepage.md)).

## Data & coverage

Products listed on the homepage (2026-12-11): Treasury, Liquidity, Margin Replication, Data Insights, Sweeps, Finance (securities finance, margin and collateral) and Mobile Approver. The page does not describe securities-lending data itself (rates, availability, short interest); `data_types: [securities-lending]` reflects only the Finance module's scope. Asset class detail, history depth, latency and point-in-time: unverified.

## Delivery & access

SaaS, per the homepage. Sold directly; no source shows resale through Bloomberg, FactSet, LSEG or marketplaces, so `available_via` is empty. API, file or feed options: unverified. Pricing and free tier: unverified.

## AI readiness

Unverified. No source on APIs for AI use, MCP, or licence terms.

## Traction

Company claims 300+ clients and over $4T in client assets; logos shown include Neuberger Berman, KKR, BlackRock, EQT and Barclays ([homepage](../../raw/sources/2026-12-11-hazeltree-homepage.md), claims, not independently verified). Funding: $14M led by FINTOP Capital with Hamilton Lane, 2022-08-23 ([release](../../raw/sources/2026-12-11-hazeltree-investment-round.md)); recorded, not scored.

## Position

A treasury and collateral workflow vendor sitting adjacent to the data providers in [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md). It is not a substitute for a securities-lending data feed or short-interest dataset; the fit with this category is borderline. Buy it for treasury, margin and financing management, and source lending and short-interest data elsewhere.

## Flags

- Seed sheet said "PE-backed (investors unverified)". Sourced evidence shows minority growth investors (FINTOP Capital, Hamilton Lane, 2022-08), not control; aggregator listings name other investors (one names Bendigo Partners as PE owner) and give founding years 2005, 2009 and 2011. Ownership, status and founding stay unconfirmed; `status: independent` is provisional.
- Acquisition of Siman Systems (margin replication and financing analytics, London): announced 2025-08-05/06, reported as completed ("Hazeltree acquires"), terms undisclosed. Source is trade press relaying the company release; the Business Wire original returned 403 ([article](../../raw/sources/2026-12-11-hazeltree-siman-acquisition.md)).
- Category fit: a treasury workflow tool rather than a data product; curator may wish to review placement.

## Sources

- [Hazeltree homepage](../../raw/sources/2026-12-11-hazeltree-homepage.md) (retrieved 2026-12-11)
- [Siman Systems acquisition](../../raw/sources/2026-12-11-hazeltree-siman-acquisition.md) (retrieved 2026-12-11)
- [2022 investment round](../../raw/sources/2026-12-11-hazeltree-investment-round.md) (retrieved 2026-12-11)

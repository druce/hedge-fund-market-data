---
name: Deutsche Börse Market Data + Services
slug: deutsche-borse-market-data-services
kind: product
aka: []
website: https://www.mds.deutsche-boerse.com/mds-en
company: Deutsche Börse Group
parent_page: deutsche-borse
categories: [realtime-tick-derivatives]
subcategory: exchange-direct-historical
listed: true
status: subsidiary
ownership_note: "Business unit of Deutsche Börse Group; the MD+S site carries a Deutsche Börse Group 2026 copyright and does not state ownership directly (2026-12-11)."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Hedge funds listed as a customer type by the vendor, no named clients (company claim, 2026-12-11)"
asset_classes: [equities, futures, options, fx, multi-asset]
data_types: [prices-realtime, prices-delayed, prices-historical, tick-order-book, index-data, reference-data]
delivery: [streaming-feed, flat-files-sftp, web-app]
history_depth: unverified
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Primary source of Xetra/Eurex data, group-owned; buy-side use only claimed generically, no named funds."
rating_date: 2026-12-11
seed_refs: [curator-addition-2026-12-11]
last_verified: 2026-12-11
---

## What it is

Exchange market-data distributor and analytics unit of Deutsche Börse Group, selling proprietary Xetra and Eurex data (real-time, delayed, historical, index and reference data) plus the cloud-based A7 analytics platform. It also redistributes partner data such as 360T, Kaiko and several non-European exchanges ([portfolio](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-portfolio.md)). Part of [Deutsche Börse](deutsche-borse.md); the parent page does not yet cover it.

## Data & coverage

- Real-time data for spot markets, derivatives, indices (ISS STOXX), energy and commodities, fixed income, FX and digital assets; DAX and STOXX index data; reference data and statistics ([portfolio](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-portfolio.md)).
- Historical: Eurex and Xetra data via the Data Shop and Eurex File Service; A7 holds order-by-order Eurex and Xetra history plus EEX, and CME Group (CBOT, CME, COMEX, NYMEX) historical derivatives data on a t+1 basis from June 2022 ([A7/CME release](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-a7-cme.md)). History depth: unverified.
- Data Shop scale (100+ TB) comes from a search-result summary only; treat as unverified.

## Delivery & access

Real-time feeds, delayed data, Eurex File Service (historical files), Host File Service, WSS Online Plus, MD+S interactive web portal, A7 cloud platform, and on-chain publication via Chainlink ([portfolio](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-portfolio.md)). The site states no latency figures; the `real-time`/`delayed`/`eod` values reflect product types listed, not measured latency. Licensing documents: Agreements & Guidelines, Data Usage Declaration, Market Data Dissemination Agreement. Pricing: unverified.

## AI readiness

Unverified. No AI/LLM licence terms or MCP delivery found.

## Traction

The vendor lists analysts, algo traders, banks, hedge funds, asset managers and vendors as customers; no named clients, counts or revenue are given ([portfolio](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-portfolio.md), [A7/CME release](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-a7-cme.md)). No named hedge-fund user found in searches on 2026-12-11.

## Position

Primary-source exchange data for Xetra and Eurex, so the reference choice for European equity and derivatives order-book history; competes with normalized tick vendors that resell it. A7 adds hosted analysis without a client data warehouse. Rated on exchange-group scale and primary-source status, with buy-side adoption evidenced only generically.

## Flags

- Ownership set from the curator's parent map; the MD+S site shows a Deutsche Börse Group copyright but no explicit ownership statement.
- Group segment reporting does not say where MD+S sits ([FY2025 release](../../raw/sources/2026-12-11-deutsche-borse-fy2025-results.md)); the parent page notes it has no page of its own.
- Pricing, history depth, AI-use terms and named customers unverified.
- No open M&A item names this unit; the pending ISS STOXX minority purchase affects STOXX/ISS data it redistributes, see [Deutsche Börse](deutsche-borse.md).

## Sources

- [MD+S portfolio and about-us](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-portfolio.md) (retrieved 2026-12-11)
- [A7 / CME Group press release](../../raw/sources/2026-12-11-deutsche-borse-market-data-services-a7-cme.md) (retrieved 2026-12-11)
- [Deutsche Börse FY2025 results](../../raw/sources/2026-12-11-deutsche-borse-fy2025-results.md) (retrieved 2026-12-11)

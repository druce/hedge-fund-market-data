---
name: STOXX
slug: stoxx
kind: product
aka: [STOXX (ISS STOXX)]
website: https://www.stoxx.com/
company: Deutsche Börse Group
parent_page: deutsche-borse
categories: [index-constituents]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Part of ISS STOXX within Deutsche Börse Group. DB agreed 2026-02-11 to buy General Atlantic's remaining 20% of ISS STOXX; close not confirmed as of 2026-12-11."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [index-data, corporate-actions]
delivery: [unverified]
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
rating_note: "Major index provider (10,000+ indices) in Deutsche Börse Group, ETF/asset-manager licensing; no named hedge-fund use sourced."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Index provider that publishes and licenses benchmark and custom equity-led indices (over 10,000 per its own site, as of 2026-12-11), including the STOXX Europe 600, and sells index data. It is part of ISS STOXX, a subsidiary of [Deutsche Börse](deutsche-borse.md) ([release](../../raw/sources/2026-12-11-stoxx-db-iss-stoxx-stake-release.md)).

## Data & coverage

- Over 10,000 indices published under registered trademarks; ISS STOXX offers "benchmark and custom indices across asset classes and geographies" (company descriptions).
- Data products listed on the licensing page: end-of-day index values and divisors, currency rates, corporate actions, periodic review information and selection lists, monthly data, simulation files, factsheets and components, iNAV, academic data, data vendor codes ([source](../../raw/sources/2026-12-11-stoxx-index-licensing.md)).
- History depth, point-in-time availability and per-index asset-class split: unverified.

## Delivery & access

- Product licensing is direct: issuers of ETFs, funds, structured products, notes, OTC options and swaps must sign an index licensing agreement with STOXX. Client segments named: asset managers, asset owners, ETF issuers, sell side ([source](../../raw/sources/2026-12-11-stoxx-index-licensing.md)).
- A 2022-08 Deutsche Börse product sheet (secondary extract) says real-time STOXX index data reaches clients via CEF Core and information suppliers (data vendors) ([source](../../raw/sources/2026-12-11-stoxx-db-product-sheet.md)).
- Delivery formats, latency tiers and whether Bloomberg, FactSet or LSEG carry it as a sold channel: unverified.

## AI readiness

Unverified. The licensing page states no redistribution or AI-use terms; the Conditions of use and Index regulations pages were not read.

## Traction

- Company figures (2026-02-11 release, whole ISS STOXX): about 5,500 clients, 3,800+ staff ([source](../../raw/sources/2026-12-11-stoxx-db-iss-stoxx-stake-release.md)).
- Index licensing examples from the STOXX site (search extract, not cached): ETF/fund underlyings licensed to Franklin Templeton and Kairos Partners.
- Named hedge-fund use: unverified.

## Position

Established index provider under Deutsche Börse, sold mainly to product issuers and asset managers; hedge-fund use is likely as benchmark and universe definition, but that is not sourced. Competes with the other providers in [Index Constituent Licensing](../categories/index-constituents.md).

## Flags

- Ownership: seed map (Deutsche Börse Group, parent `deutsche-borse`) is consistent with the 2026-02-11 release, which places STOXX inside ISS STOXX under Deutsche Börse.
- Open item resolved partly: DB agreed 2026-02-11 to buy General Atlantic's 20% of ISS STOXX (EUR 1.1bn, two tranches, GA exit expected end of March 2026). No completion announcement found as of 2026-12-11; a Börsen-Zeitung headline implies completion but no primary close notice was opened. Treat as agreed, close unconfirmed. This affects the ISS STOXX stake only; STOXX stays a DB subsidiary either way.
- Prior branding: Qontigo (2019 combination of Axioma, DAX, STOXX) per secondary extract.

## Sources

- [Deutsche Börse release on GA's ISS STOXX stake](../../raw/sources/2026-12-11-stoxx-db-iss-stoxx-stake-release.md) (retrieved 2026-12-11)
- [STOXX index licensing page](../../raw/sources/2026-12-11-stoxx-index-licensing.md) (retrieved 2026-12-11)
- [Deutsche Börse STOXX product sheet, 2022-08](../../raw/sources/2026-12-11-stoxx-db-product-sheet.md) (retrieved 2026-12-11)

---
name: Wood Mackenzie
slug: wood-mackenzie
kind: vendor
aka: []
website: https://www.woodmac.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Owned by an affiliate of Veritas Capital since 2023-02-02 (bought from Verisk)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [commodities]
data_types: [physical-flows, commodity-prices]
delivery: [api, web-app]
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
rating_note: "Long-established energy/resources intelligence house (~50 yrs, PE-owned); no named buy-side customers found"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Commercial intelligence provider for energy, renewables and natural resources, selling research, data and analytics through its Lens platform. It describes itself as having nearly 50 years of experience; since 2023-02-02 it has been owned by an affiliate of Veritas Capital, which bought it from Verisk ([source](../../raw/sources/2026-12-11-wood-mackenzie-veritas-acquisition.md)).

## Data & coverage

Lens platforms cover Power & Renewables, Hydrogen, Upstream, Subsurface, Gas & LNG, Metals & Mining, Carbon, Emissions and Energy Transition (vendor page, 2026-12-11). It is asset-level and market fundamentals data and analysis rather than a price-reporting service. History depth, update frequency and point-in-time treatment: unverified ([source](../../raw/sources/2026-12-11-wood-mackenzie-lens-direct.md)).

## Delivery & access

Lens Direct offers an API (OData standards, with a query-building web interface), bulk download for loading into a client's own warehouse, and a geospatial feed for GIS tools. The Lens Power page says data can feed Excel, Power BI, Spotfire and Tableau. No pricing is published; access is by demo request. No aggregator listing (Bloomberg, FactSet, LSEG, Snowflake, etc.) was found, so `available_via` is empty.

## AI readiness

The Lens overview is marketed as "AI-powered"; an "Insight Assistant" (powered by Synoptic) answers questions from Wood Mackenzie's written reports. No MCP server found. Licence terms on LLM use, training or RAG were not read: unverified.

## Traction

No hedge funds or asset managers are named in any source opened. Third-party profiles describe clients as large corporations and governments. hf_traction: unverified.

## Position

A long-standing source of record for upstream oil and gas, power and metals-and-mining fundamentals, aimed mainly at corporates, utilities and governments rather than the buy side. Rated 3: scale and tenure are substantial, but buy-side use is undocumented. Compare with [Kpler](kpler.md) and others in [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md).

## Flags

- Seed sheet (2026-12-11): "PE-backed (Veritas Capital, from Verisk 2023)". Confirmed: deal closed 2023-02-02 per the completion release. Deal price not confirmed from a primary source (press reported about $3.1-3.3bn).
- HQ, founding year, headcount and revenue not stated in cached sources.
- Wood Mackenzie's own site is partly blocked to fetchers (403/404); some detail comes via search-result text only and is excluded.

## Sources

- [Veritas Capital acquisition](../../raw/sources/2026-12-11-wood-mackenzie-veritas-acquisition.md) (retrieved 2026-12-11)
- [Lens Direct delivery and coverage](../../raw/sources/2026-12-11-wood-mackenzie-lens-direct.md) (retrieved 2026-12-11)

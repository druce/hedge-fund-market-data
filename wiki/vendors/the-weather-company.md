---
name: The Weather Company
slug: the-weather-company
kind: vendor
aka: []
website: https://www.weathercompany.com/
company: null
parent_page: null
categories: [weather]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Owned by Francisco Partners; carve-out from IBM completed 2024-02-01 (primary: Francisco Partners release)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [commodities]
data_types: [weather]
delivery: [api]
history_depth: "History on Demand: gCOD hourly from 2015-06, AgE from 2020-03; max 5 years per query"
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: "30-day trial, registered businesses only: 50K calls/day (2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Large PE-owned weather-data provider with public API tiers; no named hedge-fund customers found, so held at 3."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Weather-data and forecasting provider selling forecast, observation and historical-weather APIs plus sector software (aviation, media), alongside consumer properties such as The Weather Channel and Weather Underground. For a front office it is a source of weather inputs for energy, power and commodity models rather than a finance-specific product.

Per Francisco Partners (2024-02-01), it was carved out of IBM and now operates as a standalone company led by CEO Sheri Bachstein ([source](../../raw/sources/2026-12-11-the-weather-company-ownership.md)).

## Data & coverage

- Forecasts: daily, hourly and intraday up to 15 days; current conditions, alerts, imagery. Add-ons listed: probabilistic, seasonal and sub-seasonal, lightning, tropical, renewables, cleaned historical ([packages](../../raw/sources/2026-12-11-the-weather-company-packages-pricing.md)).
- History on Demand: global, 33 million+ grid points, about 4 km hourly. gCOD (40+ variables) starts June 2015, AgE (evapotranspiration, irradiance) March 2020; up to 5 years per query ([docs](../../raw/sources/2026-12-11-the-weather-company-hod-docs.md)).
- Point-in-time forecast archives: unverified.

## Delivery & access

REST APIs; History on Demand returns JSON, CSV or Parquet with paging (docs, 2026-12-11). Sold direct. Pricing (2026-12-11): 30-day free trial for registered businesses (50K calls/day); Standard $500/month billed annually, 1 million calls/month; Premium custom. No aggregator carriage found; ICE Connect's weather page names only "Tier 1 weather vendor services", so a link is not established.

## AI readiness

Unverified. No MCP server, AI-use or redistribution terms found on the pages read.

## Traction

No hedge-fund customers named in cached sources. Company claims 360 million+ monthly consumer users (Francisco Partners release, 2024-02-01), which is consumer scale, not buy-side evidence. Funding unverified (deal terms undisclosed).

## Position

Large, long-established weather source with a self-serve API and a published entry price, unlike energy-trader specialists such as [Atmospheric G2](atmospheric-g2.md), which sell trading-oriented derived products (degree days, load and wind forecasts). Buy direct for broad global forecast and history inputs; specialists suit commodity desks needing trader-ready outputs.

## Flags

- Seed note "PE-backed (Francisco Partners, from IBM 2024-02)" confirmed by the Francisco Partners release (close 2024-02-01). Financial terms undisclosed.
- HQ and founding year not stated in cached sources.
- Buy-side adoption not evidenced; rating limited by that.

## Sources

- [Francisco Partners completion release](../../raw/sources/2026-12-11-the-weather-company-ownership.md) (retrieved 2026-12-11)
- [History on Demand docs](../../raw/sources/2026-12-11-the-weather-company-hod-docs.md) (retrieved 2026-12-11)
- [API packages and pricing, homepage](../../raw/sources/2026-12-11-the-weather-company-packages-pricing.md) (retrieved 2026-12-11)

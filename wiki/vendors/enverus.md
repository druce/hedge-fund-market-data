---
name: Enverus
slug: enverus
kind: vendor
aka: []
website: https://www.enverus.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: acquired-pending
ownership_note: "Blackstone agreed to acquire from Hellman & Friedman and Genstar Capital (announced 2025-08-06); close not confirmed as of 2026-12-11"
verify_after: 2027-01-31
founded: 1999
hq: unverified
funding: n/a
hf_traction: unverified
asset_classes: [commodities]
data_types: [commodity-prices, physical-flows, alternative-data]
delivery: [api, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Energy-data SaaS at scale (~8,000 customers, >95% of US producers, 2025); buy-side use unverified, mainly an operator tool
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Energy data, analytics and workflow software for the oil, gas and power value chain, sold mainly to producers, suppliers and energy-market participants. The company describes itself as an energy data analytics and intelligence platform and says it has about 8,000 customers in 50 countries and works with more than 95% of U.S. energy producers (trade-press report of the 2025-08 deal, company-sourced figures). Founded 1999. Its core is upstream operator and well-level data; a separate MarketView suite serves trading desks.

## Data & coverage

- Well-level upstream data via the Developer API (v3, formerly Direct Access): wells, production, directional surveys; one integrator lists completions, perforations, rig movement, asset transactions and treatment jobs.
- MarketView: forward curves, settlement prices and FX for energy traders (per a 2024 Enverus release described in search results); Enverus's data catalog also lists third-party exchange datasets (e.g. NYMEX, ICE), some requiring the customer's own licence.
- History depth, point-in-time behaviour and update frequency: unverified.

## Delivery & access

Sold direct; no Snowflake, Databricks, Bloomberg, FactSet or LSEG listing was found as of 2026-12-11 (`available_via` empty). Delivery is by JSON API (read-only) and web applications. A third-party integration guide says the Direct Access API is for customers with a DI Plus subscription. A MarketView API free trial page exists. Pricing is not published; subscription model inferred only from the DI Plus subscription wording, so treat as indicative. Sources: [developer API](../../raw/sources/2026-12-11-enverus-developer-api.md).

## AI readiness

API access with Python clients exists (third-party wrappers). MCP server, LLM-use and RAG licence terms: unverified.

## Traction

Company-claimed scale: about 8,000 customers in 50 countries, >95% of U.S. energy producers, 40,000 suppliers (2025-08, via [deal source](../../raw/sources/2026-12-11-enverus-blackstone-deal.md)). Named hedge-fund or asset-manager customers: none found; `hf_traction` stays unverified. Funding is not applicable to a PE-owned company; Hellman & Friedman bought a majority from Genstar in 2021 at a reported $4.25B valuation.

## Position

Larger and more operator-centric than the price-reporting agencies in [this category](../categories/commodities-physical-flows.md) such as [S&P Global Platts](sp-global-platts.md) and [Argus Media](argus-media.md); closer in subject to [Wood Mackenzie](wood-mackenzie.md) and [Rystad Energy](rystad-energy.md) for upstream fundamentals. Relevant to an energy-focused fund wanting well, production and asset-transaction data; less so for benchmark prices.

## Flags

- Announced, not confirmed closed: Blackstone agreed to acquire Enverus from Hellman & Friedman and Genstar Capital (announced 2025-08-06; reported value above $6B, up to $6.5B per Reuters). Closing was expected by end-2025; as of 2026-12-11 no closing announcement was found in searches. Primary release pages returned 403 to our fetcher. Status kept `acquired-pending`, verify_after 2027-01-31. Prose: "agreed to acquire".
- Enverus newsroom shows 2026 acquisitions (Spatial Business Systems, 2026-03; PDS Energy Information platforms, 2026-06), per search summaries only; unverified.
- Headquarters not sourced.
- Official Enverus site and developer portal were not fetchable; API facts are from third-party client docs.

## Sources

- [Blackstone deal and company description](../../raw/sources/2026-12-11-enverus-blackstone-deal.md) (retrieved 2026-12-11)
- [Developer API and MarketView](../../raw/sources/2026-12-11-enverus-developer-api.md) (retrieved 2026-12-11)

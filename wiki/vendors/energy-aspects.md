---
name: Energy Aspects
slug: energy-aspects
kind: vendor
aka: []
website: https://www.energyaspects.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: independent
ownership_note: "Independent (private). Completed acquisition of Kayrros, announced 2026-03-12, closed per company release 2026-05-21."
verify_after: null
founded: 2012
hq: London, UK
funding: unverified
hf_traction: "Clients described only as including hedge funds and financial institutions (company claim, 2026-12-11); no named funds found. Risk.net 2025-05-21 reports subscriptions up 90%+ in 2024, retention 95%+."
asset_classes: [commodities, futures]
data_types: [independent-research, commodity-prices, physical-flows, alternative-data]
delivery: [web-app, api, excel-add-in, mcp-server, cloud-share]
history_depth: "Core: two years before current year to one year forward; longer history per commodity; revision versioning needs History subscription (company page, 2026-12-11)"
latency: [intraday]
point_in_time: partial
pricing_model: [subscription, enterprise]
free_tier: "unverified (trial available by request)"
redistribution: "unverified: Core gives unlimited access per account and enterprise-wide access; redistribution terms not published"
ai_use_terms: "permitted: EA MCP and Content API (RAG) included per subscription; model training only under a separate Training Licence"
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: "Established independent energy research/data house; 600+ orgs claimed, Energy Risk award 2025; no named hedge funds found."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Energy-market research and data service covering oil, gas, LNG, power, coal and carbon, sold by subscription to traders, energy companies, financial institutions and governments. It combines analyst research and a live commentary feed with datasets, balances and forecasts, and since 2026-05 adds satellite analytics from Kayrros ([source](../../raw/sources/2026-12-11-energy-aspects-company-info.md)). The company is London-headquartered and was founded in 2012 (company page, 2026-12-11).

## Data & coverage

- Core: crude, oil products, biofuels, NGLs, North America and Europe gas, global LNG, North America and Europe power, Europe emissions, methanol. Pro adds OilX nowcasting for crude and refined products and EA datasets (LNG contracts, power plants, steam crackers, margin models, freight forecasts).
- Specialist modules sold separately: Cargo Tracking (crude, products, LNG), TankWatch (Cushing stocks, four times weekly), Truck Traffic Indices (daily), LNG Construction Monitor, Oil Field Flare Monitor (daily), Refining.
- History: Core series run from two years before the current year to one year forward; longer history per commodity and revision versioning (point-in-time-like) need a History subscription. Source: [data and AI page](../../raw/sources/2026-12-11-energy-aspects-data-and-ai.md), 2026-12-11.

## Delivery & access

Sold directly by subscription (bespoke options; pricing not published). Web platform, Data APIs, Excel add-in, mobile app and a Data Catalogue are listed; the Content API and EA MCP are described separately below. Cargo Tracking datasets for crude, refined products and LNG were launched on [Snowflake Marketplace](snowflake-marketplace.md) on 2026-02-19, with daily or intra-day updates and some every 6 hours per the vendor FAQ (the listing page itself was not opened). Latency of the main data service is not stated. A trial can be requested.

## AI readiness

- EA MCP connects EA posts, publications and timeseries to MCP-compatible tools (ChatGPT, Claude, Gemini named); per-user authentication with portal credentials; setup is included in every subscription.
- Content API delivers EA Live posts and publications as text for data-lake or RAG use (enterprise); excludes charts and PDFs.
- Licence: model training is permitted only under a separate Training Licence, priced by use case (benchmarking, alpha generation, client-facing AI). Source: [data and AI page](../../raw/sources/2026-12-11-energy-aspects-data-and-ai.md).
- In-portal AI assistant "Dimi".

## Traction

- Company claim: trusted by 600+ organisations including oil and gas companies, trading houses, financial institutions and utilities (2026-12-11).
- Risk.net (2025-05-21): Commodities Research House of the Year, Energy Risk Awards 2025; subscriptions up 90%+ in 2024, retention above 95%. The company says it won again in May 2026. Risk.net did not name hedge funds.
- OPEC named OilX (acquired 2023) an official secondary source for crude production data in 2025-02, per Risk.net.
- No named hedge-fund clients found in cached sources. Funding: unverified.

## Position

Independent specialist in energy fundamentals, closest to [Kpler](kpler.md) and [Rystad Energy](rystad-energy.md) in the category and to commodity-price reporters such as [S&P Global Platts](sp-global-platts.md) on research. It differs by pairing a sell-side-style analyst view and live commentary with cargo and satellite data, and is the more direct route for energy research than a terminal bundle. Buy direct for research and balances; Snowflake Marketplace suits cargo data used in-warehouse.

## Flags

- Resolved: the seed sheet's "reported acq. of Kayrros 2026-03 (unverified)". Agreement announced 2026-03-12; completion announced 2026-05-21 in a press release by the acquirer (mirrored on kayrros.com). Price undisclosed. See [deal source](../../raw/sources/2026-12-11-energy-aspects-kayrros-deal.md). Kayrros has no page of its own in this wiki yet; curator to decide whether it needs a register row.
- Contradiction: company page dates the MMSA acquisition to 2025; Risk.net lists MMSA among 2024 deals.
- Seed "Independent" ownership matches the sources; no PE owner found, but ownership beyond that is unverified.
- Hedge-fund adoption is claimed generically only.

## Sources

- [Kayrros acquisition completion](../../raw/sources/2026-12-11-energy-aspects-kayrros-deal.md) (retrieved 2026-12-11)
- [Company info, Risk.net award, Snowflake launch](../../raw/sources/2026-12-11-energy-aspects-company-info.md) (retrieved 2026-12-11)
- [Data service and AI/MCP terms](../../raw/sources/2026-12-11-energy-aspects-data-and-ai.md) (retrieved 2026-12-11)

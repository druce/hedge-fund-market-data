---
name: S&P Global Platts
slug: sp-global-platts
kind: product
aka: [S&P Global Platts (Commodity Insights)]
website: https://www.spglobal.com/commodity-insights/en
company: S&P Global
parent_page: sp-global
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of S&P Global Inc. (NYSE: SPGI per 2026-07-01 release); division now branded S&P Global Energy (formerly Commodity Insights)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [commodities]
data_types: [commodity-prices, physical-flows]
delivery: [api, cloud-share, streaming-feed, flat-files-sftp]
history_depth: "Daily from February 1970 per ICE catalog listing (2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace, databricks-marketplace]
direct: "true"
rating: 5
rating_note: "Benchmark price assessor (Dated Brent etc.), 15,000+ daily assessments; hedge-fund use not directly sourced."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Commodity price-assessment and market-data service from S&P Global's energy division (branded Commodity Insights, now S&P Global Energy), covering oil, gas, power, petrochemicals, metals, agriculture and energy transition. Platts assessments are benchmark prices that trading firms, producers and funds reference for physical and derivatives pricing.

## Data & coverage

- Per the 2022-06-15 Snowflake release, the Platts data includes more than 15,000 daily price assessments across global commodities, plus energy-transition prices (hydrogen, ammonia, recycled plastics, low-carbon metals) ([source](../../raw/sources/2026-12-11-sp-global-platts-snowflake-release.md)).
- Packages on the Databricks Marketplace listing (2026-12-11): Crude, Refined, Gas & Power (Americas, Europe), LNG, Petrochemical, Coal, Metals, Steel, Agriculture, Nuclear, Energy Transition, Shipping, Forward Curves, plus upstream data and energy models/forecasts ([source](../../raw/sources/2026-12-11-sp-global-platts-databricks-ice-listings.md)).
- ICE catalog lists Platts market data with daily frequency and history from February 1970, North America and global coverage (same source).
- Point-in-time treatment: unverified.

## Delivery & access

- Direct from S&P Global (marketplace listings, API, FTP and streaming were named only in an unopened search snippet; see source note: unverified in detail).
- Cloud: [Snowflake Marketplace](snowflake-marketplace.md) (announced 2022-06-15) and [Databricks Marketplace](databricks-marketplace.md) (S&P page, 2026-12-11).
- Redistributed via ICE Connect and the ICE Data API / bulk files (ICE developer catalog, 2026-12-11); ICE is not an `available_via` vocab value, so it is noted here only.
- Pricing: enterprise contract implied by gated catalogue; no public price list found. Free tier: unverified. Latency vocab left unverified (only "daily" frequency sourced for the ICE feed).

## AI readiness

- S&P Global's AI Ready Data MCP Server delivers "S&P Global Energy's commodity and energy market news, insights, and research" (AWS release 2025-12-01). Whether Platts price assessments are available through it is not stated ([source](../../raw/sources/2026-12-11-sp-global-platts-energy-mcp-and-parent.md)).
- Licence terms for LLM use, training and RAG: unverified.

## Traction

- Named hedge-fund customers: unverified. No customers were named in the Snowflake release. Platts methodology notes (Dated Brent, Market on Close) show the assessments are an established benchmark process, but that is not buy-side adoption evidence.

## Position

Category-defining price reporting agency for energy and a core source of record for physical commodity prices, alongside Argus Media and others (see the [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md) category). Funds that need benchmark assessments buy direct or take them through ICE, Snowflake or Databricks; the cloud routes reduce ingestion work. Part of the [S&P Global](sp-global.md) bundle.

## Flags

- Ownership: S&P Global Inc. is NYSE: SPGI per its 2026-07-01 release. The division naming (Platts / Commodity Insights / S&P Global Energy) varies across sources; the seed sheet's "now S&P Global Energy" is consistent with the ICE listing title and the 2025-12-01 AWS release, but no source states the rename date.
- Platts delivery via API, FTP, AWS Data Exchange and Delta Sharing came from a search snippet only: unverified.
- Whether Platts price data sits inside the S&P Global MCP server: unconfirmed.
- S&P Global separated Mobility Global in 2026-07; the effect on the Energy segment's reporting was not confirmed.

## Sources

- [Snowflake delivery release](../../raw/sources/2026-12-11-sp-global-platts-snowflake-release.md) (retrieved 2026-12-11)
- [Databricks and ICE listings](../../raw/sources/2026-12-11-sp-global-platts-databricks-ice-listings.md) (retrieved 2026-12-11)
- [Energy MCP and parent](../../raw/sources/2026-12-11-sp-global-platts-energy-mcp-and-parent.md) (retrieved 2026-12-11)

---
name: Fastmarkets
slug: fastmarkets
kind: vendor
aka: []
website: https://www.fastmarkets.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Backed by private equity firm Astorg after completing its demerger from Delinian on 2023-06-01 (company release)."
verify_after: null
founded: "1865 (per company homepage, 2026-12-11)"
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [commodities]
data_types: [commodity-prices, physical-flows, news]
delivery: [api, terminal-desktop, web-app]
history_depth: "unverified (full archive offered, depending on licence, per company API page)"
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [bloomberg, factset, lseg]
direct: "true"
rating: 3
rating_note: Established price reporting agency for metals/ag/forest with Bloomberg, LSEG, FactSet channels; no named buy-side users found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Price reporting agency publishing independent price assessments and indices for metals and mining, agriculture, forest products and carbon, with news and analysis. It cites 5,500+ commodity prices and over 14,000 customers (company claims, 2026-12-11). It was founded in 1865 per its homepage and is backed by private equity firm Astorg.

## Data & coverage

- Metals and minerals: scrap, rare earths, battery materials, base and minor metals, ores and alloys, industrial minerals, steel and steel raw materials.
- Agriculture: grains and oilseeds, vegetable oils and meals, biofuels and feedstocks, animal fats, sustainable aviation fuel.
- Forest products: packaging, tissue, wood products, pulp, paper.
- Carbon: carbon credits, CBAM, EU ETS, CORSIA.
- Also exchange data: delayed LME official, LME FX, CME and SHFE settlement prices via a Market Data API.

Assessments are described as IOSCO-aligned. Source: [products and coverage](../../raw/sources/2026-12-11-fastmarkets-products-coverage.md).

## Delivery & access

- Direct: web platform and a licensed API (Physical Prices API and Market Data API, token-based). Prices are said to arrive "seconds after" publication; a full historical archive is offered depending on licence. Pricing and licence terms go through sales. See [API and partners](../../raw/sources/2026-12-11-fastmarkets-api-partners.md).
- Via aggregators, per the company partners page (2026-12-11): [Bloomberg](bloomberg.md) Terminal (metals and mining, forest products), [LSEG](lseg.md) Workspace (metals and mining, oils/fats/biofuels), [FactSet](factset.md) Workstation (metals and mining, forest products). Other channels: Enverus, DTN, Barchart, Zema Global, Beroe and others.
- No Snowflake or Databricks listing found.

## AI readiness

Unverified. No AI/LLM licence terms or MCP server found; access depends on a data licence agreement.

## Traction

The company claims 14,000+ customers; logos shown are industrial and food producers and consumers (Nestle, Glencore, Daimler Truck, PepsiCo and others). No hedge fund or asset manager customers were named in the sources reviewed. Distribution through Bloomberg, LSEG and FactSet reaches financial users. Searching surfaced a claim that Fastmarkets assessments settle ICE lithium and cobalt futures, which was not confirmed from a primary source.

## Position

A physical-commodity price reporting agency, strongest in metals, battery materials and forest products, in the same role as [Argus Media](argus-media.md) and [S&P Global Platts](sp-global-platts.md). For a fund, it is mainly a reference source for physical prices that are not visible on exchanges.

## Flags

- Ownership: Astorg control is sourced; the deal had two steps, the Euromoney buyout announced 2022-11-24 and the Fastmarkets demerger completed 2023-06-01. No pending deal.
- hf_traction, hq, latency, redistribution, AI terms unverified.
- Unconfirmed: ICE lithium/cobalt futures settling on Fastmarkets prices.

## Sources

- [ownership and demerger](../../raw/sources/2026-12-11-fastmarkets-ownership.md) (retrieved 2026-12-11)
- [products and coverage](../../raw/sources/2026-12-11-fastmarkets-products-coverage.md) (retrieved 2026-12-11)
- [API and partners](../../raw/sources/2026-12-11-fastmarkets-api-partners.md) (retrieved 2026-12-11)

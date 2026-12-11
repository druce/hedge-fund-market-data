---
name: DTN
slug: dtn
kind: vendor
aka: []
website: https://www.dtn.com/
company: null
parent_page: null
categories: [weather]
subcategory: null
listed: true
status: independent
ownership_note: "Owned by TBG AG (Zurich holding company), which completed its $900M purchase from Schneider Electric on 2017-06-01 (TBG release); no later change found 2026-12-11"
verify_after: null
founded: "1984 (brand known since 1984, per TBG 2017 release)"
hq: "Omaha, Nebraska and Minneapolis area per 2017 release; current HQ unverified"
funding: n/a (private, owned by TBG)
hf_traction: unverified
asset_classes: [commodities]
data_types: [weather]
delivery: [api, streaming-feed, python-sdk, web-app]
history_depth: "up to 30 years of station observations; gridded model 2013-present; lightning 2019-present (company, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: "none stated"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Scaled weather/ag/energy-data firm (80,000+ customers claimed, $900M 2017 deal); few weather-specific hedge-fund users shown"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Weather, agriculture, energy-market and trading-information provider whose Weather Services unit sells forecasts, observations and APIs to energy, agriculture and other weather-sensitive firms. TBG bought the company from Schneider Electric in 2017; the TBG release describes it as serving 80,000+ customers (company figure) across agriculture, oil and gas, trading and weather-sensitive industries, with Weather Services, Agriculture, Trading and Refined Fuels businesses ([source](../../raw/sources/2026-12-11-dtn-tbg-acquisition.md)).

## Data & coverage

Weather APIs: conditions (forecast, current and historical), observations (70,000+ stations worldwide), map tiles, lightning, renewables, tropical cyclone and agency bulletins. Gridded global forecast data up to 0.1 degree and 15 days; historical observations up to 30 years, gridded historical model from 2013, lightning from September 2019. Radar and satellite products update on 5 to 10 minute cycles in the examples given ([source](../../raw/sources/2026-12-11-dtn-weather-api.md)). Point-in-time treatment: unverified. Energy-trading products (Frontier Weather, ProphetX) exist but were not opened ([source](../../raw/sources/2026-12-11-dtn-energy-trading-search.md)).

## Delivery & access

RESTful APIs with OpenAPI docs on a developer portal, Python/JavaScript/Java client libraries, webhooks and bulk NetCDF/GeoJSON/CSV/shapefile feeds; access by contact form, no trial or price on the page ([source](../../raw/sources/2026-12-11-dtn-weather-api.md)). A DTN Weather Hub private offer on AWS Marketplace listed a Core tier at $100,000 per 12 months (Core/Pro/Enterprise tiers, 2026-12-11) ([source](../../raw/sources/2026-12-11-dtn-aws-marketplace-weather-hub.md)). Sold directly; no Bloomberg, LSEG, FactSet or Snowflake listing was confirmed. Compare other [weather](../categories/weather.md) vendors.

## AI readiness

Unverified. APIs are machine-readable (OpenAPI), but no MCP server and no licence terms on LLM use, RAG or redistribution were found; the page only links to "DTN Contract Terms".

## Traction

Company claims 80,000+ customers (2017 release). The CME Group vendor directory reportedly lists DTN for hedge funds, proprietary trading firms and asset managers, but that is a search snippet for DTN's trading solutions and was not opened. No hedge fund is named as a user of the weather data, so `hf_traction` is unverified ([source](../../raw/sources/2026-12-11-dtn-energy-trading-search.md)).

## Position

A large operational-weather and ag/energy information company rather than a buy-side-first data vendor. Rated 3: scale is real but buy-side evidence for the weather product is thin. Funds wanting weather for energy or commodity trading would compare it with Xweather and meteoblue (named in search results only).

## Flags

- Per the seed sheet (2026-12-11): "Owned by TBG (private); current ownership unverified". Supported by the 2017 TBG release; no change of owner found in a 2026-12-11 search. The 2017 release itself is a reprint; the automation.com original returned 403.
- TBG's later MeteoGroup merger (2018-2019), Iteris ClearAg (2020), Grain Discovery (2025-07-30) and Tandem Concepts deals come from search summaries only; unconfirmed.
- Headquarters differs by source (Omaha/Minneapolis in 2017 release; Burnsville or Bloomington, Minnesota in press); current HQ unverified.
- CME vendor-directory hedge-fund listing not confirmed from an opened page.

## Sources

- [Weather API](../../raw/sources/2026-12-11-dtn-weather-api.md) (retrieved 2026-12-11)
- [TBG acquisition](../../raw/sources/2026-12-11-dtn-tbg-acquisition.md) (retrieved 2026-12-11)
- [AWS Marketplace Weather Hub](../../raw/sources/2026-12-11-dtn-aws-marketplace-weather-hub.md) (retrieved 2026-12-11)
- [Energy-trading search results](../../raw/sources/2026-12-11-dtn-energy-trading-search.md) (retrieved 2026-12-11)

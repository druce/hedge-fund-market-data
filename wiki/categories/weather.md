---
name: Weather Data
slug: weather
cluster: macro-commodities-weather
csv_label: Weather Data
vendor_count: 5
last_verified: 2026-12-11
---

## Definition

Forecasts, observations and weather-risk analytics used for energy, ag and weather-sensitive trading.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Atmospheric G2](../vendors/atmospheric-g2.md) | Weather-forecast and analytics provider for energy and commodity traders, selling forecasts, actuals and… | independent | unverified | — | 3 |
| [Commodity Weather Group](../vendors/commodity-weather-group.md) | Weather-forecast and weather-data service for energy and agriculture traders and risk managers | independent | true | — | 3 |
| [DTN](../vendors/dtn.md) | Weather, agriculture, energy-market and trading-information provider whose Weather Services unit sells… | independent | true | — | 3 |
| [Speedwell Climate](../vendors/speedwell-climate.md) | Weather and climate risk dataset and index supplier (historical observations, gridded climate data and… | acquired | true | — | 3 |
| [The Weather Company](../vendors/the-weather-company.md) | Weather-data and forecasting provider selling forecast, observation and historical-weather APIs plus sector… | pe-owned | true | — | 3 |

## Aggregator vs direct

As of 2026-12-11, all five vendors in this category can be bought from the vendor itself, and none has a sourced aggregator or marketplace route.

- **Direct sale is the norm.** [Commodity Weather Group](../vendors/commodity-weather-group.md), [DTN](../vendors/dtn.md), [Speedwell Climate](../vendors/speedwell-climate.md) and [The Weather Company](../vendors/the-weather-company.md) are marked `direct: true`. [Atmospheric G2](../vendors/atmospheric-g2.md) is `direct: unverified`: it sells through its own API and AG2 Trader web platform, but its page does not state the sales channel.
- **No terminal or data-platform carriage was sourced.** No page records a Bloomberg, FactSet, LSEG, S&P, AlphaSense, Snowflake, Databricks, WRDS or Nasdaq Data Link listing, and every `available_via` list is empty. The Weather Company's page notes that ICE Connect's weather page names only "Tier 1 weather vendor services", so a link to ICE is not established ([The Weather Company](../vendors/the-weather-company.md)).
- **Partner and marketplace routes exist but are narrow.** Atmospheric G2 data is integrated into Yes Energy's PowerSignals, QuickSignals and DataSignals ([Atmospheric G2](../vendors/atmospheric-g2.md)). DTN had a Weather Hub private offer on AWS Marketplace, with a Core tier at $100,000 per 12 months ([DTN](../vendors/dtn.md)). That is a cloud-marketplace listing, not one of the aggregators above.
- **Speedwell's data now comes through Xweather.** It is sold direct by Xweather (Vaisala) as feeds and files, with no aggregator listing sourced ([Speedwell Climate](../vendors/speedwell-climate.md)).
- **What the pages do not show.** They do not show whether Bloomberg, LSEG or FactSet redistribute any weather vendor's data. Funds should not assume weather inputs arrive bundled with a terminal licence.

## How to evaluate

1. **Raw model data or trader-ready outputs.** The Weather Company sells broad forecast, observation and history APIs, with a published entry price of $500/month billed annually (2026-12-11) ([The Weather Company](../vendors/the-weather-company.md)). [Atmospheric G2](../vendors/atmospheric-g2.md) and [Commodity Weather Group](../vendors/commodity-weather-group.md) sell derived inputs: degree days, load, wind and solar forecasts, and crop- or gas-weighted indices. Decide whether your desk will build those from raw data or buy them.
2. **History depth and point-in-time handling.** Depth is stated in different units, so ask each vendor for dataset start dates. DTN cites up to 30 years of station observations and a gridded model from 2013 ([DTN](../vendors/dtn.md)). The Weather Company's History on Demand starts in 2015-06 or 2020-03 depending on product ([The Weather Company](../vendors/the-weather-company.md)). Speedwell's depth is a company claim of over 25 years, with dataset start dates unverified ([Speedwell Climate](../vendors/speedwell-climate.md)). Point-in-time forecast archives are unverified on every page, which matters for backtests.
3. **Fit to use: forecast, risk index or settlement.** [Speedwell Climate](../vendors/speedwell-climate.md) is a weather-risk dataset and index supplier (over 500 proprietary indices, per its page) for derivatives and parametric products, and sells settlement data separately. The other four are forecast-oriented. Match the vendor to whether you trade day-ahead weather or price weather-linked risk.
4. **Delivery and licence terms.** Delivery ranges from REST APIs with client libraries and bulk files (DTN) to feeds, FTP and secure download (Speedwell). Redistribution and AI-use terms are unverified on all five pages, and latency is unverified on all five. Ask for these in writing, especially for LLM or agent use.
5. **Pricing transparency and trial access.** Only The Weather Company (30-day trial, 50K calls/day, registered businesses) and Commodity Weather Group (free trial via registration, undated terms) are sourced with trial access. DTN's AWS Marketplace offer shows an enterprise price point. Speedwell and Atmospheric G2 pricing is unpublished or unverified. Budget for a sales cycle with those two.

## Adjacent categories

- [Macro & Economic Data](macro-economic.md)
- [Commodity Price Reporting & Physical Flows](commodities-physical-flows.md)

## Flags

- **Ratings evidence gap (2026-12-11):** all five vendors are rated 3 and all five have `hf_traction` unverified or without a named hedge fund. Speedwell cites CME Group as a customer and investment funds as a client segment, with no individual fund named ([Speedwell Climate](../vendors/speedwell-climate.md)). DTN's CME vendor-directory hedge-fund listing is a search snippet, not an opened page ([DTN](../vendors/dtn.md)). Atmospheric G2's customer mix is company-stated and puts Finance/Insurance/Risk at 9% ([Atmospheric G2](../vendors/atmospheric-g2.md)).
- **Pending or unconfirmed ownership:** Vaisala announced the Speedwell acquisition on 2024-09-11; no closing release was found and the close date is unsourced. Xweather pages treat the deal as complete, so the status is `acquired` ([Speedwell Climate](../vendors/speedwell-climate.md)). Atmospheric G2 and Commodity Weather Group are "independent" per the seed sheet only, with no cached source stating ownership ([Atmospheric G2](../vendors/atmospheric-g2.md), [Commodity Weather Group](../vendors/commodity-weather-group.md)). DTN's TBG ownership rests on a 2017 release, and its later TBG deals come from search summaries only ([DTN](../vendors/dtn.md)).
- **Conflicting or unconfirmed facts:** DTN's headquarters differs by source and is unverified. Atmospheric G2's lineage is "formerly WSI" per one Yes Energy page, with its founding date unverified. A search snippet mentioning a 2009 Commodity Weather Group alliance with Speedwell Weather is unconfirmed ([Commodity Weather Group](../vendors/commodity-weather-group.md)).
- **Register URL:** the seed-sheet URL for Commodity Weather Group (commodityweather.com) does not resolve, and the live site is commoditywx.com. It still needs correcting in `vendors.csv` ([Commodity Weather Group](../vendors/commodity-weather-group.md)).
- **AI-use and redistribution terms** are unverified for all five vendors. Commodity Weather Group's Terms of Use page returned 403 to the fetcher.
- **Categorisation:** the pages suggest no mis-categorised vendor. All five list `weather` as their only category. The Weather Company is a general weather source rather than a finance-specific product, but no better category fits.
- **Size:** 5 vendors, well under the 20-vendor guideline, and no subcategories are defined in `taxonomy.yaml`.

---
name: Speedwell Climate
slug: speedwell-climate
kind: vendor
aka: [Speedwell Climate (Xweather), Speedwell Weather, Speedwell SuperPack, Xweather Weather Risk Data]
website: https://www.xweather.com/weather-risk
company: "Vaisala"
parent_page: null
categories: [weather]
subcategory: null
listed: true
status: acquired
ownership_note: "Vaisala agreed to acquire Speedwell Climate Ltd (announced 2024-09-11); Vaisala-owned Xweather pages treat it as completed (2025-03-23). Exact close date unsourced."
verify_after: null
founded: 1999
hq: "Harpenden, United Kingdom"
funding: unverified
hf_traction: "Vaisala release (2024-09-11) lists investment funds among client segments and names CME Group as a customer; no named hedge funds"
asset_classes: [commodities]
data_types: [weather]
delivery: [api, flat-files-sftp]
history_depth: "over two decades / over 25 years (company claim); dataset start dates unverified"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Long-running weather-risk data supplier (since 1999) now inside Vaisala; CME named customer; no named hedge funds, pricing undisclosed.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Weather and climate risk dataset and index supplier (historical observations, gridded climate data and proprietary indices) for weather derivatives, parametric insurance and weather-linked trading. Founded 1999 in Harpenden, UK as Speedwell; the data product was sold as SuperPack and is now marketed by Xweather as "Weather Risk Data", "formerly Speedwell Superpack" ([source](../../raw/sources/2026-12-11-speedwell-climate-xweather-weather-risk.md)).

## Data & coverage

Per the Xweather page (retrieved 2026-12-11): historical surface observations from over 100,000 stations with 26 variables; gridded climate datasets from 12 research institutions (up to 1 km x 1 km for some); over 500 proprietary indices covering agriculture (25 crops, 40 countries), wind and solar generation, and population-weighted power demand. Settlement data is sold separately as Xweather settlement services. Dataset start dates are not given.

## Delivery & access

API, FTP, email or secure web download, as feeds and files; the vendor says it is not a conventional GUI SaaS product. Sold direct by Xweather (Vaisala); no aggregator listing sourced. Pricing not published (contact the risk data team).

## AI readiness

Unverified.

## Traction

Vaisala's 2024-09-11 release says clients span insurance, investment fund and renewable energy industries, with CME Group a leading customer; 2023 net sales close to GBP 4 million ([source](../../raw/sources/2026-12-11-speedwell-climate-vaisala-pr.md)). The Xweather page names insurers, reinsurers, brokers, risk managers and trading desks. No individual hedge fund is named.

## Position

Specialist in weather-risk data, distinct from forecast-focused vendors; since the Vaisala deal it sits within Xweather alongside forecast and settlement products. Compare other weather pages in [Weather](../categories/weather.md).

## Flags

- Ownership: Vaisala announced the acquisition 2024-09-11, expected close Q4 2024 subject to regulatory approval. No closing release was found; Vaisala-owned Xweather pages call Speedwell "recently acquired" (2025-03-23) and show it under Xweather. Status set to `acquired`; close date unsourced ([source](../../raw/sources/2026-12-11-speedwell-climate-xweather-weatherdesk-blog.md)).
- Seed-sheet note ("Acq. by Vaisala (2024-09); now under Xweather") is confirmed by the sources above, apart from the close date.
- `redistribution` and `ai_use_terms` unverified; no terms page read.

## Sources

- [Vaisala acquisition release](../../raw/sources/2026-12-11-speedwell-climate-vaisala-pr.md) (retrieved 2026-12-11)
- [Xweather weather risk data page](../../raw/sources/2026-12-11-speedwell-climate-xweather-weather-risk.md) (retrieved 2026-12-11)
- [Xweather WeatherDesk blog / insurance page](../../raw/sources/2026-12-11-speedwell-climate-xweather-weatherdesk-blog.md) (retrieved 2026-12-11)

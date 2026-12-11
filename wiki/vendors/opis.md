---
name: OPIS
slug: opis
kind: vendor
aka: ["Oil Price Information Service"]
website: https://www.opisnet.com/
company: "Dow Jones (News Corp)"
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Part of Dow Jones, owned by News Corp (Nasdaq: NWSA); News Corp completed its $1.15B purchase from S&P Global/IHS Markit on 2022-02-28"
verify_after: null
founded: 1977
hq: "Rockville, Maryland (per 2022-02-28 release)"
funding: n/a
hf_traction: unverified
asset_classes: [commodities]
data_types: [commodity-prices, physical-flows, news]
delivery: [api, terminal-desktop, excel-add-in, web-app]
history_depth: "Price assessments back to 1984 (per ICE catalog); Rack API benchmarks from 2016-01-01"
latency: [real-time, intraday, eod]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Benchmark fuel price reporting agency (1977; benchmarks for NYMEX/CME/ICE contracts, Dow Jones-owned); hedge-fund use unverified"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Price-reporting agency and data provider for fuels, petrochemicals and environmental commodities, founded 1977 and now part of Dow Jones. It publishes spot, rack (wholesale terminal) and retail fuel prices, benchmarks, news and analytics, mainly for the physical fuel supply chain (refiners, wholesalers, retailers, traders, petrochemical firms) and also lists financial institutions as customers (company overview, 2026-12-11).

## Data & coverage

Company-reported coverage as of 2026-12-11: 5 million real-time retail gasoline and diesel prices, 40,000+ wholesale rack prices, 8,000+ daily spot prices, 300+ chemicals and derivatives, 400+ environmental commodity assessments. Related brands: PetroChem Wire (its prices are described as benchmarks for NYMEX, CME and ICE physical and swap contracts), McCloskey (coal, metals, mining), Chemical Market Analytics, A2i (pricing forecasts), Eco-Movement (EV charging). Via ICE, assessments go back to 1984 with daily, weekly and monthly frequency and intraday rack assessments in North America. Point-in-time behaviour: unverified. See [source](../../raw/sources/2026-12-11-opis-company-overview.md) and [source](../../raw/sources/2026-12-11-opis-rack-api-and-ice.md).

## Delivery & access

Sold direct by subscription through an OPIS web account and account manager; products include the Rack API (REST/JSON, JWT auth, live prices plus intraday snapshots; US and Canada; benchmarks from 2016), RackPro, a McCloskey API delivery, and newsletters/alerts. ICE's developer catalog also lists OPIS data, delivered via ICE Connect, ICE XL, and ICE API and bulk file services; see [ICE](ice.md). No Snowflake listing was found. Pricing, usage limits and licence terms are not published on the pages read.

## AI readiness

REST API with OpenAPI (Swagger) documentation exists for Rack API. No MCP server found as of 2026-12-11. LLM/agent, training and RAG terms: unverified.

## Traction

Company-claimed: OPIS prices "tied to nearly 100 billion gallons of fuel per year"; about 400 employees (2022). Customer groups listed include traders and financial institutions. No named hedge-fund or asset-manager customers found; `hf_traction` stays unverified.

## Position

A core price-reporting agency for US refined products and NGL/petchem, alongside [S&P Global Platts](sp-global-platts.md) and [Argus Media](argus-media.md), with stronger US retail and rack coverage than either (per company materials). For a fund trading refined products or biofuel/carbon markets it is a direct licence or an ICE-channel add-on; it is less relevant to funds outside energy. Part of [News Corp](news-corp.md) through Dow Jones.

## Flags

- Per the seed sheet: "acq. from IHS Markit 2022, $1.15B". Confirmed by the 2022-02-28 News Corp completion release (seller S&P Global and IHS Markit, required for their merger approval).
- Website: the seed URL opisnet.com redirects to opis.com (301).
- ICE distributes OPIS data, but ICE is not an `available_via` vocab value; left empty. Curator may wish to add it.
- Hedge-fund use, point-in-time and licence terms unverified.

## Sources

- [Company overview](../../raw/sources/2026-12-11-opis-company-overview.md) (retrieved 2026-12-11)
- [News Corp completes acquisition](../../raw/sources/2026-12-11-opis-news-corp-completes-acquisition.md) (retrieved 2026-12-11)
- [Rack API and ICE catalog](../../raw/sources/2026-12-11-opis-rack-api-and-ice.md) (retrieved 2026-12-11)

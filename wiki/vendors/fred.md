---
name: FRED
slug: fred
kind: vendor
aka: [FRED (St. Louis Fed)]
website: https://fred.stlouisfed.org/
company: "Federal Reserve Bank of St. Louis"
parent_page: null
categories: [macro-economic]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: early 1990s
hq: St. Louis, MO, USA
funding: public-good
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [macro-economic]
delivery: [api, web-app, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: partial
pricing_model: [free]
free_tier: "MCP connector: cost free per source; API key cost not stated"
redistribution: "display-only: third-party copyrighted series need owner permission"
ai_use_terms: "unverified: terms silent on AI; official MCP connector exists"
available_via: []
direct: "true"
rating: 4
rating_note: Free source of record from the St. Louis Fed; hundreds of thousands of series incl. ALFRED vintages; buy-side use not sourced
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Free online database of economic time series run by the Research Division of the Federal Reserve Bank of St. Louis. [Source](../../raw/sources/2026-12-11-fred-about-alfred.md) describes "hundreds of thousands of economic data time series" drawn from scores of national, international, public and private sources (for example the Board of Governors, BEA, BLS and Census Bureau). It began in the early 1990s and went online via a 1995 project.

## Data & coverage

Macro and economic time series across many sources. Its companion ALFRED holds "vintage versions of U.S. economic data", i.e. values as reported on past dates; ALFRED only covers series that are in FRED ([source](../../raw/sources/2026-12-11-fred-about-alfred.md)). History depth per series varies and is not stated as a single figure. Whether FRED as a whole is  (via ALFRED, US data only).

## Delivery & access

- REST web-service API returning XML or JSON; every request needs an API key obtained from a FRED account ([source](../../raw/sources/2026-12-11-fred-api-terms.md)).
- Web application with charting and download tools.
- Official MCP connector at `https://mcp.stlouisfed.org`; free, separate account, no API key ([source](../../raw/sources/2026-12-11-fred-mcp-connector.md)).
- Carried through no aggregator in a source examined; it is a direct, free public source.

## AI readiness

The Fed runs an official MCP connector with five tools (search, series metadata, observations, download link, graph) ([source](../../raw/sources/2026-12-11-fred-mcp-connector.md)). The API terms do not address AI use or training; they restrict replicating the FRED/ALFRED user experience and require third-party copyright permissions for non-personal use ([source](../../raw/sources/2026-12-11-fred-api-terms.md)). The Fed may change or discontinue the API at any time.

## Traction

Unverified. No named hedge-fund or asset-manager use found in the sources cached.

## Position

A source of record and de facto free baseline for US and some international macro series. It is a repository of other agencies' data, so latency follows each original release. Terms limit redistribution, particularly for copyrighted third-party series.

## Flags

- Pricing: the sources state the MCP connector is free; they do not state a price for the API key or web access. `pricing_model: free` rests on that and the absence of any pricing page.
- Rating 4 rests on source-of-record status and scale; buy-side use is unverified (judgment per curator, 2026-12-11).
- Seed sheet said "Government (free)"; not contradicted.

## Sources

- [FRED API and terms](../../raw/sources/2026-12-11-fred-api-terms.md) (retrieved 2026-12-11)
- [About FRED and ALFRED](../../raw/sources/2026-12-11-fred-about-alfred.md) (retrieved 2026-12-11)
- [FRED MCP connector](../../raw/sources/2026-12-11-fred-mcp-connector.md) (retrieved 2026-12-11)

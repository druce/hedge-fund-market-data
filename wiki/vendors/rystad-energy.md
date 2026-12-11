---
name: Rystad Energy
slug: rystad-energy
kind: vendor
aka: []
website: https://www.rystadenergy.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: independent
ownership_note: "Founder-controlled; agreed 2026-10-05 to take a minority growth investment from Marlin Equity Partners (completion not confirmed in cached sources)"
verify_after: 2027-03-01
founded: 2004
hq: Oslo, Norway
funding: unverified
hf_traction: unverified
asset_classes: [commodities]
data_types: [physical-flows, alternative-data]
delivery: [api, mcp-server, web-app, cloud-share, flat-files-sftp]
history_depth: unverified
latency: [periodic]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: 20+-year energy data house, 500-700 clients, but cached evidence shows energy-company clients and no named buy-side users.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Energy market-intelligence and asset-level data provider covering oil and gas, power and renewables, supply chain and the energy transition, sold on subscription with an advisory arm. Founded in 2004 in Oslo by Jarand Rystad ([source](../../raw/sources/2026-12-11-rystad-energy-marlin-investment.md)).

## Data & coverage

Per the vendor's own pages (as of 2026-12-11): more than 2 million global oil and gas wells, more than 200,000 power and renewable assets, more than 25,000 carbon market projects and 15,200 data centers above 1 MW. The oil trading product covers supply, trade flows, refining (refineries, outages) and demand, with seaborne trade flows across 120+ countries (search snippet; treat as company claim). Cadence is described as "high-frequency" plus monthly and quarterly series and weekly/monthly reports; no refresh schedule is published, so `latency` is set to `periodic` only as the loosest supported reading. History depth and point-in-time handling are not stated. See [Spektra delivery](../../raw/sources/2026-12-11-rystad-energy-spektra-delivery.md) and [trading and investors](../../raw/sources/2026-12-11-rystad-energy-trading-investors.md).

## Delivery & access

Spektra, launched 2026-08-20, combines web workspaces (Client Portal), an API gateway and MCP connectors; AskRystad is the built-in AI assistant. Datafeeds support Azure, Snowflake and FTP per the vendor. Excel, Python and Power BI feeds appeared only in search summaries and are not set. No listing on Bloomberg, FactSet, LSEG or a data marketplace was found, so `available_via` is empty. Sold direct. Pricing is not published.

## AI readiness

MCP connectors let Copilot, ChatGPT, Claude and other compatible agents query Rystad data (vendor page, 2026-12-11). No licence clause on AI use, training or RAG was found; `ai_use_terms` stays `unverified`.

## Traction

Company figures: "more than 500 clients" (page) and "more than 700 customers" (October 2026 release coverage); the two differ. Logos and testimonials on cached pages are energy companies (for example ConocoPhillips, Chevron, Shell, Orlen, DNB). The investor page markets to banks and financial users and says partnerships exist with private equity, insurance, hedge funds and banks, but names no hedge fund or asset manager. `hf_traction` is therefore `unverified`.

## Position

Specialist, asset-level energy data provider, adjacent to price-reporting agencies and other commodity-fundamentals vendors in [Commodities & Physical Flows](../categories/commodities-physical-flows.md). Rated 3: scale and age are real, but buy-side use is unevidenced in cached sources.

## Flags

- Ownership: a definitive agreement for a Marlin Equity Partners minority investment was announced 2026-10-05; founder retains control. Completion is not confirmed in a cached source. This is a minority stake, not an acquisition; status kept `independent`, re-check by 2027-03-01. Matches the seed sheet's "Independent (Marlin Equity minority, 2026)".
- Customer count differs between sources (500+ vs 700+).
- Pricing, history depth, point-in-time and licence terms unsourced.

## Sources

- [Marlin investment and company facts](../../raw/sources/2026-12-11-rystad-energy-marlin-investment.md) (retrieved 2026-12-11)
- [Spektra delivery and coverage](../../raw/sources/2026-12-11-rystad-energy-spektra-delivery.md) (retrieved 2026-12-11)
- [Trading and investor pages](../../raw/sources/2026-12-11-rystad-energy-trading-investors.md) (retrieved 2026-12-11)

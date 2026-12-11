---
name: Vortexa
slug: vortexa
kind: vendor
aka: []
website: https://www.vortexa.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: independent
ownership_note: "Independent; minority growth investors led by Morgan Stanley Expansion Capital (Series C, 2024-01)"
verify_after: null
founded: 2016
hq: London (per 2024-01-08 Series C release datelines)
funding: "Series C $34M led by Morgan Stanley Expansion Capital, 2024-01-08; total raised over $60M (company release)"
hf_traction: "Company claims top-tier hedge funds and commodities trading firms use it (no firms named), vendor site 2026-12-11; named client Rapidan Energy Group"
asset_classes: [commodities]
data_types: [physical-flows]
delivery: [api, python-sdk, mcp-server, web-app]
history_depth: "data back to 2016 (company, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Established physical-flow vendor (2016, 250+ clients claimed, Series C); hedge-fund use claimed but no funds named"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Physical oil, gas and freight flow analytics platform tracking waterborne cargoes, vessels and inventories. Founded in 2016 by CEO Fabio Kuhn and headquartered in London per its 2024 funding release, it says it tracks more than $3.4 trillion of waterborne energy cargo a year, with 160+ staff and 250+ clients (company figures) ([source](../../raw/sources/2026-12-11-vortexa-company-and-financial.md)).

## Data & coverage

Crude and condensates (500+ grades), clean and dirty petroleum products, LPG and LNG, plus freight analytics, Anywhere Freight Pricing and onshore/floating inventories. History goes back to 2016. Company claims of 99% coverage of waterborne flows and a Cushing inventory read two days ahead of the EIA release (98% correlation to government stats) are unaudited ([source](../../raw/sources/2026-12-11-vortexa-company-and-financial.md)). Point-in-time treatment: unverified.

## Delivery & access

RESTful API, Python SDK, Excel add-in and the web platform; API docs are restricted to customers ([source](../../raw/sources/2026-12-11-vortexa-integrations-mcp.md)). No marketplace or aggregator listing (Bloomberg, LSEG, FactSet, Snowflake) was confirmed from an opened source, so `available_via` is empty. No pricing published; access by demo. Latency is described only in marketing terms and left unverified. Compare [Kpler](kpler.md), [Energy Aspects](energy-aspects.md).

## AI readiness

Vortexa MCP connects Claude, ChatGPT and Copilot to cargo, voyage, vessel, inventory and freight-pricing data; access by "request access" / register interest. No licence terms on LLM use, redistribution or training were found, so `ai_use_terms` and `redistribution` are unverified ([source](../../raw/sources/2026-12-11-vortexa-integrations-mcp.md)).

## Traction

The vendor says "top-tier hedge funds and commodities trading firms" use it but names none; a quoted "Head of Research, Global Investment Banking Corporation" is unnamed. Named: Rapidan Energy Group (testimonial). hf_traction is unverified as to named funds ([source](../../raw/sources/2026-12-11-vortexa-company-and-financial.md)).

## Position

Independent; Morgan Stanley Expansion Capital led a $34M Series C on 2024-01-08, bringing total raised to over $60M (recorded, not scored) ([source](../../raw/sources/2026-12-11-vortexa-series-c.md)). A main competitor in [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md) alongside Kpler; rated 3 because no buy-side customer is named.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the Series C release (minority growth investors); no later ownership change found. A web search for Vortexa/Kpler deals found none.
- Employee count differs: 120+ (2024-01) vs 160+ (about page, undated).
- Snowflake or other cloud delivery was mentioned in a search summary of an API guide that was not opened; unconfirmed.
- No CLAUDE.md open item names Vortexa.

## Sources

- [Company, coverage, financial-trader positioning](../../raw/sources/2026-12-11-vortexa-company-and-financial.md) (retrieved 2026-12-11)
- [Integrations, MCP](../../raw/sources/2026-12-11-vortexa-integrations-mcp.md) (retrieved 2026-12-11)
- [Series C release](../../raw/sources/2026-12-11-vortexa-series-c.md) (retrieved 2026-12-11)

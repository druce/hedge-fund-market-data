---
name: Fintel
slug: fintel
kind: vendor
aka: []
website: https://fintel.io
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, options]
data_types: [ownership-holdings, insider-transactions, short-interest, options-analytics, fundamentals, prices-historical, reference-data]
delivery: [api, mcp-server, web-app]
history_depth: unverified
latency: [eod]
point_in_time: unverified
pricing_model: [subscription, usage]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: US ownership/short-interest data with API and MCP; buy-side use unverified; pricing and company unsourced.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Web platform and API for US-equity ownership data: 13F institutional holdings, insider transactions, short interest and options flow, with a screening engine on top.

## Data & coverage

Per the [MCP page](../../raw/sources/2026-12-11-fintel-mcp-server.md) (retrieved 2026-12-11): institutional ownership and 13F-derived data, insider transactions (Forms 3, 4, 5), short interest, borrow rates, short volume and fails-to-deliver, options-derived metrics for eligible US listings, fundamentals and ratios, a security master with ticker/CUSIP/ISIN/FIGI lookup, and end-of-day price bars. Some datasets depend on account-level availability. A third-party [listing](../../raw/sources/2026-12-11-fintel-api-listing.md) describes coverage as US-listed equities (some ADRs) with no non-US data. History depth is unverified. 13F data is lagged by nature of the filing regime.

## Delivery & access

Web app, REST API (X-API-KEY header) and an MCP server (OAuth 2.0 or API key) over the same data, per the MCP page. Rate limits are said to vary by subscription tier (third-party listing). No aggregator carriage found.

## AI readiness

Fintel runs its own MCP server with Streamable HTTP, tool discovery and a screening language; successful tool calls consume metered MCP credits. The page has no separate terms document, so AI-use and redistribution terms are unverified. The page warns that historical screens use today's listing universe and cannot guarantee what was published by the evaluation date, so point-in-time is not offered as a guarantee (`point_in_time` left unverified).

## Traction

Unverified. No named hedge-fund or asset-manager customers found in cached sources.

## Position

Independent, US-focused ownership and short-interest tool with developer API and MCP access; overlaps with [WhaleWisdom](whalewisdom.md) and EDGAR-derived 13F feeds. Pricing, founding date, headquarters and ownership could not be sourced (fintel.io returned 403 to the fetcher).

## Flags

- Per the seed sheet (2026-12-11): "Independent (ownership unverified)". Still unsourced; status `independent` is the seed's claim. The page footer names "Fintel Financial"; a search snippet names "Fintel Ventures LLC" (unverified). Do not confuse with Fintel Connect (affiliate marketing) or Fintellect.
- Pricing tiers (a snippet mentions Bronze/Silver/Gold plus free access) not confirmed from a primary page; `free_tier` unverified.
- Sources disagree on API surface: the third-party listing says four endpoints under api.fintel.io/web/v1, while Fintel's own OpenAPI is described as a different surface.

## Sources

- [Fintel MCP server page](../../raw/sources/2026-12-11-fintel-mcp-server.md) (retrieved 2026-12-11)
- [Fintel API listing (Jentic, third party)](../../raw/sources/2026-12-11-fintel-api-listing.md) (retrieved 2026-12-11)

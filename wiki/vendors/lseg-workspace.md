---
name: LSEG Workspace
slug: lseg-workspace
kind: product
aka: [LSEG Workspace / Data Platform (Refinitiv)]
website: https://www.lseg.com/en/data-analytics
company: London Stock Exchange Group (LSEG)
parent_page: lseg
categories: [terminals-platforms]
subcategory: null
listed: true
status: subsidiary
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, fx, multi-asset]
data_types: [prices-realtime, prices-delayed, prices-historical, tick-order-book, fundamentals, estimates, macro-economic, news]
delivery: [terminal-desktop, web-app, api, mcp-server]
history_depth: unverified
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 5
rating_note: Eikon successor from LSEG, a listed group; one of two category-defining terminals, but no named fund customers cached.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Desktop, web and mobile financial-data terminal from LSEG that replaced the Refinitiv Eikon product. LSEG says it combines market data, company information, estimates, economic data, research, Reuters News and analytics (StarMine, MarketPsych) with AI assistants, with content depending on the customer's entitlements ([product page](../../raw/sources/2026-12-11-lseg-workspace-product-page.md), 2026-12-11). Its parent is [LSEG](lseg.md).

## Data & coverage

- Content areas per LSEG: pricing and market data, company information, estimates, economic data, research, Reuters News plus "10,000 other authoritative sources" (2026-12-11).
- LSEG's equities pricing page lists 500+ exchanges, 7 million+ instruments, Tick History and reference data, across equities, fixed income, FX and derivatives ([source](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md)). That page does not say Datastream is in Workspace; the seed sheet names Datastream and Tick History as part of the offering (unconfirmed here).
- Point-in-time treatment and history depth: unverified.

## Delivery & access

- Desktop, browser and mobile; Microsoft 365 integration (Teams, Office add-ins); LSEG Messenger and Open Directory (2026-12-11).
- LSEG says pricing data is accessible "via Workspace or through dedicated APIs", with real-time, delayed and end-of-day delivery types. The product page does not describe Excel-specific or API delivery for Workspace itself.
- Pricing model: not stated on LSEG's page (it offers "request details", a free trial and online purchase). Unverified.
- Sold direct by LSEG. Not shown as sold through another aggregator.

## AI readiness

- LSEG describes Workspace agents and answers grounded in LSEG data with citations (2026-12-11).
- LSEG's MCP server exposes licensed content (fixed income analytics, securitized analytics, macro data, fundamentals, estimates, Reuters News) to Claude, ChatGPT, Microsoft 365 Copilot, Gemini, Amazon Quick, Databricks and others as of July 2026. Existing LSEG credentials govern access, and entitlements are respected; availability is "subject to licensing and phased rollout" ([source](../../raw/sources/2026-12-11-lseg-workspace-mcp-ai.md)).
- Contract terms on LLM use, training and RAG are not published on the pages read: `ai_use_terms` unverified.

## Traction

- No named hedge-fund customers found in cached sources. LSEG's product page names user groups (analysts and portfolio managers among them) but no customers.
- A scale claim of 350,000+ Workspace users appeared only in a search summary; not opened, unverified.

## Position

Workspace is LSEG's main desktop product and, with the [Bloomberg Terminal](bloomberg-terminal.md), one of the two broad multi-asset terminals in [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md). LSEG completed its all-share acquisition of Refinitiv on 2021-01-29 and retired the Refinitiv brand; Eikon was replaced by Workspace ([source](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md)). Rated 5 on scale and category position; fund adoption itself is not evidenced in the cache.

## Flags

- Per the seed sheet (2026-12-11): includes Datastream and Tick History. Tick History is listed on an LSEG pricing page; Datastream is not confirmed as a Workspace component. Still partly unsourced.
- hf_traction unverified: no named fund customers found; rating rests on scale and category standing.
- Ownership now sourced: LSEG press release 2021-01-29 (Refinitiv closing). Open CLAUDE.md item "LSEG ownership note from model knowledge" is resolved for this product; LSEG parent-level facts remain for the `lseg` page.

## Sources

- [Workspace product page](../../raw/sources/2026-12-11-lseg-workspace-product-page.md) (retrieved 2026-12-11)
- [Ownership, brand and pricing-page coverage](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md) (retrieved 2026-12-11)
- [LSEG MCP and AI](../../raw/sources/2026-12-11-lseg-workspace-mcp-ai.md) (retrieved 2026-12-11)

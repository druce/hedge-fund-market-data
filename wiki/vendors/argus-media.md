---
name: Argus Media
slug: argus-media
kind: vendor
aka: []
website: https://www.argusmedia.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: independent
ownership_note: "Privately held, UK-registered; owned by employee shareholders (CEO Adrian Binks) and General Atlantic; Hg exited 2024 (source 2026-01-27 boilerplate)"
verify_after: null
founded: "1970"
hq: London
funding: unverified
hf_traction: unverified
asset_classes: [commodities]
data_types: [commodity-prices, news, physical-flows, ai-research]
delivery: [api, flat-files-sftp, excel-add-in, mcp-server, web-app, cloud-share, terminal-desktop]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [subscription]
free_tier: "no-cost trials offered on request (per Argus site, 2026-12-11)"
redistribution: unverified
ai_use_terms: "negotiated: AI Ready Data subject to applicable Argus licences and may need additional subscriptions"
available_via: [bloomberg, lseg, snowflake-marketplace]
direct: "true"
rating: 4
rating_note: Price reporting agency whose benchmarks index physical and derivative contracts; 1,500 staff, 160 countries; no named fund customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Price reporting agency (PRA) for energy and commodity markets, publishing independent price assessments, news, analytics, consulting and conferences. Founded in 1970 and headquartered in London; nearly 1,500 staff and 30 offices as of 2026-01-27 ([ownership and size](../../raw/sources/2026-12-11-argus-media-ownership.md)).

## Data & coverage

- Price assessments across crude oil, refined products, natural gas/LNG/power, metals (over 1,300 proprietary metals prices), chemicals, fertilizers, agriculture, coal and biofuels (Argus financial-services page, 2026-12-11) ([source](../../raw/sources/2026-12-11-argus-media-data-services.md)).
- Argus describes its assessments as reference prices for contracts, valuation and risk management, plus forward curves and valuation analytics for mark-to-market, VaR and P&L. A price count and history depth are not stated in cached sources: `unverified`.
- Data is physical-market price reporting rather than exchange tick data; see [Platts](sp-global-platts.md) for the main competitor and [Commodities & Physical Flows](../categories/commodities-physical-flows.md) for the category.

## Delivery & access

- Direct: API (SOAP and REST), secure file transfer for bulk and historical delivery, Argus Direct for Spreadsheets (Excel), the Argus Direct web portal, and Snowflake-native access (Argus Data Services page, 2026-12-11).
- The API is described as "real-time pricing data and near-real-time news and analysis"; no per-dataset latency is given.
- Channel partners listed by Argus: Bloomberg Terminal, LSEG, ICE Data Services, Enverus, DTN, FIS MarketMap, Zema Global, Ventriks, Snowflake and others. LSEG states Argus energy and fertiliser assessments are available through LSEG terminals and data feeds ([LSEG listing](../../raw/sources/2026-12-11-argus-media-lseg-listing.md)). See [Bloomberg](bloomberg.md) and [LSEG](lseg.md).
- Pricing is by quotation; a no-cost trial may be offered. Pricing figures: `unverified`.

## AI readiness

- Argus markets "AI Ready Data": structured, machine-readable content for internal LLMs, assistants and agentic workflows, delivered via AI APIs, MCP-enabled integrations and Snowflake. Outlooks were listed on AI API, MCP and Snowflake channels (2026-12-11).
- Terms: access is "subject to applicable Argus data licences and may require additional subscriptions". The site footer bars copying any part of content, including single prices, without prior written consent. Specific LLM training or redistribution terms are not published in cached sources.
- Argus also offers "Ask Argus" AI querying (named on its financial-services page).

## Traction

- Argus reports 160 countries and, in 2024-01, 11,000+ customers; FY2023 revenue grew 17% (company claim, 2024-01-22).
- Its financial-services page targets funds, but no hedge fund or asset manager is named in cached sources. `hf_traction: unverified`.

## Position

Established independent PRA and a source of record for physical energy benchmarks, alongside [Platts](sp-global-platts.md), and a channel for fund users via Bloomberg and LSEG. Rated 4 on scale and benchmark status; named buy-side evidence is the missing element.

## Flags

- Ownership 2024: Hg's release (2024-01-22) said Binks becomes majority owner with General Atlantic a large minority and the close was expected within a month. Argus's 2026-01-27 boilerplate lists employee shareholders and General Atlantic as owners and omits Hg, consistent with the exit, but no completion notice was cached. Secondary reports differ on who holds the majority; percentages undisclosed.
- Seed note "General Atlantic minority + management; Hg exited 2024-01" is consistent with these sources, with the closing caveat above.
- `available_via: snowflake-marketplace` rests on Argus's Snowflake collaboration (Energy Solutions service) and channel listing; whether it is listed on the Snowflake Marketplace itself is unverified.
- Argus site pages were fetched with a browser user agent; some pages return 403 to standard fetchers.

## Sources

- [Ownership, size and 2026 boilerplate](../../raw/sources/2026-12-11-argus-media-ownership.md) (retrieved 2026-12-11)
- [Data services, channel partners, financial services](../../raw/sources/2026-12-11-argus-media-data-services.md) (retrieved 2026-12-11)
- [LSEG listing of Argus content](../../raw/sources/2026-12-11-argus-media-lseg-listing.md) (retrieved 2026-12-11)

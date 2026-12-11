---
name: LSEG
slug: lseg
kind: parent
aka: []
website: https://www.lseg.com
company: null
parent_page: null
categories: [terminals-platforms, fixed-income-pricing, index-constituents, transcripts-research-search, news-sentiment]
subcategory: null
listed: false
status: public
ownership_note: "London Stock Exchange Group plc, listed in London (ticker LSEG:LON, LSEG IR page, 2026-12-11). Acquired Refinitiv 2021-01-29 (closed). Agreed to acquire Octus (announced 2026-10-22; close expected H1 2027, not closed)."
verify_after: null
founded: unverified
hq: London, UK
funding: public
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [prices-realtime, prices-historical, evaluated-pricing, fundamentals, estimates, index-data, transcripts, news, macro-economic, commodity-prices]
delivery: [terminal-desktop, web-app, api, streaming-feed, flat-files-sftp, cloud-share, mcp-server]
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
rating_note: Listed group, GBP 8.99B 2025 income; Workspace, Reuters, FTSE Russell are category standards; no named fund customers cached.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed exchange and financial-data group whose Data & Analytics division (the former Refinitiv business) sells the Workspace terminal, pricing and reference data, Reuters news, transcripts and, through FTSE Russell, benchmark indices. LSEG names four divisions: Data and Analytics, FTSE Russell, Risk Intelligence and Markets ([investor relations page](../../raw/sources/2026-12-11-lseg-investor-relations-divisions.md), 2026-12-11). It reported total income (excluding recoveries) of GBP 8,986m for 2025 ([FY2025 results](../../raw/sources/2026-12-11-lseg-fy2025-results.md)). LSEG completed its all-share acquisition of Refinitiv on 2021-01-29 and retired the Refinitiv brand ([source](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md)). This page maps what the bundle contains.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [LSEG Workspace](lseg-workspace.md) | [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md) | Desktop, web and mobile terminal replacing Eikon: market data, company information, estimates, economic data, research, Reuters News and analytics, with entitlement-based content (LSEG, 2026-12-11). | Yes: sold by LSEG; it is the front end to the other products. |
| [LSEG Pricing Service](lseg-pricing-service.md) | [Fixed Income Pricing & Trade Data](../categories/fixed-income-pricing.md) | Evaluated prices for 3M+ fixed income instruments, derivatives and loans (vendor-stated), via DataScope, SFTP, API. Workspace as a route is unverified. | Yes: enterprise contract with LSEG. |
| [FTSE Russell](ftse-russell.md) | [Index Constituent Licensing](../categories/index-constituents.md) | Russell and FTSE index levels, constituents and characteristics; integrated into LSEG data products. | Yes: licensed by FTSE Russell; CME holds the futures/options licence. |
| [LSEG StreetEvents](lseg-streetevents.md) | [Transcripts & Research Search](../categories/transcripts-research-search.md) | Earnings and event transcripts and briefs for 10,000+ companies from 2001; available in Workspace products. | Yes: API, SFTP and other delivery per LSEG's catalogue. |
| [Reuters News via LSEG](reuters-news-via-lseg.md) | [News & Sentiment Feeds](../categories/news-sentiment.md) | Reuters plus third-party newswires, news analytics and archive; LSEG is the exclusive distributor of Reuters news to the financial community under a 30-year agreement from 2018. | Yes: streaming, API and bulk feeds; no Reuters-direct finance route. |

Other sourced lines: the LSEG MCP server carries fixed income analytics, securitized analytics, macro data, fundamentals, estimates and Reuters News to AI assistants ([source](../../raw/sources/2026-12-11-lseg-workspace-mcp-ai.md)). Risk Intelligence and Markets are named divisions; their products are not mapped here (unverified).

Third-party datasets redistributed (sourced): [Argus Media](argus-media.md) energy and fertiliser assessments, available via LSEG terminals and data feeds ([source](../../raw/sources/2026-12-11-argus-media-lseg-listing.md)); [S&P Global PMI](sp-global-pmi.md) series with history from 1992 ([source](../../raw/sources/2026-12-11-sp-global-pmi-lseg-catalogue.md)); [Fastmarkets](fastmarkets.md) and [S3 Partners](s3-partners.md) list LSEG as a channel in their own pages. Whether Platts content is carried: the LSEG FAQ says yes, but only the Argus line was cached.

## Data & coverage

- Equities pricing page: 500+ exchanges, 7 million+ instruments, Tick History and reference data across equities, fixed income, FX and derivatives (LSEG, 2026-12-11).
- Group scale: GBP 8,986m 2025 total income excluding recoveries; Data & Analytics grew 5.0% organically, FTSE Russell 7.3%, Risk Intelligence 11.7%, Markets 8.9% ([results](../../raw/sources/2026-12-11-lseg-fy2025-results.md)). A search summary puts Data & Analytics near 44% of revenue; not confirmed on the page read.
- Datastream and PermID are not confirmed in cached sources. Point-in-time and history depth vary by product: see product pages.

## Delivery & access

Terminal (Workspace), APIs, streaming and bulk feeds, SFTP, cloud delivery and an MCP server, per the product pages. The group sells directly; its datasets also appear via Snowflake delivery listings (marketplace listing not checked). Pricing is enterprise or unverified; no group price list. LSEG listed as a channel for other vendors' data: see Products & bundle.

## AI readiness

LSEG's MCP server exposes licensed content to Claude, ChatGPT, Microsoft 365 Copilot, Gemini, Amazon Quick, Databricks and Workspace as of July 2026; existing credentials govern access and rollout is phased. No AI-specific licence terms were found; use "must respect entitlements and rights" ([MCP page](../../raw/sources/2026-12-11-lseg-workspace-mcp-ai.md)). LSEG's 2025 results name AI-ready data partnerships with Anthropic, Databricks, Microsoft, OpenAI, Rogo and Snowflake, and an Open Directory launched with Microsoft.

## Traction

- Scale: GBP 8,986m 2025 total income; listed (LSEG:LON).
- Octus: LSEG agreed to acquire Octus for $3.535B cash (announced 2026-10-22; close expected H1 2027). The release says Octus has a strong hedge fund and alternative manager footprint where LSEG has been under-penetrated ([release](../../raw/sources/2026-12-11-octus-lseg-acquisition-release.md)). This implies LSEG's own hedge-fund penetration is limited in credit; it is the seller's/buyer's framing, not a measure.
- Named hedge-fund customers of Workspace: none found. Product-level evidence is on the product pages.

## Position

One of the two category-defining terminal-plus-enterprise-data bundles, alongside [Bloomberg](bloomberg.md) and competing with [FactSet](factset.md) and [S&P Global](sp-global.md). Its distinct holds are exclusive Reuters distribution to finance and FTSE Russell benchmarks. For a hedge fund the useful question per dataset is whether direct enterprise feeds beat the Workspace entitlement; every product above is sold direct.

## Flags

- Octus is an agreement to acquire, not a closed deal; `verify_after` not set because Octus is not LSEG status. Re-check after H1 2027.
- Seed sheet notes on products ("Datastream and Tick History part of offering") unconfirmed.
- Microsoft: partnership documented; no shareholding stated in cached sources.
- Workspace user count (350,000+) is a search summary only: unverified.
- Hedge fund adoption, pricing, history depth and AI licence terms remain unverified at group level.

## Sources

- [LSEG FY2025 results](../../raw/sources/2026-12-11-lseg-fy2025-results.md) (retrieved 2026-12-11)
- [LSEG investor relations and divisions](../../raw/sources/2026-12-11-lseg-investor-relations-divisions.md) (retrieved 2026-12-11)
- [Refinitiv acquisition and brand](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md) (retrieved 2026-12-11)
- [Octus acquisition release](../../raw/sources/2026-12-11-octus-lseg-acquisition-release.md) (retrieved 2026-12-11)
- [LSEG MCP server](../../raw/sources/2026-12-11-lseg-workspace-mcp-ai.md) (retrieved 2026-12-11)
- [Argus listing on LSEG](../../raw/sources/2026-12-11-argus-media-lseg-listing.md) (retrieved 2026-12-11)
- [S&P PMI on LSEG](../../raw/sources/2026-12-11-sp-global-pmi-lseg-catalogue.md) (retrieved 2026-12-11)

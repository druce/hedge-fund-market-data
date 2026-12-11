---
name: LSEG StreetEvents
slug: lseg-streetevents
kind: product
aka: [LSEG StreetEvents (transcripts)]
website: https://www.lseg.com
company: London Stock Exchange Group (LSEG)
parent_page: lseg
categories: [transcripts-research-search]
subcategory: null
listed: true
status: subsidiary
ownership_note: "LSEG completed its all-share acquisition of Refinitiv on 2021-01-29; Refinitiv brand retired (cached source)."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [transcripts]
delivery: [api, flat-files-sftp, cloud-share, terminal-desktop, excel-add-in]
history_depth: "From 2001"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [lseg]
direct: "true"
rating: 4
rating_note: Long-running LSEG transcripts source with 10,000+ company coverage since 2001; no named buy-side customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---


## What it is

Corporate event transcripts and summaries dataset from [LSEG](lseg.md), covering earnings calls, M&A calls, sales calls, analyst meetings and conference presentations. LSEG's own catalogue pages describe it as "Transcripts" and "Briefs" and do not use the StreetEvents name (see Flags).

## Data & coverage

As of 2026-12-11 LSEG states ([source](../../raw/sources/2026-12-11-lseg-streetevents-transcripts-catalogue.md)):

- 10,200+ companies across major indices (overview) or 10,000 legal entities (key facts); constituents of indices such as the S&P 500 and Russell 1000.
- Regions: North America, Asia/Pacific, EMEA, Latin America and Caribbean. Language: English.
- 45,000+ transcripts and summaries per year; verbatim transcripts plus summaries.
- History from 2001.
- A "machine readable" version adds NLP tags and metadata and links speakers and organisations by PermID-based identifiers (27-field data dictionary).
- Frequency is listed as "Real-Time (Delayed)"; the actual publication lag after a call is unverified. Point-in-time treatment is unverified.

## Delivery & access

LSEG's listing names Excel, API, web service, SFTP, FTP, bulk, cloud, Snowflake, desktop, website, RSS and on-site deployment, in formats including XML, JSON, CSV, PDF and text. It is sold by LSEG itself and is available in [LSEG Workspace](lseg-workspace.md) products (one named: Workspace for Investment Bankers, Consultant Edition). A Snowflake delivery route is listed, but a Snowflake Marketplace listing was not checked, so `available_via` carries only `lseg`. Pricing: unverified (contact LSEG).

## AI readiness

LSEG's MCP server page (2026-12-11) lists transcripts only as a planned future dataset, not a current one. LSEG's Workspace Deep Research agent (June 2026) draws on transcripts among other sources. The MCP page says access follows existing licensed credentials and that "data use must respect entitlements and rights"; no transcript-specific licence term on LLM use, training or RAG was found: unverified ([source](../../raw/sources/2026-12-11-lseg-streetevents-ai-mcp.md)). The machine-readable NLP-tagged version is the structured option.

## Traction

No named hedge-fund or asset-manager customers found in sources reviewed. Unverified.

## Position

Direct counterpart to [FactSet CallStreet](factset-callstreet.md) in the [Transcripts & Research Search](../categories/transcripts-research-search.md) category; part of the [LSEG](lseg.md) bundle. Rated 4 on scale and long history of coverage as an LSEG-owned content set, not on documented buy-side usage.

## Flags

- Ownership: the LSEG acquisition of Refinitiv closed 2021-01-29 per the cached LSEG release ([source](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md)). That source does not mention StreetEvents specifically, so the product's lineage from Refinitiv is not itself sourced.
- Naming: the "StreetEvents" brand appears only in search snippets (a datafeed listing and a developer-forum thread, the latter returning 403); LSEG's fetched pages call the product Transcripts and Briefs. Treat the brand as unconfirmed.
- Coverage figures conflict on the same page (10,200+ companies vs 10,000 legal entities); a search snippet of a fact sheet cited 16,000+ for a derived analytics product.
- Per the seed sheet (2026-12-11): "Product of LSEG (LSE: LSEG)".
- Whether Data Library API access to transcripts exists is unclear: a forum snippet said not.

## Sources

- [LSEG transcripts catalogue and company-data page](../../raw/sources/2026-12-11-lseg-streetevents-transcripts-catalogue.md) (retrieved 2026-12-11)
- [LSEG MCP and Workspace Deep Research](../../raw/sources/2026-12-11-lseg-streetevents-ai-mcp.md) (retrieved 2026-12-11)
- [LSEG–Refinitiv completion and brand](../../raw/sources/2026-12-11-lseg-workspace-ownership-and-brand.md) (retrieved 2026-12-11)

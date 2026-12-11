---
name: Financial Modeling Prep
slug: financial-modeling-prep
kind: vendor
aka: [Financial Modeling Prep (FMP)]
website: https://site.financialmodelingprep.com/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, unverified]
data_types: [prices-historical, fundamentals, transcripts, ownership-holdings, unverified]
delivery: [api, mcp-server]
history_depth: up to 30 years on Premium per third-party transcription of the pricing page, 2026-10-28; unverified at source
latency: [eod, unverified]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: Basic plan, $0, 250 calls/day, end-of-day data (third-party transcription, 2026-10-28)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Widely wrapped self-serve fundamentals API with an MCP ecosystem; no named fund customers or primary pricing source found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Self-serve REST API for US and global equity prices, fundamentals, ratios, transcripts and 13F ownership data, sold on tiered monthly subscriptions with a free plan. Aimed at developers and small funds; ownership is unsourced (seed sheet says independent).

## Data & coverage

Per a third-party transcription of FMP's pricing page (2026-10-28; FMP's own page blocked fetchers): Basic gives end-of-day historical data plus profile and reference data across 150+ endpoints; Starter adds US coverage with annual fundamentals and ratios (up to 5 years of history); Premium adds UK and Canada coverage and up to 30 years of history; Ultimate adds global coverage, transcripts, 13F filings and bulk delivery. Which plan carries real-time data is not stated in the sources found, so `latency` lists only `eod`.

## Delivery & access

REST API with an API key; call limits by plan: 250/day (Basic), 300/min (Starter), 750/min (Premium), 3,000/min (Ultimate) ([pricing](../../raw/sources/2026-12-11-financial-modeling-prep-pricing.md)). Ultimate lists bulk delivery. An Enterprise tier for display and redistribution is mentioned in search snippets only (no public price). Prices as transcribed: $29 / $69 / $139 per month ($19 / $49 / $99 on annual billing). No aggregator carriage was found; not sold through Bloomberg, FactSet or LSEG as far as the sources show.

## AI readiness

Many MCP servers wrap the API, mostly community projects using the user's own key ([profile and MCP](../../raw/sources/2026-12-11-financial-modeling-prep-profile-mcp.md)). An FMP-hosted MCP endpoint and an "FMP" claude.ai connector appear to exist but were not confirmed from FMP documentation. Licence terms on LLM use, training or RAG could not be read (terms page returned 403): `ai_use_terms` is unverified.

## Traction

No named hedge-fund or asset-manager customers found. Evidence is of developer and retail-trader adoption: a large community MCP ecosystem and directory listings. FMP describes itself as serving traders and investors of all sizes (search snippet). `hf_traction` is unverified.

## Position

The low-cost end of [Developer Market-Data APIs](../categories/developer-apis.md): cheap, broad fundamentals coverage and an easy API, but redistribution rights, point-in-time fundamentals and SLAs are not documented in the sources found. Suited to prototyping, screening and small-fund use; an institutional buyer should read the licence before production or display use.

## Flags

- Primary pages (pricing, terms, docs, about) returned HTTP 403 to every fetcher on 2026-12-11; pricing figures come from a third-party transcription dated 2026-10-28 and search snippets conflict on per-tier history depth and annual prices. Re-verify.
- Company facts conflict across directories: founded 2016 / 2018 / 2019; HQ France / Toronto / US. Founder named as Antoine Vulcain in listings. `founded` and `hq` left unverified.
- Per the seed sheet (2026-12-11): "Independent". Not sourced beyond the seed sheet.
- Redistribution, display, point-in-time and AI-use terms unread.

## Sources

- [Pricing (third-party transcription)](../../raw/sources/2026-12-11-financial-modeling-prep-pricing.md) (retrieved 2026-12-11)
- [Company profile and MCP ecosystem](../../raw/sources/2026-12-11-financial-modeling-prep-profile-mcp.md) (retrieved 2026-12-11)

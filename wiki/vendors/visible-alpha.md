---
name: Visible Alpha
slug: visible-alpha
kind: vendor
aka: []
website: https://visiblealpha.com/
company: "S&P Global"
parent_page: sp-global
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: acquired
ownership_note: "Acquired by S&P Global (agreed 2024-02, closed 2024-05-01, per S&P press release); operates within S&P Global Market Intelligence"
verify_after: null
founded: 2015
hq: unverified
funding: unverified
hf_traction: "Company claim (undated): heaviest users are fundamental equity long/short analysts at hedge funds, plus long-only and quant clients; Palm Beach Hedge Fund Association members given access; no named funds found"
asset_classes: [equities]
data_types: [estimates, kpis, fundamentals]
delivery: [web-app, api, flat-files-sftp, cloud-share, excel-add-in, mcp-server]
history_depth: "Historical actuals included; depth unverified"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [sp-global, snowflake-marketplace]
direct: "true"
rating: 4
rating_note: S&P Global-owned bottom-up broker-model consensus; 250+ brokers, 8,000+ cos; bundled into Capital IQ Pro; no named funds sourced
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---


## What it is

Consensus-estimates and financial-model dataset built bottom-up from sell-side analysts' working spreadsheet models, covering line items, KPIs and segments rather than headline EPS targets only. It was founded in 2015 and is now part of S&P Global Market Intelligence after S&P Global closed its acquisition on 2024-05-01. Buyers are mainly buy-side fundamental analysts and quants.

## Data & coverage

- Three data types (S&P release, 2026-10-15): Consensus Estimates (driver-level metrics, contributor counts, dispersion), Financial Line Items (standardized items plus historical actuals) and Segments (business- and product-level forecasts and actuals).
- Scale: models from more than 250 sell-side brokers, more than 8,000 companies, 170+ industries (2026-10-15). An earlier release (2025-03-25) said 1M+ line items across 7,300+ companies from 200+ contributors. Figures are company claims and differ by date.
- Point-in-time treatment, update frequency and exact history depth: unverified.

## Delivery & access

- Sold direct by S&P Global Market Intelligence as a web platform, APIs and feeds, and as an add-on inside [S&P Capital IQ Pro](sp-capital-iq-pro.md) (launched 2025-03-25). The AI Data Portal route is described under AI readiness.
- Search snippets of S&P pages (not opened in full) list Snowflake, API, Excel add-in and the S&P Global Marketplace as channels; so it is tagged as available via [S&P Global](sp-global.md) and [Snowflake Marketplace](snowflake-marketplace.md). Whether it is listed on the Snowflake Marketplace itself, as opposed to delivered into a customer's Snowflake via S&P, is unconfirmed.
- Pricing, free tier: unverified (no public price found).

## AI readiness

- 2026-10-15: Visible Alpha data added to the S&P Global AI Data Portal, reachable by MCP-enabled third-party AI apps (GPT, Gemini, Claude, Copilot named). "Deterministic Retrieval" (API-driven structured queries) is live; "Adaptive Retrieval" for Visible Alpha was planned for later in 2026.
- Licence terms for LLM/agent use, training and RAG: unverified; the release states none.

## Traction

- No named hedge fund or asset manager customer found. Vendor claims (undated) that the heaviest users are fundamental equity long/short analysts at hedge funds, with growing long-only and quant use. The Palm Beach Hedge Fund Association partnered to give members access (date not read).
- Backed originally by a consortium of Bank of America Merrill Lynch, Citi, Jefferies, Morgan Stanley and UBS (2017-01 release, see ONEaccess source). Funding amount unverified.

## Position

The main bottom-up alternative to headline consensus from [S&P Capital IQ Pro](sp-capital-iq-pro.md)'s own estimates (S&P's pages describe Capital IQ Estimates as covering about 20,000 companies against roughly 7,500 for Visible Alpha, per a search snippet). Buy direct for API, feed or Snowflake delivery of driver-level data; buy via Capital IQ Pro if you already hold it. See also [Fundamentals & Estimates](../categories/fundamentals-estimates.md) and [ONEaccess](oneaccess.md), the research-management product Visible Alpha acquired in 2017.

## Flags

- Seed sheet "Acq. by S&P Global (2024-05)": confirmed by S&P press release (completion 2024-05-01, agreed 2024-02).
- Coverage figures conflict across S&P pages (7,300+ vs 8,000+ companies; 200+ vs 250+ brokers); both are dated company claims.
- A search-result mention of "14,700 companies" from broker models was not reconciled and is not used.
- Snowflake listing status and any LLM licence terms unverified.

## Sources

- [S&P Global AI Data Portal release](../../raw/sources/2026-12-11-visible-alpha-ai-data-portal.md) (retrieved 2026-12-11)
- [Capital IQ Pro launch, delivery and buy-side notes](../../raw/sources/2026-12-11-visible-alpha-capiq-pro-launch-and-delivery.md) (retrieved 2026-12-11)
- [S&P Global completes Visible Alpha acquisition](../../raw/sources/2026-12-11-oneaccess-sp-global-visible-alpha-close.md) (retrieved 2026-12-11)
- [ONEaccess acquisition by Visible Alpha](../../raw/sources/2026-12-11-oneaccess-visible-alpha-acquisition.md) (retrieved 2026-12-11)

---
name: Fiscal.ai
slug: fiscal-ai
kind: vendor
aka: []
website: https://fiscal.ai/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: "Toronto, Canada per TinySeed coverage (2026-07-20); one syndicated copy of the funding release said London, UK; see Flags"
funding: "$10M Series A announced 2025-06-30 led by Portage Ventures (Social Leverage, VanEck also); $13M total per ADVFN/TinySeed"
hf_traction: unverified
asset_classes: [equities, funds-etfs]
data_types: [fundamentals, estimates, kpis, prices-delayed, prices-historical, transcripts, news, ownership-holdings, insider-transactions, filings, event-calendar, independent-research, ai-research]
delivery: [api, mcp-server, web-app]
history_depth: "Financials 40+ quarters / 20+ years annual; prices 30+ years; segments & KPIs 24+ quarters; transcripts from 2026-07; news from 2026-04-29 (docs.fiscal.ai, 2026-12-11)"
latency: [delayed, periodic]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: "API/MCP trial: 250 calls/day on a restricted list of 105 companies/funds, no card (docs, 2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: Real institutional API/MCP product with 350k claimed registered users, but no named hedge-fund customers; funding not scored.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI-era financial data provider (formerly FinChat) selling global listed-equity fundamentals, estimates, KPIs and related content through a research Terminal, a Data Feed API and MCP connectors. The company rebranded from FinChat to Fiscal.ai with a $10M Series A announced 2025-06-30 ([funding](../../raw/sources/2026-07-20-fiscal-ai-funding.md)). The Terminal, Data Feed API and MCP Connectors are described on the homepage as the three products, with the retail/self-serve framing no longer primary as of 2026-07-28 ([enterprise pivot](../../raw/sources/2026-07-28-fiscal-ai-enterprise-pivot.md)). Founders: Braden Dennis (CEO), Ryan White (CTO), Kevin Bojan (CPO), Adrian Iwanicki (COO).

## Data & coverage

As of 2026-12-11 ([API docs](../../raw/sources/2026-12-11-fiscal-ai-api-docs.md)): regions are US, Canada, US ADRs, UK and EU. Financials (as-reported and standardized) 40+ quarters and 20+ years annual; ratios; stock prices 30+ years with a 15-minute-delayed intraday endpoint; segments and KPIs for the largest ~2,300 companies; adjusted metrics; Fiscal.ai "agentic consensus" estimates plus Street consensus (US and Canada covered, UK/EU partial); 13F and insider ownership (US only, 3 years); fund letters (5+ years); funds and ETFs (partial); transcripts and news (short history: news from 2026-04-29, transcripts from 2026-07). Earlier third-party review (2026-07-20): 100,000+ global public companies ([product review](../../raw/sources/2026-07-20-fiscal-ai-product.md)). Point-in-time: not stated; the docs mention pre-report estimates kept beside actuals only for recent reports.

## Delivery & access

REST API (key in `X-Api-Key`), MCP server (`https://api.fiscal.ai/mcp`, OAuth or bearer key) and a web Terminal ([MCP and trial](../../raw/sources/2026-12-11-fiscal-ai-mcp-free-trial.md)). Data is described as aggregated "within minutes" of disclosure, with no SLA stated. Not shown as sold through any aggregator in sources read.

## AI readiness

Native MCP server with OAuth listings in Claude, ChatGPT, Gemini Enterprise and Microsoft 365 Copilot directories; the Claude listing exposes two tools, `api_docs` and `execute_code`, and links figures back to source filings ([Claude connector](../../raw/sources/2026-12-11-fiscal-ai-claude-connector.md)). Licence terms on LLM use, training or redistribution: unverified (terms page returned HTTP 429).

## Traction

Company claims 350,000+ registered users (2025-06-30, funding release). The docs say the data is trusted by leading fintechs and asset managers (per a search-result summary; not named). No hedge-fund or asset-manager customers are named in any source read. VanEck is a strategic investor.

## Position

Low-cost, AI-first entrant in [fundamentals and estimates](../categories/fundamentals-estimates.md) that has moved from a retail research app to an API/MCP data feed. Coverage is narrower and younger than established fundamentals vendors (news and transcript history begins in 2026), and the estimates are partly its own model-generated consensus. Pricing: API/MCP is sales-led (limit increases via sales); consumer plan prices differ across third-party pages and are unverified.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the funding sources (VC-backed; no acquirer found), status set to independent.
- Contradiction: HQ is Toronto per TinySeed and search snapshots; one syndicated copy of the funding release said London, UK. Toronto used.
- Official pricing and terms pages returned HTTP 429 on 2026-12-11; plan prices and licence terms unverified.
- No named buy-side customers; `hf_traction` unverified.

## Sources

- [fiscal-ai-funding](../../raw/sources/2026-07-20-fiscal-ai-funding.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [fiscal-ai-product](../../raw/sources/2026-07-20-fiscal-ai-product.md) (retrieved 2026-07-20; imported 2026-12-11)
- [fiscal-ai-traction](../../raw/sources/2026-07-20-fiscal-ai-traction.md) (retrieved 2026-07-20; imported 2026-12-11)
- [fiscal-ai-enterprise-pivot](../../raw/sources/2026-07-28-fiscal-ai-enterprise-pivot.md) (retrieved 2026-07-28; imported 2026-12-11)
- [API docs](../../raw/sources/2026-12-11-fiscal-ai-api-docs.md) (retrieved 2026-12-11)
- [MCP and free trial](../../raw/sources/2026-12-11-fiscal-ai-mcp-free-trial.md) (retrieved 2026-12-11)
- [Claude connector listing](../../raw/sources/2026-12-11-fiscal-ai-claude-connector.md) (retrieved 2026-12-11)

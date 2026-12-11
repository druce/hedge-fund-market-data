---
name: Twelve Data
slug: twelve-data
kind: vendor
aka: []
website: https://twelvedata.com/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2020 (company About page schema; third-party Datarade says 2018)
hq: Singapore (Twelve Data Pte. Ltd., per llms.txt)
funding: unverified
hf_traction: unverified
asset_classes: [equities, fx, crypto, funds-etfs, commodities, govt-bonds]
data_types: [prices-realtime, prices-historical, fundamentals, estimates, corporate-actions, reference-data, insider-transactions, ownership-holdings, filings, event-calendar]
delivery: [api, streaming-feed, python-sdk, mcp-server]
history_depth: unverified
latency: [real-time, eod, intraday]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: 'Basic plan: 8 credits/min, 800 requests/day, 3 markets, internal non-display use only (2026-12-11)'
redistribution: display-only
ai_use_terms: 'unverified: terms do not mention AI/ML/LLM; internal-use-only default'
available_via: []
direct: 'true'
rating: 3
rating_note: Real multi-asset API with public pricing and MCP server; no named institutional customers found, so no higher.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Multi-asset market-data API (REST and WebSocket) covering stocks, forex, crypto, ETFs and funds, with basic fundamentals and reference data, sold by self-serve subscription. The company is Twelve Data Pte. Ltd., Singapore, per its own LLM reference page ([source](../../raw/sources/2026-12-11-twelve-data-docs-and-mcp.md)).

## Data & coverage

- Company-stated coverage: "500K+ instruments across 80+ exchanges in 50+ countries" (llms.txt); the docs page says "250+ exchanges in 50+ countries". The two figures disagree and neither names its upstream data providers.
- Pricing page markets by plan: Basic 3, Grow 26, Pro 75 (includes real-time EU data and delayed AU data), Ultra 84 ([pricing](../../raw/sources/2026-12-11-twelve-data-pricing.md)).
- Fundamentals and reference endpoints: profile, statistics, three statements, dividends, splits, earnings and calendars, estimates, price targets, recommendations, insider transactions, institutional and fund holders, EDGAR filings, asset catalogs.
- History: forex "20+ years" on free plans; stocks EOD "back to earliest records", intraday 1min to 8h (company statements). Per-plan depth is not stated on the pricing page. Point-in-time: not stated.

## Delivery & access

REST API and WebSocket (metered in WS credits per symbol, on all plans); official SDKs for Python, Node.js, Go, Java and R; hosted and open-source MCP server. No CSV/Excel/Sheets delivery is mentioned in the docs. Not listed as available through any aggregator in the cached sources.

Plans (monthly, as of 2026-12-11): Basic $0; Grow $29-$79 (55-377 credits/min); Pro $99-$229 (610-1,597); Ultra $329-$999 (2,584-10,946). Exchange add-ons $99 to $24,000 per year. Individual plans are personal or internal use only; showing data to clients or in a product needs a business plan. Latency figures are not stated; the free plan is described as real-time for US equities, forex and crypto.

## AI readiness

- A hosted MCP endpoint (mcp.twelvedata.com) and an open-source server exist. The PyPI package (v0.2.5, 2025-07-31, author listed as "Twelve Data, PBC") includes a natural-language router that requires the user's own OpenAI key.
- Docs list ChatGPT, OpenClaw and NEAR Agent integrations and LLM-friendly docs.
- The terms ([terms](../../raw/sources/2026-12-11-twelve-data-terms.md)) do not mention AI, ML or LLMs. They limit use to internal purposes, prohibit external redistribution without an add-on or agreement, and allow derived data only if the source data cannot be reconstructed. Whether LLM use or training is permitted is unclear; the company directs queries to legal@twelvedata.com.

## Traction

No named institutional or hedge-fund customers found. The About page says its audience runs "from individuals to financial institutions" and names none. hf_traction is unverified.

## Position

Low-cost developer API in the same tier as [Financial Modeling Prep](financial-modeling-prep.md), [EODHD](eodhd.md) and [Alpha Vantage](alpha-vantage.md); see [Developer Market-Data APIs](../categories/developer-apis.md). Its cheap plans are internal-use licences, so a fund redistributing or displaying data externally needs a business plan or add-on. Exchange-level real-time entitlements are sold as add-ons.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Not sourced; ownership, funding and investors are not stated on the company site. Status set to independent as a working value only.
- Contradiction: coverage claims differ (500K+ instruments across 80+ exchanges vs 250+ exchanges). Founding year differs (2020 on About page vs 2018 per Datarade). Legal entity differs (Pte. Ltd., Singapore on llms.txt vs "Twelve Data, PBC" as PyPI author).
- Upstream data sources and licensing basis for exchange data are not named.
- Retention/caching limits are referenced in the terms (Sec. 2.3(g)) but not quantified in the cached text.

## Sources

- [pricing](../../raw/sources/2026-12-11-twelve-data-pricing.md) (retrieved 2026-12-11)
- [terms](../../raw/sources/2026-12-11-twelve-data-terms.md) (retrieved 2026-12-11)
- [docs, llms.txt, about, MCP package](../../raw/sources/2026-12-11-twelve-data-docs-and-mcp.md) (retrieved 2026-12-11)

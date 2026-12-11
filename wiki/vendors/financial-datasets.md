---
name: Financial Datasets
slug: financial-datasets
kind: vendor
aka: []
website: https://www.financialdatasets.ai/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2024
hq: "New York City, NY"
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [fundamentals, estimates, kpis, filings, ownership-holdings, insider-transactions, prices-historical, prices-realtime, macro-economic]
delivery: [api, mcp-server, python-sdk]
history_depth: "30+ years of fundamentals and KPIs; 27,000+ active and delisted US tickers (company claim, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [usage, subscription, enterprise]
free_tier: "none listed; entry is a $20 one-time credit pack (pricing page, 2026-12-11)"
redistribution: unverified
ai_use_terms: "unverified: terms page returned 404; product is marketed for AI agents"
available_via: []
direct: "true"
rating: 3
rating_note: "YC-backed (S2026) agent-oriented fundamentals API, claims 1,000+ customers; no named funds, single-founder, young."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Fundamentals, filings and insider/ownership data API built for AI agents, with an MCP server, sold on pay-per-request credits and monthly plans. Aimed at developers, small funds and teams building finance agents; the founder also publishes the open-source ai-hedge-fund and Dexter agent projects.

## Data & coverage

Per the vendor's docs (2026-12-11): income statements, balance sheets and cash flows (standardized and as-reported, tied to SEC accession numbers), segment and geographic breakdowns, detail schedules (debt, leases, M&A, buybacks, stock comp), operational KPIs and guidance, earnings with estimates and surprise flags, SEC filings with section-level access, 13D/13G/13F/Form 3/4/5/144 ownership and insider data, historical and real-time prices, US House politician trades and a macro set. Coverage is stated as 27,000+ active and delisted US tickers with 30+ years of history (company claim). Whether historical as-of snapshots are kept (point-in-time) is not stated; data is described as "as-reported", so `point_in_time` stays unverified. Accuracy claims (99.9%+, 99.99% precision) are the company's own ([site and docs](../../raw/sources/2026-12-11-financial-datasets-site-docs.md)).

## Delivery & access

Sold direct only; no aggregator carriage found. REST API (`X-API-KEY`), OpenAPI spec, webhooks on filings/earnings/insider events, and an x402 pay-per-request option in USDC with no account. Pricing (2026-12-11): $20 one-time credits (1,000 requests); Personal $200/mo (100K requests, personal licence); Professional $1,000/mo (1M requests, commercial licence); Enterprise custom (bulk delivery, backfills, SLAs, MSA). The pricing page contradicts itself on overage rates and monthly caps (see Flags) ([pricing](../../raw/sources/2026-12-11-financial-datasets-pricing.md)). Latency is claimed as new data within seconds of publication and API responses under 200 ms; not an SLA, so `latency` is unverified.

## AI readiness

Built for agent use: hosted MCP server at mcp.financialdatasets.ai (Claude, ChatGPT and Hermes named as clients), OpenAPI spec, an llms.txt docs index, and consistent field names. The terms of service URL returned 404 to the fetcher, so licence terms on LLM use, training, RAG and redistribution are unverified. Note the personal vs commercial licence split by plan.

## Traction

Company claims: "1,000+ customers" and "millions of requests daily"; "hedge funds and companies building finance agents" use it as a data layer, but no fund is named ([YC profile](../../raw/sources/2026-12-11-financial-datasets-yc-profile.md)). The founder reports 90,000+ GitHub stars across his open-source finance-agent projects, which indicates developer reach rather than institutional adoption. Funding is unverified: aggregators disagree ($500K pre-seed vs $125K seed, search snippets only).

## Position

A young, low-cost, agent-first competitor to [Financial Modeling Prep](financial-modeling-prep.md) and similar developer APIs, differentiated by filing-level citations, as-reported line items and MCP. Not an institutional source of record: no named funds, point-in-time and licence terms unconfirmed, single-founder company. Suited to prototyping and agent builds; a fund needing audited point-in-time fundamentals or redistribution rights should use [FactSet](factset.md) or similar and treat this as a supplement.

## Flags

- Per the seed sheet (2026-12-11): "Independent (YC-backed)". Confirmed: YC Summer 2026 batch per the YC profile; founded 2024, New York City.
- Pricing page inconsistency: table overage $2 and $1 per 1K vs FAQ $10 and $5 per 1K; monthly caps 1M/10M vs table 100K/1M. Confirm before budgeting.
- Terms of service not readable (404): redistribution and AI-use terms unverified.
- Funding unverified (conflicting aggregator figures).
- All accuracy, latency and customer figures are company claims.

## Sources

- [Site and docs](../../raw/sources/2026-12-11-financial-datasets-site-docs.md) (retrieved 2026-12-11)
- [Pricing](../../raw/sources/2026-12-11-financial-datasets-pricing.md) (retrieved 2026-12-11)
- [YC profile](../../raw/sources/2026-12-11-financial-datasets-yc-profile.md) (retrieved 2026-12-11)

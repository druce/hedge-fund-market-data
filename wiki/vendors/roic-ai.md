---
name: roic.ai
slug: roic-ai
kind: vendor
aka: []
website: https://www.roic.ai/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, fx]
data_types: [fundamentals, estimates, transcripts, prices-historical, corporate-actions, reference-data]
delivery: [api, mcp-server, web-app]
history_depth: "40+ years of financial statements; 17+ years of transcripts (company claim, 2026-12-11)"
latency: [eod]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: "Free plan: 5 req/min, 2 years of history, 2 quarters of transcripts, no card (2026-12-11)"
redistribution: "unverified: Business plan advertises redistribution rights; Free/Individual personal use only"
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 2
rating_note: "Low-cost fundamentals/transcripts API with MCP server; 70+ exchanges claimed; no named buy-side users found."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Fundamentals and earnings-transcript API with a REST interface, a hosted MCP server and a web research app, aimed at individual investors, developers and AI-agent builders. It sells a free plan, two low-priced self-serve plans and sales-led Business/Enterprise tiers.

## Data & coverage

Per the homepage (2026-12-11): 68k+ symbols across 70+ exchanges; income statement, balance sheet and cash flow; precomputed ratios and valuation multiples; earnings calendar, estimates, actuals and EPS surprises; call transcripts; daily prices; splits; forex (4,000+ pairs); company profiles. Claimed history: 40+ years of statements, 17+ years of transcripts, 120+ quarters per company. Point-in-time treatment, restatement handling and data sourcing are not stated. Third-party listings give inconsistent ticker counts (68k vs 60k+), so coverage is a company claim.

## Delivery & access

Sold direct. REST API (v3 per homepage), hosted MCP server, web app; Professional adds bulk downloads; Business adds bulk delivery to S3, SSO seats and a 99.9% SLA. Excel is not mentioned. Plans (pricing page, 2026-12-11): Free $0 (5 req/min, 2 years); Individual $24/month billed annually (300 req/min, 5 years); Professional $74/month billed annually (unlimited, 40+ years); Business and Enterprise contact sales. See [pricing](../../raw/sources/2026-12-11-roic-ai-pricing.md).

## AI readiness

Hosted MCP server (Streamable HTTP, OAuth) and an open-source self-hosted MCP server, per [search summary](../../raw/sources/2026-12-11-roic-ai-mcp-search.md); free plan includes MCP access. Licence terms for LLM use, training and RAG were not read (terms page returned 403): `unverified`. Pricing page limits Free and Individual to personal use; commercial use needs Business.

## Traction

Unverified. The homepage shows logos (Deutsche Bank, Merrill Lynch, RBC, PwC, TSMC) without describing them as customers. No hedge-fund users, funding, founders or headcount found.

## Position

A low-cost peer of [Financial Modeling Prep](financial-modeling-prep.md) and similar developer fundamentals APIs, with an MCP-first pitch. Reasonable for prototyping and agent workflows; for institutional use the commercial licence, point-in-time history and data provenance would need diligence. Rated 2: real product and credible pricing, but traction and provenance are unverified.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the About page (signed "ROIC AI Team"; no owner named), but ownership, founders, founding year and HQ remain unsourced.
- Pricing differs between homepage ($29 / $89 / $599) and pricing page ($24 / $74 annual, Business/Enterprise sales-led); likely billing and plan-set differences, not reconciled.
- Terms of service not read; redistribution and AI-use terms unverified.

## Sources

- [Homepage](../../raw/sources/2026-12-11-roic-ai-homepage.md) (retrieved 2026-12-11)
- [Pricing](../../raw/sources/2026-12-11-roic-ai-pricing.md) (retrieved 2026-12-11)
- [MCP and API search summary](../../raw/sources/2026-12-11-roic-ai-mcp-search.md) (retrieved 2026-12-11)

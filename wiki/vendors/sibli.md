---
name: Sibli
slug: sibli
kind: vendor
aka: []
website: https://sibli.ai
company: "SR AI Inc."
parent_page: null
categories: [research-qa]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2020
hq: "Toronto, Canada"
funding: "CAD 6M seed (USD ~4.5M), led by Staircase Ventures, announced 2024-02 per Osler/BetaKit"
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [estimates, ai-research]
delivery: [api, mcp-server, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 2
rating_note: Real product, seed funding, 2023-24 press; customers unnamed (claimed Canadian pension funds); no named buy-side clients.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Forecast-management and AI research platform that ingests institutional investors' own forecasts, broker research and text, and turns them into structured, comparable data. Per its site (2026-12-11), it targets asset managers, pension funds, hedge funds and financial institutions. The company began as Responsibli (ESG focus) and rebranded to Sibli; the operating entity named on the site is SR AI Inc.

## Data & coverage

Sibli is a workflow layer rather than a data vendor. Per [the site](../../raw/sources/2026-12-11-sibli-site.md) (2026-12-11) it ingests internal and broker forecasts and analyst notes, text (news, disclosures, call transcripts) and licensed vendor data (financial, consensus, transaction, alternative). Use cases: forecast management, scenario analysis, dynamic consensus comparison, company scoring, controversy monitoring, alerts. Asset-class coverage is not stated; `multi-asset` reflects the generic positioning only. Coverage depth and history: unverified.

## Delivery & access

Per the site (2026-12-11): deployable as a private cloud in the client's own VPC, with an interface for users, and API or MCP integration into internal systems. Excel forecasts are ingested without templates. No Bloomberg, FactSet or marketplace distribution is shown. Latency and point-in-time handling: unverified.

## AI readiness

Built as an AI tool: the site cites "Text Parsing and Agent Chains" and "Causal Discovery", and offers MCP integration. No model provider is named. Licence terms on LLM use or training on client data: unverified (the site links a Trust Center; not read).

## Traction

- Seed round of CAD 6M (about USD 4.5M) led by Staircase Ventures, with The Group Ventures, Burst Capital, MaRS IAF and others, per [BetaKit](../../raw/sources/2026-07-28-sibli-traction.md); Osler lists the close as 2024-02-13 (BetaKit dates it mid-December 2023: dates differ).
- BetaKit reports the company claims work with institutional customers across fixed income, real estate, private equity and venture capital, and relationships with some of Canada's largest pension funds; no names were disclosed. Company claim, 2023-24.
- The site lists no customers or case studies (2026-12-11). No named hedge-fund client found.
- Seed-sheet marks a founder note (Alik Sokolov); BetaKit confirms he is founder and CEO. LinkedIn shows roughly 11-50 employees (2026-07-20, see [LinkedIn](../../raw/sources/2026-07-20-sibli-linkedin.md)).

## Position

Small early-stage company in [Research Q&A](../categories/research-qa.md), aimed at the model/forecast side of buy-side research rather than at document search. Differs from enterprise doc-analysis tools in centring on the client's own forecasts. Evidence of scale and named buy-side adoption is thin, hence a 2.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the funding sources (venture seed round, government grant); no ownership change found.
- Funding date discrepancy: BetaKit says mid-December 2023; Osler lists 2024-02-13. Unresolved.
- No funding after the 2023-24 seed found in searches (2026-12-11); not confirmed absent.
- Customer claims (Canadian pension funds) are unnamed and company-sourced.

## Sources

- [sibli-site](../../raw/sources/2026-12-11-sibli-site.md) (retrieved 2026-12-11)
- [sibli-homepage](../../raw/sources/2026-07-20-sibli-homepage.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki, read)
- [sibli-linkedin](../../raw/sources/2026-07-20-sibli-linkedin.md) (retrieved 2026-07-20; imported, read)
- [sibli-seed-vendors](../../raw/sources/2026-07-20-sibli-seed-vendors.md) (retrieved 2026-07-20; imported, read)
- [sibli-traction](../../raw/sources/2026-07-28-sibli-traction.md) (retrieved 2026-07-28; imported, read)

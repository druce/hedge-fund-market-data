---
name: Carta
slug: carta
kind: vendor
aka: []
website: https://carta.com
company: null
parent_page: null
categories: [due-diligence-data-room]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2012
hq: San Francisco, US
funding: about $1.2B raised in venture rounds, per Wikipedia (secondary), retrieved 2026-12-11
hf_traction: unverified
asset_classes: [private-markets]
data_types: [private-markets-data]
delivery: [unverified]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Large private-markets software firm, but no hedge-fund or data-licensing evidence; fund admin targets VC/PE/credit.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Private-markets software and fund-administration platform (cap tables, fund admin, valuations) that sits adjacent to, rather than inside, hedge-fund data licensing. It started as cap-table software (eShares, 2012; renamed Carta 2017) and now sells fund administration for venture, private equity and private credit funds ([company profile](../../raw/sources/2026-12-11-carta-company-profile.md), [fund admin](../../raw/sources/2026-12-11-carta-fund-admin-ai.md)).

## Data & coverage

Not a market-data vendor. Carta holds the cap-table and fund records of its own customers. It states 9,000+ funds and SPVs on platform and $220B+ in fund assets under administration (company claims, as read from search summaries of its pages, 2026-12-11). Add-ons: fund tax, capital call lines, KYC/AML. Whether any of this data is licensed out as a dataset is unverified.

## Delivery & access

Delivery formats (API, feeds, etc.) are unverified; carta.com blocked the fetcher on 2026-12-11. Sold directly; no aggregator channel found.

## AI readiness

Carta says it is building agentic AI features in fund admin (AI tracebacks of how a metric was calculated, proactive alerts) and states it does not train internal or third-party generative AI models on customer data (company claims, 2026-12-11; snippet-level). No MCP server or LLM data-licence terms found: unverified.

## Traction

No named hedge-fund customers found. Named customers in the company profile are operating companies (Slack, Calendly, Affirm) and venture firms generally ([source](../../raw/sources/2026-12-11-carta-company-profile.md)). Hedge-fund fit is unverified.

## Position

Established in private-markets back-office software, but its fund admin is aimed at VC/PE/private credit, so for a hedge-fund front office it matters mainly for private-fund holdings, SPVs and diligence workflows. Compare [Anduin](anduin.md) and [Datasite](datasite.md) in the same category. Rated by judgment: scale is real but buy-side (hedge fund) evidence is absent.

## Flags

- Per the seed sheet (2026-12-11): "Survey write-in (no wiki page). Independent (private)". Private status consistent with the company profile; no filing or Carta-owned source confirms it.
- Carta site returned 403; fund-admin and AI claims come from search-result summaries of Carta pages, treated as company claims.
- Scope: carta.com products are mostly outside hedge-fund data licensing; kept per the curator's no-filtering decision.
- Wikipedia reports an Avantia acquisition (May 2026, "Carta Law"); no primary source opened, so not stated as fact on this page.
- HQ and valuation figures vary across secondary sources; funding stays secondary-sourced.

## Sources

- [Carta fund administration and AI](../../raw/sources/2026-12-11-carta-fund-admin-ai.md) (retrieved 2026-12-11)
- [Carta company profile](../../raw/sources/2026-12-11-carta-company-profile.md) (retrieved 2026-12-11)

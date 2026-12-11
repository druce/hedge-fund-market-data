---
name: Valyu
slug: valyu
kind: vendor
aka: []
website: https://www.valyu.ai/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2023 (LinkedIn profile and Tracxn-derived snippet, 2026-07-20)
hq: London, UK per VC Backed listing; San Francisco with London office per LinkedIn (2026-07-20)
funding: $500K pre-seed, a16z crypto, 2024-03 (VC Backed listing; no later round found 2026-07-28)
hf_traction: unverified
asset_classes: [equities, multi-asset]
data_types: [filings, transcripts, fundamentals, macro-economic, news, prices-delayed, research-search, ai-research]
delivery: [api, mcp-server, python-sdk]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [usage, freemium]
free_tier: Docs state 2,000 free credits/month (work email), 1,000 (personal); pricing page states none (2026-12-11)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Real API with hosted MCP and one buy-side intermediary customer; $500K pre-seed, tiny team, no named funds.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Search and retrieval API that gives AI agents cited access to SEC filings, financial data, research papers and the open web. Valyu describes it as "one API to search specialist, proprietary and web sources" ([homepage](../../raw/sources/2026-07-20-valyu-homepage.md)) and as "the retrieval layer for finance agents" ([finance page](../../raw/sources/2026-07-20-valyu-finance-product.md)). It also sells a DeepResearch API for long-form tasks and a life-sciences vertical. It is an AI-infrastructure retrieval layer, not a market-data vendor.

## Data & coverage

Per the docs (2026-12-11): SEC filings indexed by section; earnings, markets and economic data; full-text papers including licensed Wiley journals; clinical trials, drugs and patents; open web and news ([docs](../../raw/sources/2026-12-11-valyu-docs.md)). The finance page (2026-07-20) adds transcripts, fundamentals, private market data, prediction markets and licensed research. Pricing lists "stock prices" as a priced source ([pricing](../../raw/sources/2026-12-11-valyu-pricing.md)); price delay, depth and universe are not stated. Point-in-time or as-of retrieval is not stated.

## Delivery & access

Search, Contents and DeepResearch REST APIs with Python, TypeScript and Rust SDKs, a CLI, and a hosted MCP server at docs.valyu.ai/mcp; integrations with LangChain, LlamaIndex, Vercel AI SDK and n8n (docs, 2026-12-11). Search and Contents respond in "seconds"; DeepResearch instant mode returns in under 30 seconds, heavier modes up to 90 minutes. The finance page mentions private indexing and forward-deployed engineering.

Pricing is usage-based from one credit balance. Per 1,000 results: web about $0.63, stock prices $6, SEC filings $12, licensed journals $30; DeepResearch costs 8 to 2,500 credits per task by mode. Plans start at $29/month for 5,000 credits (docs). The enterprise tier has no published terms. The docs and pricing pages disagree on free credits (see Flags).

## AI readiness

Built for LLM agents: structured, cited outputs, a hosted MCP server and agent-framework integrations. Licence terms covering AI use of the underlying sources, and redistribution, are not published in the sources read (`unverified`).

## Traction

- o11, a fintech building agents for banks, PE firms, hedge funds and asset managers, uses Valyu as its data layer; Valyu's own case study, 2026-07-28 ([traction](../../raw/sources/2026-07-28-valyu-traction.md)). o11 is an intermediary, not a fund.
- Valyu's blog says 78% of "Universe Coverage" queries in a 4.2M-query Q1 sample came from buy-side users and mentions an unnamed "well known buy-side client base" (self-reported, no names).
- The finance page names no customers. No named hedge fund found.

## Position

Developer-oriented agent retrieval layer that competes with web-search APIs and with MCP offerings from established data vendors more than with licensed market-data feeds. About 10 employees (LinkedIn, 2026-07-20) and $500K total known funding ([funding](../../raw/sources/2026-07-20-valyu-funding.md)); funding is recorded, not scored. Rated 2 because adoption by funds is self-claimed only.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with LinkedIn "Privately Held" and a single pre-seed round; no acquirer found.
- Contradiction: docs page states monthly free credits; pricing page states no free allowance (both 2026-12-11).
- HQ differs by source: London (VC Backed) vs San Francisco with London office (LinkedIn).
- Founding year 2023 rests on LinkedIn and a Tracxn-derived search snippet.
- Traction claims are vendor-published only.

## Sources

- [valyu-docs](../../raw/sources/2026-12-11-valyu-docs.md) (retrieved 2026-12-11)
- [valyu-pricing](../../raw/sources/2026-12-11-valyu-pricing.md) (retrieved 2026-12-11)
- [valyu-finance-product](../../raw/sources/2026-07-20-valyu-finance-product.md) (retrieved 2026-07-20; imported from the sibling wiki)
- [valyu-funding](../../raw/sources/2026-07-20-valyu-funding.md) (retrieved 2026-07-20; imported)
- [valyu-homepage](../../raw/sources/2026-07-20-valyu-homepage.md) (retrieved 2026-07-20; imported)
- [valyu-traction](../../raw/sources/2026-07-28-valyu-traction.md) (retrieved 2026-07-28; imported)

---
name: Kensho
slug: kensho
kind: vendor
aka: []
website: https://kensho.com
company: S&P Global Inc.
parent_page: sp-global
categories: [research-qa]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Acquired by S&P Global; deal announced 2018-03-06, completed 2018-04-09 per S&P Global press release; operates as S&P Global's AI unit"
verify_after: null
founded: 2013
hq: "Cambridge, MA and New York City"
funding: "~$67.5M raised pre-acquisition per TechCrunch (secondary sources say up to ~$100M); acquired for ~$550M, 2018"
hf_traction: "No named funds. S&P Global names hedge fund managers as intended users of the Claude integration (2025-07-15); no customers named"
asset_classes: [equities, private-markets]
data_types: [fundamentals, estimates, transcripts, entity-data, ai-research]
delivery: [mcp-server, python-sdk, api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: "Scribe: 10 free hours per cached 2026-07-20 snippet; LLM-ready API: none stated"
redistribution: unverified
ai_use_terms: "permitted: product built to feed S&P Global data to LLMs/agents via MCP; licence terms unverified"
available_via: [sp-global]
direct: "true"
rating: 3
rating_note: "S&P Global AI unit, 2018 deal, live MCP/LLM-ready API; sold via S&P Marketplace; no named buy-side customers found."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI unit of S&P Global that sells an "LLM-ready API" and MCP server giving LLMs and agents grounded access to S&P Capital IQ and other S&P Global data. Founded in 2013 and acquired by S&P Global in 2018, it now positions itself as S&P Global's "innovation engine" rather than a standalone analytics vendor. Earlier products include NERD (entity recognition and linking) and Scribe (financial audio transcription).

## Data & coverage

The LLM-ready API covers S&P Capital IQ Financials, Market Data, Business Relationships, Earnings Call Transcripts, Company Intelligence and M&A Transactions, with Estimates, Private Company Financials, Professionals and Key Developments added in 2026 (per the Kensho news post). It is a retrieval layer over [S&P Global](sp-global.md) data, not an independent dataset. NERD "recognizes nearly 100 million entities" and links to Capital IQ or Wikidata records. Transcript coverage figures: only "3,500+ US-listed companies" is sourced; a 35,000-calls-a-year figure is unverified. Sources: [LLM-ready API](../../raw/sources/2026-12-11-kensho-llm-ready-api.md), [NERD and Scribe](../../raw/sources/2026-07-20-kensho-nerd-scribe-products.md).

## Delivery & access

MCP server (works with any MCP-compatible app) or a Python client; documented integrations: Claude, ChatGPT, Gemini Enterprise, Microsoft Copilot, Amazon Quick Suite, Databricks, Mistral (beta). Access is requested through the Kensho listing on the S&P Global Marketplace. Pricing is not published; whether a Capital IQ Pro subscription is required is not stated. Scribe offered 10 free hours (2026-07-20 snippet). Sources conflict on remote MCP: the docs said none exists, the Kensho news post and a Claude connector say it does.

## AI readiness

Core of the offer. The press release (2025-07-15) says Kensho built the MCP server so S&P Global data is available inside Claude, as part of Anthropic's Financial Analysis Solution; answers link back to source documents in Capital IQ Pro where available. Licence terms for AI use, training or redistribution are not published in the cached sources.

## Traction

No named hedge fund or asset manager customers found. S&P Global's 2025-07-15 release names hedge fund managers, PE and banking analysts as intended users only. Kensho cites partnerships with Anthropic, OpenAI, Google Cloud, Microsoft, AWS, Databricks, Snowflake and LangChain, and 13 patents (2018-2025). Aggregator sites claiming hedge fund use were not treated as evidence.

## Position

Not a standalone competitor to research copilots so much as S&P Global's AI distribution channel: buyers get it as a way to reach Capital IQ data from their own LLM stack. Direct licensable through S&P Global only; the buy-side evidence is weaker than the parent's. Rated 3 on that basis.

## Flags

- Seed sheet claim (acquired by S&P Global, 2018-03) confirmed: announced 2018-03-06, completed 2018-04-09 per S&P Global press release; price about $550M per 10-Q.
- Prior funding differs by source ($67.5M TechCrunch vs up to $100M aggregators).
- Remote MCP availability contradicts between docs and news post.
- Hedge fund customers unverified.

## Sources

- [kensho-llm-ready-api](../../raw/sources/2026-12-11-kensho-llm-ready-api.md) (retrieved 2026-12-11)
- [kensho-sp-anthropic-and-close](../../raw/sources/2026-12-11-kensho-sp-anthropic-and-close.md) (retrieved 2026-12-11)
- [kensho-acquisition](../../raw/sources/2026-07-20-kensho-acquisition.md) (retrieved 2026-07-20; imported)
- [kensho-homepage-current](../../raw/sources/2026-07-20-kensho-homepage-current.md) (retrieved 2026-07-20; imported)
- [kensho-nerd-scribe-products](../../raw/sources/2026-07-20-kensho-nerd-scribe-products.md) (retrieved 2026-07-20; imported)

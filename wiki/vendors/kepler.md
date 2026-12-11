---
name: Kepler
slug: kepler
kind: vendor
aka: []
website: https://kepler.ai
company: Keru AI Inc.
parent_page: null
categories: [research-qa]
subcategory: public-equity-ai-analysts
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2025
hq: New York
funding: 'Undisclosed; investors named: Mantis VC, Company Ventures (kepler.ai, 2026-07-20); newsletter says $7M+ raised, unannounced (2026-06-07)'
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, transcripts, ai-research]
delivery: [web-app, excel-add-in, mcp-server, api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: 'permitted: site states no training on customer data (2026-12-11); licence terms unverified'
available_via: []
direct: 'true'
rating: 3
rating_note: Real product, Anthropic case study and SOC 2 Type II; no named customers, founded 2025.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI research platform for finance that answers analyst questions over SEC filings, transcripts and market data, with each number traced to a source document, page and line item. Built by Keru AI Inc. (New York); "Kepler for Finance" is the first product and a broader "Kepler for Industry" and platform are also listed ([homepage](../../raw/sources/2026-12-11-kepler-homepage.md)). The design separates language understanding (LLM) from deterministic data retrieval and computation in code ([about](../../raw/sources/2026-07-20-kepler-about.md)).

## Data & coverage

- 26M+ SEC filings, stored in full including XBRL; 14,000+ companies in 120+ countries (homepage, 2026-12-11). The Anthropic case study gives 50M+ public and 1M+ private documents across 27 markets ([case study](../../raw/sources/2026-12-11-kepler-anthropic-case-study.md)).
- Earnings transcripts and investor presentations; Quartr supplies transcripts and IR decks for 15,000+ companies via API ([traction](../../raw/sources/2026-07-28-kepler-traction.md), 2026-07-28).
- Users can add their own documents. History depth and point-in-time handling: unverified.

## Delivery & access

Web app, Excel and PowerPoint add-ins, a connector inside Claude, and an MCP server and API for custom agents (homepage, 2026-12-11). Workbooks export to Excel with formulas and sources intact. Not listed on any aggregator per sources read. Direct sale ("Request Demo").

## AI readiness

The product is itself an AI layer, with MCP and API access. The site states "No training on your data" and describes org-scoped projects and separate customer and market databases (2026-12-11). Underlying model use: Claude Opus 4.7 and Sonnet 4.6 per the case study. Formal licence or terms text was not retrieved; terms for redistribution are unverified.

## Traction

- No customer is named anywhere sourced. Homepage carries anonymous testimonials, including a Managing Director at a multi-billion dollar fund (2026-12-11).
- Anthropic published a case study (2026-04-30) and wire pickup followed (2026-05); Kepler interviewed 147 financial firms in development, but the article does not say any are customers.
- Quartr describes a data-supply partnership and generically says users include analysts at hedge funds, PE and investment banks (2026-07-28).

## Position

Early-stage entrant in the AI research-copilot space, focused on auditable, citation-level answers. Compare with the other pages in [Research / Q&A](../categories/research-qa.md). Rated by judgment: recognition from Anthropic and SOC 2 Type II are positives; founded 2025 with no named buy-side customers keep it at 3.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with sources (no acquirer found), but no ownership filing was read.
- Funding: unverified. A newsletter says $7M+ raised and no announced round; aggregator figures ($7.3M to $233M) conflict and may refer to other companies named Kepler (Kepler Communications; Kpler). Not used.
- Pricing, licence terms and `redistribution` unverified. ISO 27001 listed as in progress.
- Name collision: unrelated companies include Kepler Communications (space) and Kpler (commodities data, a separate page in this wiki).

## Sources

- [kepler-homepage (2026-12-11)](../../raw/sources/2026-12-11-kepler-homepage.md) (retrieved 2026-12-11)
- [kepler-anthropic-case-study](../../raw/sources/2026-12-11-kepler-anthropic-case-study.md) (retrieved 2026-12-11)
- [kepler-about](../../raw/sources/2026-07-20-kepler-about.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [kepler-homepage (2026-07-20)](../../raw/sources/2026-07-20-kepler-homepage.md) (retrieved 2026-07-20; imported)
- [kepler-traction](../../raw/sources/2026-07-28-kepler-traction.md) (retrieved 2026-07-28; imported)

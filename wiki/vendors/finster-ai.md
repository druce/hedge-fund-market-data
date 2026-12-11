---
name: Finster AI
slug: finster-ai
kind: vendor
aka: []
website: https://www.finster.ai/
company: null
parent_page: null
categories: [agent-platforms]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2023
hq: London (New York office opening per 2025-10 release)
funding: "$15M seed + Series A announced 2025-10; Series B with UBS and FactSet 2026-08 (amount undisclosed)"
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, ai-research]
delivery: [web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [factset]
direct: "true"
rating: 3
rating_note: Funded by UBS and FactSet and powers FactSet's banking AI, but no named buy-side customers and bank-led focus.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI-native research and agent-orchestration platform for investment banks, asset managers and institutional investors. Per its homepage (2026-12-11) it is an "AI research partner for finance" that automates research, financial analysis and workflow tasks, with source citations on every answer. Founded 2023 and based in London; CEO Siddhant Jayakumar, formerly of Google DeepMind ([funding](../../raw/sources/2026-07-20-finster-ai-funding.md)).

## Data & coverage

The company states a proprietary data pipeline of "1M+ documents across 8,000+ companies", with strong EMEA and APAC coverage ([homepage](../../raw/sources/2026-12-11-finster-ai-homepage.md); company claim). The platform also combines structured financial data, unstructured content and a firm's own institutional knowledge ([Series B release](../../raw/sources/2026-12-11-finster-ai-ubs-series-b.md)). Document types, history depth and point-in-time handling are unverified.

## Delivery & access

Web application and Microsoft Excel/PowerPoint connections per the 2026-08 release; the 2026-03 release says it integrates with the Office suite. Deployment options named: virtual private cloud and single-tenant ([FactSet partnership](../../raw/sources/2026-12-11-finster-ai-factset-partnership.md)). No API, MCP server or Excel add-in is documented on the homepage (2026-12-11), and no pricing is published (demo request only), so pricing is unverified. Via [FactSet](factset.md), Finster's engine powers FactSet's AI for Banking, which was in private preview with select clients as of 2026-03-30.

## AI readiness

The product is itself an AI layer: multi-model orchestration ("no model lock-in"), proactive agents triggered by new filings or disclosures, and audit trails linking answers to sources. Data controls sit within the customer's governance perimeter, with private deployment options (homepage, 2026-12-11). It is a consumer of data rather than a licensor, so redistribution and AI-use terms for its own content are unverified.

## Traction

- Company claim (2025-10): "several leading financial institutions, including tier 1 global investment banks and asset managers" are partnering or piloting; none named.
- Strategic investments from FactSet (2026-03-30) and UBS Investment Bank (2026-08-10) ([partnership](../../raw/sources/2026-12-11-finster-ai-factset-partnership.md), [Series B](../../raw/sources/2026-12-11-finster-ai-ubs-series-b.md)).
- No hedge fund customer is named in any source found.

## Position

Agent platform positioned mainly at investment banking, with asset management as a stated secondary market. The FactSet tie-in gives distribution and credibility, but buy-side hedge-fund adoption is undocumented. Compare other entries in [Agent Platforms](../categories/agent-platforms.md).

## Flags

- Seed sheet (2026-12-11) said "Independent": consistent with sources; FactSet and UBS are investors, amounts and stakes undisclosed.
- Funding contradiction: the imported funding source notes aggregator figures ($58.3M cumulative; $26.5M in 2026-03) that are unconfirmed. Primary releases disclose only $15M (2025-10) and an undisclosed Series B (2026-08). Cumulative funding is unverified.
- No named buy-side customers; hf_traction stays unverified.

## Sources

- [finster-ai-funding](../../raw/sources/2026-07-20-finster-ai-funding.md) (retrieved 2026-07-20; imported from the sibling wiki, read)
- [finster-ai-homepage (2026-07-20)](../../raw/sources/2026-07-20-finster-ai-homepage.md) (retrieved 2026-07-20; imported, read)
- [homepage](../../raw/sources/2026-12-11-finster-ai-homepage.md) (retrieved 2026-12-11)
- [FactSet partnership](../../raw/sources/2026-12-11-finster-ai-factset-partnership.md) (retrieved 2026-12-11)
- [Series B / UBS](../../raw/sources/2026-12-11-finster-ai-ubs-series-b.md) (retrieved 2026-12-11)

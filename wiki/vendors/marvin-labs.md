---
name: Marvin Labs
slug: marvin-labs
kind: vendor
aka: []
website: https://www.marvin-labs.com
company: null
parent_page: null
categories: [research-qa]
subcategory: public-equity-ai-analysts
listed: true
status: independent
ownership_note: Founder-led, bootstrapped, no outside investors per company about page, 2026-07-20
verify_after: null
founded: 2024
hq: London, UK
funding: bootstrapped
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, transcripts, fundamentals, macro-economic, sentiment, ai-research]
delivery: [web-app, api, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [usage, subscription]
free_tier: $10 of usage at signup on pay-as-you-go plan (2026-12-11)
redistribution: display-only
ai_use_terms: 'unverified: terms treat Research Content as confidential; silent on model training'
available_via: []
direct: 'true'
rating: 2
rating_note: Real product, bootstrapped 2024 start-up with usage pricing; no named funds or institutional customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI equity-research copilot that answers analyst questions over company filings, earnings calls and press releases, with each figure linked to its source. Founded 2024 in London and led by Alex Hoffmann, a former Credit Suisse credit structurer ([company](../../raw/sources/2026-07-20-marvin-labs-founder.md)). Features listed as of 2026-12-11: AI Analyst Chat, Deep Research Agents, Guidance Scorecard, Connectors, Sentiment Analysis, Automated Data Import ([site](../../raw/sources/2026-12-11-marvin-labs-pricing.md)).

## Data & coverage

Company disclosures (filings, calls, press releases), economic data, customer-uploaded broker notes and internal documents (stated private to the user), and licensed data through "about 70 connectors" spanning fundamentals, market data and expert networks (company claim, 2026-12-11). The connector list was not itemised in the cached source. Earlier snapshot (2026-07-20) listed five years of financial statements, a daily 0-100 management-sentiment score and a company-relationship map ([homepage](../../raw/sources/2026-07-20-marvin-labs-homepage.md)). Latency, history depth and point-in-time handling: unverified.

## Delivery & access

Web app, REST API and an MCP server (usable from Claude, ChatGPT and Microsoft Copilot), all priced the same as the app (2026-12-11). No Excel add-in mentioned. Not sold through any aggregator found. Self-serve signup.

## AI readiness

The product is itself an AI layer. The MCP server lets a fund's own assistant call it. Terms (2026-12-11) treat Research Content as confidential and used only to provide the service, but do not say whether customer data trains models; third-party model providers' terms apply when using ChatGPT/Claude via MCP. Content is licensed for internal use; systematic retrieval to build a database is barred ([terms](../../raw/sources/2026-12-11-marvin-labs-terms.md)). Outputs "may contain errors or omissions".

## Traction

Testimonials from buy-side analysts in Europe and a sell-side analyst in Asia, no named firms (2026-07-20). No named hedge fund or institutional customers found in 2026-12-11 searches. Third-party comparisons name AlphaSense and Quartr as competitors; one comparison is competitor marketing.

## Position

Small self-serve challenger in the [Research / Q&A](../categories/research-qa.md) category, priced by usage ($3/$15 per million input/output tokens, $0.03 per search or data call, $0.01 per uploaded page) with plans at $89 and $399 a month, plus custom Enterprise. Positioned against incumbents such as [AlphaSense](alphasense.md) on price and openness via MCP/API; far smaller and without disclosed institutional clients.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the company's own bootstrapped, no-outside-investors statement (2026-07-20).
- hf_traction unverified: no named funds.
- The July 2026 snapshot described Standard/Pro/free plans with daily AI credits; the December page shows usage-based pricing with dollar credits. Pricing has changed within five months.
- Connector list (~70) not itemised; coverage depth unverified.

## Sources

- [marvin-labs-founder](../../raw/sources/2026-07-20-marvin-labs-founder.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki, read)
- [marvin-labs-homepage](../../raw/sources/2026-07-20-marvin-labs-homepage.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki, read)
- [site and pricing](../../raw/sources/2026-12-11-marvin-labs-pricing.md) (retrieved 2026-12-11)
- [terms](../../raw/sources/2026-12-11-marvin-labs-terms.md) (retrieved 2026-12-11)

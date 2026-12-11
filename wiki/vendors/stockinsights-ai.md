---
name: StockInsights AI
slug: stockinsights-ai
kind: vendor
aka: []
website: https://www.stockinsights.ai/
company: null
parent_page: null
categories: [research-qa]
subcategory: public-equity-ai-analysts
listed: true
status: independent
ownership_note: null
verify_after: null
founded: '2023 (LinkedIn, 2026-07-20) or 2024 (Tracxn/Crunchbase, 2026-07-28): sources differ'
hq: Bengaluru, India (Tracxn/Crunchbase aggregator profiles, 2026-07-28)
funding: none recorded (Tracxn/Crunchbase, 2026-07-28)
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, transcripts, ai-research, research-search, kpis]
delivery: [web-app, api, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: 'Free plan: 10 summaries, 10 searches, 5-stock watchlist; API 7-day trial of up to 100 calls (2026-12-11)'
redistribution: unverified
ai_use_terms: 'permitted: customer inputs, private datasets and outputs not used to train stockinsights.ai or third-party models (pricing page, 2026-12-11)'
available_via: []
direct: 'true'
rating: 2
rating_note: Small self-serve AI filings tool (2-10 staff per LinkedIn); no named fund customers, funding or independent press found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI assistant for public-equity research that summarises earnings calls and SEC filings, runs search over them and sends watchlist alerts. Run by Serendib Labs Technologies Pvt Ltd, Bengaluru, co-founded by Sahas Nanabala and Ganesh Voona ([blog and company](../../raw/sources/2026-07-20-stockinsights-ai-product.md); [founders](../../raw/sources/2026-07-28-stockinsights-ai-traction.md)).

## Data & coverage

US and India company data, priced separately because source coverage and licensing costs differ ([pricing](../../raw/sources/2026-12-11-stockinsights-ai-pricing.md), 2026-12-11). Features: earnings-call summaries, SEC filing search, KPI extraction per LinkedIn. India feeds include announcements, quarterly results, transcripts, investor presentations, annual reports and XBRL statements. Coverage lists, history depth and point-in-time handling are not published: unverified.

## Delivery & access

Web app; API (India: Core/Plus/Premium; US: Developer/Business) with webhooks for new India filings; MCP/plugin access on Free and Pro plans (pricing page, 2026-12-11). API prices are not listed. Latency stated only as "before the XBRL filing" for Premium result webhooks; no latency class is claimed.

## AI readiness

Native LLM product with an MCP/plugin endpoint. Terms state customer inputs, private datasets and outputs are not used to train its or third-party models. Outputs are labelled informational, not investment advice.

## Traction

No named hedge-fund or institutional customers, case studies or independent press found (2026-07-20, 2026-07-28, re-checked by search 2026-12-11). Company size 2-10 employees per LinkedIn. Targets individual investors, developers, small funds and student groups. Pricing: Free; Pro $17/month or $200/year; API and Business by contact.

## Position

Entry-level competitor in [Research Q&A](../categories/research-qa.md), closer to a retail or small-fund tool than to enterprise document-analysis platforms. Differentiators: low price, India coverage, API and MCP access.

## Flags

- Seed sheet (2026-12-11) says "Independent": consistent with no parent or funding found; status set to independent.
- Founding year conflict: LinkedIn says 2023, Tracxn/Crunchbase say 2024. Both kept.
- HQ and funding come from aggregator profiles, not a primary source.
- The pricing page was fetched as text on 2026-12-11; the earlier homepage fetch returned only a JS loading shell.

## Sources

- [stockinsights-ai-pricing](../../raw/sources/2026-12-11-stockinsights-ai-pricing.md) (retrieved 2026-12-11)
- [stockinsights-ai-homepage](../../raw/sources/2026-07-20-stockinsights-ai-homepage.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki, read)
- [stockinsights-ai-linkedin](../../raw/sources/2026-07-20-stockinsights-ai-linkedin.md) (retrieved 2026-07-20; imported, read)
- [stockinsights-ai-product](../../raw/sources/2026-07-20-stockinsights-ai-product.md) (retrieved 2026-07-20; imported, read)
- [stockinsights-ai-traction](../../raw/sources/2026-07-28-stockinsights-ai-traction.md) (retrieved 2026-07-28; imported, read)

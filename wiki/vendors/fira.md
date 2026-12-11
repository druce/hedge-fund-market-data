---
name: Fira
slug: fira
kind: vendor
aka: []
website: https://firaresearch.com/
company: null
parent_page: null
categories: [research-qa]
subcategory: public-equity-ai-analysts
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: San Francisco, per YC profile 2026-07-20
funding: Y Combinator Winter 2025; amount undisclosed by company (YC page, 2026-07-20)
hf_traction: unverified
asset_classes: [equities, fx]
data_types: [filings, transcripts, prices-historical, broker-research, ai-research]
delivery: [web-app, mcp-server, excel-add-in]
history_depth: 20+ years of daily stock and FX data (YC launch post, 2026-12-11)
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, enterprise]
free_tier: Fira MCP free to try; no limits or paid tiers published (YC launch post, 2026-12-11)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: YC W25 startup, 4-person team; filings and transcripts via MCP; no named customers or hedge-fund use found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI financial-research assistant and MCP data connector for filings, transcripts and market data, with cell- and paragraph-level citations. Fira (firaresearch.com) is Y Combinator Winter 2025 backed; the company says it analyses SEC filings, investor presentations and Excel files, and extracts PDFs into Excel models ([homepage](../../raw/sources/2026-12-11-fira-homepage-security.md)). The legal entity shown on a related site is Fira Finance, Inc. ([MCP launch](../../raw/sources/2026-12-11-fira-mcp-launch.md)).

## Data & coverage

Per the vendor's YC launch post (2026-12-11): SEC filings for 8,000+ active US companies, UK Companies House records for 5M+ private companies, filings for 10,000+ companies in 50+ countries, earnings call transcripts with Q&A, and 20+ years of daily stock and FX data, plus custom enterprise datasets ([MCP launch](../../raw/sources/2026-12-11-fira-mcp-launch.md)). The homepage adds broker research, web/news and YouTube transcripts, and connectors to a firm's SharePoint, Google Drive and Box. Transcripts and filings are partly supplied through the Quartr API, per a 2025-03-04 Quartr release ([Quartr](../../raw/sources/2026-12-11-fira-quartr-partnership.md)). Point-in-time treatment, estimates and fundamentals datasets: unverified.

## Delivery & access

Web app with an Excel agent and Excel exports; Fira MCP works with Claude, Claude for Excel, ChatGPT and Copilot, with a stated setup of about 3 minutes. Not on any aggregator per sources found. No public API documentation found. Pricing: no price list; homepage offers "Book a demo", the MCP is "free to try" with no paid tiers published.

## AI readiness

Native: the product is itself an LLM research layer and an MCP server. Homepage states "No Training on Your Data", company data isolation, SOC 2 and GDPR compliance, and a bespoke DPA ([homepage](../../raw/sources/2026-12-11-fira-homepage-security.md)). Terms of service not found; licence terms for the underlying filings and transcripts are unverified.

## Traction

No customers named on the homepage or YC pages; the homepage use-case examples (Microsoft, Nike, Evertec) are demos. YC profile (2026-07-20) describes a 4-person San Francisco team and targets hedge funds among other finance users ([YC](../../raw/sources/2026-07-20-fira-ycombinator.md)). Only named relationship is Quartr as a data supplier. Hedge-fund adoption: unverified.

## Position

An early-stage entrant in public-equity AI analysts / MCP-delivered filings data, competing with larger and better-evidenced tools in [Research / Q&A](../categories/research-qa.md). Rated 2: product is real and documented, but scale and buy-side use are unevidenced.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with YC-backed startup status; no ownership event found.
- Funding: one third-party aggregator reportedly lists a $500,000 pre-seed (2025-03); not company-sourced, so not recorded as fact.
- Related brand: the MCP launch post is credited to "Artil", whose site is footed "© 2026 Fira Finance, Inc." and sells agent email/SMS accounts. Relationship (pivot, sister product, rebrand) is unexplained; verify before treating Fira as a continuing finance product.

## Sources

- [fira-homepage-security](../../raw/sources/2026-12-11-fira-homepage-security.md) (retrieved 2026-12-11)
- [fira-mcp-launch](../../raw/sources/2026-12-11-fira-mcp-launch.md) (retrieved 2026-12-11)
- [fira-quartr-partnership](../../raw/sources/2026-12-11-fira-quartr-partnership.md) (retrieved 2026-12-11)
- [fira-homepage](../../raw/sources/2026-07-20-fira-homepage.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [fira-ycombinator](../../raw/sources/2026-07-20-fira-ycombinator.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)

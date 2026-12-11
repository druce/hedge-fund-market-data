---
name: Pascal AI Labs
slug: pascal-ai-labs
kind: vendor
aka: []
website: https://www.pascalailabs.com
company: null
parent_page: null
categories: [research-qa]
subcategory: model-integrated-research
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2024 (per search-engine summary of aggregator profiles; unverified)
hq: Bangalore, India (offices in New York and London per 2025-09-15 release)
funding: $3.1M seed, announced 2025-09-15, led by Kalaari Capital
hf_traction: 'Named: Kotak Mahindra AMC (deployment announced 2026-02-09) and ICICI Prudential AMC (logo only); no named hedge fund. 25+ firms is a company claim, 2025-09'
asset_classes: [equities]
data_types: [ai-research, filings, broker-research]
delivery: [web-app, excel-add-in, mcp-server, api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: no free tier stated; demo only
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Real product, 2 named Indian asset-manager customers, $3.1M seed; no named hedge fund; claims self-reported.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Agentic AI research platform for institutional investors that runs analyst workflows (earnings analysis, IC memos, DDQ, screening) over a firm's own documents, filings and broker research. Bangalore-based; the 2025-09-15 release names private equity, asset managers and institutional investors as targets, and the homepage also lists hedge funds and investment banks (as of 2026-12-11). Built around a proprietary knowledge/context graph with source-cited outputs and audit logs.

## Data & coverage

Mostly a workflow layer over customer data rather than a data licensor. The homepage lists filings, broker research, IC memos, past deals, trade files and a DDQ library, with "50M+" pages indexed and "34+" connectors ([homepage, 2026-12-11](../../raw/sources/2026-12-11-pascal-ai-labs-homepage-live.md)). The 2025 release claims coverage of 16,000+ public companies across 27 markets (company claim; [funding release](../../raw/sources/2026-07-20-pascal-ai-labs-funding.md)).

## Delivery & access

Excel add-in, workspace, and "118+ workflows available via MCP & API" (homepage, 2026-12-11). Earlier 2026-07-20 homepage cache also listed Python and TypeScript SDKs and connectors for Bloomberg, SharePoint, Snowflake and CRMs ([earlier homepage](../../raw/sources/2026-07-20-pascal-ai-labs-homepage.md)); the SDK is not on the current page, so SDK delivery is left out of the frontmatter. Deployment on-prem or in the customer's VPC (AWS, Azure, GCP); Kotak runs it in a dedicated VPC ([Analytics India Magazine, 2026-02-09](../../raw/sources/2026-12-11-pascal-ai-labs-kotak-deployment.md)). Pricing is not published ("Book a demo"). Not sold through an aggregator as far as sourced.

## AI readiness

The product is itself an AI layer: MCP connectors and servers, "open to every model" (9+ models and assistants), role-based access, audit log on every action. Whether customer data is used for model training is not stated on the fetched pages; Terms and Privacy Policy not read. `ai_use_terms` stays unverified.

## Traction

- Kotak Mahindra AMC: deployment announced 2026-02-09, described as the largest enterprise deployment to date.
- ICICI Prudential AMC: logo on homepage only.
- Company claims in the 2025-09-15 release: 25+ financial firms across the U.S. and APAC, a $2B PE fund manager, and an unnamed top-three global asset manager. Not independently verified.
- No named hedge fund customer found.
- Efficacy claims ("70% research cycle reduction") are vendor-stated.

## Position

Early-stage vertical AI vendor, seed-funded, competing with enterprise research copilots in [Research & Q&A](../categories/research-qa.md). Customer evidence is concentrated in Indian asset managers; buy-side hedge fund use is unverified.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the 2025-09-15 release (seed-funded, no acquirer found); no ownership change sourced.
- Founding year (2024) comes only from a search summary of aggregator profiles; unverified.
- Security claims: SOC 2 Type II and ISO 27001 are homepage claims; the GDPR badge is labelled "Coming Soon".
- Current homepage differs from the 2026-07-20 cache (SDK and Bloomberg connector no longer listed); treat as unresolved.

## Sources

- [pascal-ai-labs-funding](../../raw/sources/2026-07-20-pascal-ai-labs-funding.md) (retrieved 2026-07-20; imported from the sibling wiki, read)
- [pascal-ai-labs-homepage](../../raw/sources/2026-07-20-pascal-ai-labs-homepage.md) (retrieved 2026-07-20; imported, read)
- [homepage, live](../../raw/sources/2026-12-11-pascal-ai-labs-homepage-live.md) (retrieved 2026-12-11)
- [Kotak deployment](../../raw/sources/2026-12-11-pascal-ai-labs-kotak-deployment.md) (retrieved 2026-12-11)

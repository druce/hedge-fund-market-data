---
name: Daloopa
slug: daloopa
kind: vendor
aka: []
website: https://daloopa.com/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: "2019 (per Crunchbase/LinkedIn via search aggregation, not stated on company page)"
hq: "New York, NY"
funding: "over $100M total reported, Series C $47M (2026-05)"
hf_traction: "Squarepoint Capital (multi-strategy hedge fund) is a Series C investor, 2026-05-28; company claims 185+ hedge funds, mutual funds and banks, no names, 2026-07-28"
asset_classes: [equities]
data_types: [fundamentals, kpis]
delivery: [api, mcp-server, excel-add-in, cloud-share]
history_depth: "14 years (company claim, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 3
rating_note: "Multi-year, 185+ institutions claimed, hedge-fund investor; no named buy-side customers, pricing or terms public."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI-assisted fundamental data service that extracts company financials and KPIs from filings, presentations and transcripts into structured, source-linked datasets for analysts and models. Buyers are hedge funds, mutual funds, banks and PE firms (company description as of 2026-12-11).

## Data & coverage

- Fundamentals and company-specific KPIs for 6,500+ public companies globally, 14 years of history (company claims, [homepage](../../raw/sources/2026-12-11-daloopa-homepage-current.md)).
- Each datapoint links to its original filing, footnote, presentation or transcript. The company claims average accuracy above 99%; unaudited.
- Point-in-time treatment: unverified. Update frequency: unverified.
- Coverage count has risen from 6,000+ (2026-07-20) to 6,500+ (2026-12-11), both company figures.

## Delivery & access

- Products listed as of 2026-12-11: Data Sheets, Excel Add-In, Scout (AI Excel agent), API, MCP, Daloopa Cloud.
- Sold direct. Also on [Snowflake Marketplace](snowflake-marketplace.md) since 2026-11-18, purchasable against committed Snowflake spend ([release](../../raw/sources/2026-12-11-daloopa-snowflake-marketplace.md)). The 2026-05-28 release also mentions Databricks and AWS S3 delivery ([funding](../../raw/sources/2026-07-20-daloopa-funding.md)); no marketplace listing for Databricks was verified.
- Pricing: not public; a Plans page exists but was not retrieved. Free tier: unverified.

## AI readiness

- MCP server and API are listed products; the company says it integrates with ChatGPT, Claude, Perplexity and [Rogo](rogo.md) (2026-05-28 release).
- Licence terms for LLM/agent use, training and RAG: unverified (Terms of Use not retrieved).
- The company describes its output as "hallucination-free"; this is marketing, not a tested claim.

## Traction

- Company claims 185+ of the largest hedge funds, mutual funds and bulge-bracket banks (2026-07-28), up from "160+ financial institutions" (2026-05-28); no names disclosed.
- Squarepoint Capital, a multi-strategy hedge fund, invested in the $47M Series C (2026-05-28, led by Brighton Park Capital). Earlier rounds: Series A $20M (2021), Series B $18M (2024), strategic $13M (2025-07-31); "over $100M" total reported. Funding is recorded, not scored.
- Anthropic, OpenAI, Google, Perplexity and Microsoft are described as AI-company partners/clients.
- Named by Fast Company as a Most Innovative Company in 2026 (company site).

## Position

Narrower than [FactSet](factset.md) or [S&P Capital IQ Pro](sp-capital-iq-pro.md) fundamentals: Daloopa's pitch is deeper line-item and KPI detail per company with source links, aimed at model building and AI workflows. It is an add-on or alternative to a terminal fundamentals feed, not a full reference-data replacement. Rated 3: established multi-year business and a hedge-fund investor, but no named buy-side customers and no public pricing or licence terms.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the sources reviewed (private, venture-funded); no ownership event found.
- Customer counts are company claims with no named funds.
- Founding year 2019 comes from aggregator profiles, not the company page.
- Point-in-time, AI-use licence terms and pricing remain unverified.

## Sources

- [daloopa-about](../../raw/sources/2026-07-20-daloopa-about.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [daloopa-funding](../../raw/sources/2026-07-20-daloopa-funding.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [daloopa-homepage](../../raw/sources/2026-07-20-daloopa-homepage.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [daloopa-traction](../../raw/sources/2026-07-28-daloopa-traction.md) (retrieved 2026-07-28; imported 2026-12-11 from the sibling aisurvey wiki)
- [daloopa-homepage-current](../../raw/sources/2026-12-11-daloopa-homepage-current.md) (retrieved 2026-12-11)
- [daloopa-snowflake-marketplace](../../raw/sources/2026-12-11-daloopa-snowflake-marketplace.md) (retrieved 2026-12-11)

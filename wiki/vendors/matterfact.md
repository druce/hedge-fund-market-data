---
name: Matterfact
slug: matterfact
kind: vendor
aka: []
website: https://www.matterfact.com/
company: null
parent_page: null
categories: [research-qa]
subcategory: public-equity-ai-analysts
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2025 (LinkedIn listing, 2026-07-20)
hq: New York, NY
funding: unverified
hf_traction: Vendor states a top-four hedge fund (unnamed) uses it firm-wide; testimonials from Newbrook Capital, Value Line, Mizuho; company claims, 2026-12-11
asset_classes: [equities]
data_types: [filings, transcripts, expert-calls, alternative-data, ai-research, research-search]
delivery: [web-app, api, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: 'no'
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Real product, vendor-claimed top-4 fund customer unnamed; 2025 start-up with 2-10 staff; no independent press found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI research agent platform for institutional investors, mainly hedge-fund equity research, that combines filings, transcripts, expert calls, podcasts and alternative data into cited research outputs. Per the company site (2026-12-11) it ships 5,000+ sector "skills", 400+ playbooks, an agentic web scraper and prompt-built dashboards, routing across Claude, OpenAI and Gemini models.

## Data & coverage

Licensed sources named on the site: FactSet, S&P Capital IQ, Quartr, MT Newswire and SEC EDGAR; plus web-scraped data, podcast transcripts (vendor claims 120M+ episodes) and customer-supplied warehouse tables, MCP servers and notes. Venue coverage claimed: US, UK, EU and several Asian markets. History depth, latency and point-in-time handling are not stated. See [site](../../raw/sources/2026-12-11-matterfact-site.md).

## Delivery & access

Chat/web app, a REST API for answers and datasets, and MCP: it connects to customer MCP servers, runs managed vendor MCP servers, and offers a podcast MCP server usable from Claude or ChatGPT. It reads and writes Snowflake tables and can send to S3, BigQuery and Databricks. Single-tenant per fund, on AWS, Google Cloud, customer VPC or on-premise. Sold directly; no aggregator listing found.

## AI readiness

The product is itself an AI layer. Stated terms (company site, 2026-12-11): zero data retention by model providers, customer data not used to train other models, SOC 2 Type II (report under NDA), audit trail with citations. Licence terms for the underlying third-party data (FactSet, Capital IQ) are not stated; redistribution is `unverified`.

## Traction

Company claims only: "trusted by one of the world's top 4 hedge funds" (unnamed; the single testimonial is anonymised), and testimonials attributed to Newbrook Capital, Value Line and Mizuho. Founders are described as ex-Millennium quant and ex-Google/DeepMind. LinkedIn lists 2-10 employees, founded 2025 ([homepage](../../raw/sources/2026-07-20-matterfact-homepage.md), [traction](../../raw/sources/2026-07-28-matterfact-traction.md)). A third-party listing quotes "280+ earnings calls analysed, readthroughs in ~3 minutes" ([blog and listing](../../raw/sources/2026-07-20-matterfact-product-blog.md)). The CEO, Ashutosh Agarwal, appears on a podcast on hedge-fund AI use. No independent press or funding information found.

## Position

Young, narrow-focus entrant in the public-equity AI analyst segment of [Research / Q&A](../categories/research-qa.md), competing with larger incumbents that bundle similar capabilities. It depends on licensed content from FactSet and S&P rather than owning data. Rated 2: a real product with credible positioning, but traction is self-claimed and the company is very small.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the site, but no ownership source found; status `independent` is unconfirmed by a filing.
- Customer claims are vendor-stated and anonymised; no fund is named.
- Funding: none found; stays `unverified`.

## Sources

- [matterfact-site](../../raw/sources/2026-12-11-matterfact-site.md) (retrieved 2026-12-11)
- [matterfact-homepage](../../raw/sources/2026-07-20-matterfact-homepage.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [matterfact-product-blog](../../raw/sources/2026-07-20-matterfact-product-blog.md) (retrieved 2026-07-20; imported)
- [matterfact-traction](../../raw/sources/2026-07-28-matterfact-traction.md) (retrieved 2026-07-28; imported)

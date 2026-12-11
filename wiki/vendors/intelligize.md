---
name: Intelligize
slug: intelligize
kind: product
aka: []
website: https://www.intelligize.com
company: RELX
parent_page: relx
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Published by LexisNexis Legal & Professional (part of RELX); Intelligize+ AI is a trademark of RELX Inc. (site footer, 2026-12-11)"
verify_after: null
founded: 2008
hq: New York City, US
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, transcripts, news, research-search]
delivery: [web-app, api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: "restricted: vendor says responses are not used to train third-party models; no licence clause on customer LLM use seen"
available_via: []
direct: "true"
rating: 3
rating_note: RELX/LexisNexis-backed SEC-filings research tool; customers are corporates and law/accounting firms; no buy-side use found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

SEC-filings research and disclosure-analytics platform, sold by LexisNexis to public companies, law firms and accounting firms. It is a compliance and transactional research tool, not a market-data feed. Intelligize has operated since 2008 and is headquartered in New York City ([site and llms.txt](../../raw/sources/2026-12-11-intelligize-site-coverage.md)). The current product is Intelligize+ AI, with a Disclosure Management Suite for drafting and gap analysis ([site](../../raw/sources/2026-12-11-intelligize-site-coverage.md)).

## Data & coverage

Per the vendor's `llms.txt` page (retrieved 2026-12-11; counts are company statements):

- 17.9M+ SEC filings via EDGAR (10-K, 10-Q, 8-K, proxy statements, S-1s and others); the archive start date is not stated.
- 516,000+ SEC comment letters and responses; 28,000+ ESG reports.
- FASB, PCAOB, AICPA and IFRS standards; SEC regulations and staff interpretations; M&A agreements and transactional data; earnings call transcripts; news.

Filters include form type, date filed, industry, market cap and section within a filing; the LexisNexis Canada page also lists SEDAR filings ([LexisNexis pages](../../raw/sources/2026-12-11-intelligize-lexisnexis-releases.md)). Point-in-time handling and update latency are not stated in cached sources.

## Delivery & access

Web SaaS with customer login, plus API access to filings, comment letters, ESG reports and M&A data, with developer documentation (vendor statement, 2026-12-11; [source](../../raw/sources/2026-12-11-intelligize-site-coverage.md)). Pricing is not published; access starts with a trial or demo request. Not shown as sold through [Bloomberg](bloomberg.md), [FactSet](factset.md), [LSEG](lseg.md) or [S&P Global](sp-global.md) in any cached source. Parent: [RELX](relx.md). Category: [SEC Filings, Ownership & Regulatory Data](../categories/sec-filings-ownership.md).

## AI readiness

Intelligize+ AI is itself an AI layer: Protege conversational research, multi-turn, trend and peer benchmarking across up to 20 filings at once, results tied to source filings, export to PDF/Word (release dated 2026-03-30). The 2024-07-15 release says it uses privately hosted generative AI with retrieval-augmented generation, and customer data is "never shared with third parties" ([releases](../../raw/sources/2026-12-11-intelligize-lexisnexis-releases.md)). The vendor says responses are not used to train third-party models; the licence terms themselves sit on LexisNexis pages and were not read, so rules on feeding Intelligize content to a fund's own LLM are unverified. No MCP server is mentioned.

## Traction

Company claims (site, retrieved 2026-12-11): "nearly 60% of the Fortune 500, 87% of the Am Law 100 and 100% of the Big Four accounting firms". Named users include Starbucks, IBM, Microsoft, Verizon and Walmart (2024-07 release), and case studies with Mayer Brown, Cohen & Company and others. No hedge fund or asset manager is named in any source found; a Fortune 500 banking-company testimonial is unnamed.

## Position

A well-resourced, long-running SEC-research product with a corporate and legal customer base. For a hedge fund it overlaps with EDGAR full-text search and with the filings content in [AlphaSense](alphasense.md) and [FactSet](factset.md), but is aimed at disclosure drafting and deal precedent rather than investment research. Rating reflects scale and RELX backing against the absence of buy-side evidence.

## Flags

- Ownership: sources show LexisNexis publishing the product and a RELX Inc. trademark footer, but no cached page says in so many words that RELX owns Intelligize; `status: subsidiary` rests on that. Seed sheet said "Product of RELX / LexisNexis (LSE: REL)": consistent, not independently confirmed.
- `hf_traction` is unverified: no buy-side customer found.
- LexisNexis terms of service (licence, redistribution, AI use) not read; `redistribution` unverified.
- The home page and 2024 release name different customer mixes; both are company claims.

## Sources

- [Intelligize site and llms.txt](../../raw/sources/2026-12-11-intelligize-site-coverage.md) (retrieved 2026-12-11)
- [LexisNexis releases and product page](../../raw/sources/2026-12-11-intelligize-lexisnexis-releases.md) (retrieved 2026-12-11)

---
name: Calcbench
slug: calcbench
kind: vendor
aka: []
website: https://www.calcbench.com
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: "2011 (company homepage, 2026-12-11)"
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [fundamentals, filings]
delivery: [api, excel-add-in, web-app, python-sdk]
history_depth: "XBRL era; 19,000+ entities back to 2009 per a third-party summary (unsourced here); WRDS footnote products start 2002-2007 (2026-12-11)"
latency: [unverified]
point_in_time: partial
pricing_model: [subscription]
free_tier: "2-week free Premium trial; free personal use for CFA charterholders (2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Multi-year (2011) SEC-filing data platform with Excel/API/WRDS distribution; no named buy-side customers or public pricing."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Platform that turns SEC XBRL filings and earnings releases into standardized, as-reported financial data and searchable disclosures for analysts and quants. The company says it is used by buy-side and sell-side analysts, quants, auditors, academics and corporate finance staff, with no names given (as of 2026-12-11) ([homepage](../../raw/sources/2026-12-11-calcbench-homepage.md)).

## Data & coverage

- 10-Ks, 10-Qs, proxies and earnings press releases; as-filed statements, line-item detail and footnote/disclosure text by topic. Company counts are not given on the homepage ([homepage](../../raw/sources/2026-12-11-calcbench-homepage.md)).
- The WRDS listing shows 17 North American products by disclosure topic, with start dates from 2002 to 2007 and annual updates; the listing has some implausible end dates ([WRDS listing](../../raw/sources/2026-12-11-calcbench-wrds-listing.md)).
- Point-in-time: the company advertises "point-in-time financial data", and the Python client has a `point_in_time` parameter that its README does not explain ([homepage](../../raw/sources/2026-12-11-calcbench-homepage.md), [client](../../raw/sources/2026-12-11-calcbench-python-api-client.md)). WRDS does not describe restatement handling. Recorded as `partial` pending documentation.

## Delivery & access

- Excel add-in, API and web platform ([homepage](../../raw/sources/2026-12-11-calcbench-homepage.md)); Python client `calcbench-api-client` with username/password authentication.
- "API access is not included in the standard Calcbench subscription"; contact the vendor first ([client](../../raw/sources/2026-12-11-calcbench-python-api-client.md)).
- Also distributed as datasets on WRDS (see [CRSP / WRDS](crsp-wrds.md)); `crsp-wrds` is not listed in `available_via` because the page shows WRDS as an academic channel rather than a confirmed reseller route.
- Pricing is not published. Free two-week Premium trial; free personal use for CFA charterholders via the CFA Institute (2026-12-11). Subscription tiers are implied by the "Premium" and API-add-on language; amounts are unverified.

## AI readiness

No MCP server found. Python SDK and API exist. No licence terms for LLM/agent use, training or RAG are stated in the cached sources: `unverified`.

## Traction

Named customers: unverified. Only unnamed user types are claimed by the company (2026-12-11). Funding: unverified.

## Position

A filings-first, as-reported XBRL tool. Closest peers in the wiki sit in [Fundamentals & Estimates](../categories/fundamentals-estimates.md) and [SEC Filings & Ownership](../categories/sec-filings-ownership.md); compared with [Daloopa](daloopa.md), it is XBRL-derived and tied to filings rather than model-ready KPIs. Free [SEC EDGAR APIs](sec-edgar-apis.md) XBRL APIs cover raw filings; Calcbench adds standardization and footnote search. Buy direct; no aggregator route confirmed.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Not independently sourced: ownership, HQ, founders and funding were only seen in aggregator profiles (Crunchbase, PitchBook), which conflict on HQ (New York vs Cambridge, MA), so they remain `unverified`.
- Third-party claim of 19,000+ entities back to 2009 and ~$6,000/yr Premium pricing came from search snippets and a competitor page; not used as fact.
- No open-items entry in CLAUDE.md names Calcbench.

## Sources

- [Calcbench homepage](../../raw/sources/2026-12-11-calcbench-homepage.md) (retrieved 2026-12-11)
- [Python API client README](../../raw/sources/2026-12-11-calcbench-python-api-client.md) (retrieved 2026-12-11)
- [WRDS listing](../../raw/sources/2026-12-11-calcbench-wrds-listing.md) (retrieved 2026-12-11)

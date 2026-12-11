---
name: Audit Analytics
slug: audit-analytics
kind: vendor
aka: []
website: https://www.auditanalytics.com
company: Ideagen
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: acquired
ownership_note: "Acquired by Ideagen, agreed 2021-10-27 (BusinessCloud); site shows Ideagen ownership as of 2026-12-11. Ideagen taken private by Hg, 2022-07"
verify_after: null
founded: 2000
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, fundamentals, alternative-data]
delivery: [web-app]
history_depth: "from 2000 for audit fees and restatements (vendor product description via search summary)"
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [crsp-wrds]
direct: "true"
rating: 3
rating_note: Long-running audit-disclosure source of record (500+ customers incl. Big 4 firms, Bloomberg, SEC); buy-side use unverified
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Database of audit, accounting-quality and regulatory-disclosure data on public companies, built from SEC and related filings (audit fees, auditor opinions, restatements, PCAOB and critical-audit-matter data). Audit Analytics is a US firm established in 2000; it is now part of Ideagen ([acquisition](../../raw/sources/2026-12-11-audit-analytics-ideagen-acquisition.md), [website](../../raw/sources/2026-12-11-audit-analytics-website.md)). Its stated audiences are accounting firms, academia, corporations, insurers, investment and financial institutions, law firms and regulators.

## Data & coverage

Per the [WRDS listing](../../raw/sources/2026-12-11-audit-analytics-wrds-listing.md) (updated 2026-09-29): Accounting and Oversight (critical audit matters, PCAOB reports, an Accounting Quality Risk Matrix); Audit and Compliance (audit fees, opinions, restatements); Corporate and Legal; ESG and Funds; Other Independent Audits (banks, NAIC-filing insurers, Form ADV filers); plus separate Canada (SEDAR) and Europe products. Coverage is mainly North America. Audit-fee and restatement coverage is reported to start in 2000 (from a search summary of vendor product pages, not opened directly). Point-in-time handling: unverified.

## Delivery & access

Web database subscription with login ([website](../../raw/sources/2026-12-11-audit-analytics-website.md)). The vendor one-sheet reportedly lists online subscription, email notifications, enterprise data feeds and custom research reports (search summary only). Also distributed through WRDS, with quarterly updates, mainly to academic users ([WRDS](../../raw/sources/2026-12-11-audit-analytics-wrds-listing.md)); see [CRSP / WRDS](crsp-wrds.md). Pricing: unverified beyond a subscription model.

## AI readiness

Unverified. No API, MCP or LLM-use terms found in cached sources.

## Traction

Per 2021-10 deal coverage: last reported revenue $10.7m (more than 99% recurring), more than 500 customers including BDO, RSM, PwC, Bloomberg and the SEC ([source](../../raw/sources/2026-12-11-audit-analytics-ideagen-acquisition.md)). Named hedge-fund customers: unverified. The website lists investment and financial institutions as an audience, without names.

## Position

Specialist source of record for audit-fee, restatement and auditor-change data, strong in academic and audit-profession use. It sits alongside [SEC filings and ownership](../categories/sec-filings-ownership.md) products as a derived, structured layer on filings. Rated 3: established and widely used by auditors and academics, but buy-side adoption is not evidenced.

## Flags

- Ownership: Ideagen's purchase was agreed 2021-10-27; completion was expected within days but no primary completion notice was opened. The vendor site now shows Ideagen branding. Price differs by source ($44.9m initial plus $5m earnout vs about $50m; GBP 36m in another report).
- Seed sheet "Acq. by Ideagen (2021-10)": consistent with sources above.
- Audit Analytics also sold CompliancePath to Ideagen (about $12m, 2021-11 per MergerLinks via search summary; unverified).
- Vendor product pages returned 403/404 to the fetcher; delivery and history claims rest on search summaries.

## Sources

- [Ideagen acquisition and ownership](../../raw/sources/2026-12-11-audit-analytics-ideagen-acquisition.md) (retrieved 2026-12-11)
- [Audit Analytics website](../../raw/sources/2026-12-11-audit-analytics-website.md) (retrieved 2026-12-11)
- [WRDS listing](../../raw/sources/2026-12-11-audit-analytics-wrds-listing.md) (retrieved 2026-12-11)

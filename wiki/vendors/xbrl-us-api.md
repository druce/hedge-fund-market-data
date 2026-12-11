---
name: XBRL US API
slug: xbrl-us-api
kind: vendor
aka: []
website: https://xbrl.us/xbrl-reference/xbrl-api/
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: not-for-profit consortium; funding not stated
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, fundamentals]
delivery: [api, python-sdk]
history_depth: "SEC filings since 2009 (15+ years)"
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium]
free_tier: "Free open-source tool and spreadsheet templates; database queries require membership"
redistribution: "Database access granted for private, non-commercial R&D; commercial providers asked to contact XBRL US"
ai_use_terms: "unverified: not addressed in pages read"
available_via: []
direct: "true"
rating: 2
rating_note: Non-profit XBRL consortium database of SEC filings since 2009; membership-gated; no buy-side use found
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Set of API endpoints for querying as-filed XBRL financial data, run by XBRL US, a not-for-profit consortium for the business reporting standard. [Source](../../raw/sources/2026-12-11-xbrl-us-api-access.md) describes it as an open-source tool for "timely, highly granular, structured XBRL data", usable against any XBRL database; the main one is the XBRL US Database of Public Filings.

## Data & coverage

The Database of Public Filings is "a Postgres resource of filings submitted to the SEC since 2009" and, per [the database page](../../raw/sources/2026-12-11-xbrl-us-api-filings-database.md), claims 15+ years of as-reported data from SEC registrants plus utilities reporting to FERC. Content is XBRL instance data, schema and submission metadata such as restatement status. The page says it is "continuously updated directly from the regulator"; no latency figure is sourced. Whether values are point-in-time is not stated.

## Delivery & access

- Endpoint API plus direct SQL access and AWS snapshots for eligible members ([database page](../../raw/sources/2026-12-11-xbrl-us-api-filings-database.md)).
- Free spreadsheet templates and documentation are open to anyone; querying the database is limited to Power User Individual Members and Organizational Members ([access page](../../raw/sources/2026-12-11-xbrl-us-api-access.md)).
- Carried through no aggregator in sources examined. See also [SEC Filings, Ownership & Regulatory Data](../categories/sec-filings-ownership.md).

## AI readiness

Unverified. No MCP server or AI-use terms found in the pages read. Database access is granted for "private, non-commercial research and development".

## Traction

Unverified. No customers named in the pages read.

## Position

A free-to-low-cost, membership-gated route to structured as-filed XBRL data from SEC filings, alongside the SEC's own free APIs. It is a consortium service rather than a commercial data product; the commercial-use boundary is unclear.

## Flags

- Per the seed sheet (2026-12-11): "Non-profit (XBRL US consortium)". Confirmed: XBRL US calls itself a not-for-profit organization.
- Contradiction on the database page: access is listed for Sole Practitioner and Organizational Members, while the grant's Section 2 excludes Sole Practitioners and employees of Organizational Members unless agreed in writing. Commercial-use terms unclear; the full Terms of Use were not read.
- The API reference page is labelled "draft" and dated 2016-09; the access page does not state quotas or response formats.
- A search summary (not cached) said the database updates about every 15 minutes; left unverified.
- pricing_model freemium is the closest vocab value (free tools; database via membership, fees not stated).
- Rating 2: real, long-running source, but no buy-side use evidenced and access is membership-gated.

## Sources

- [XBRL US API access](../../raw/sources/2026-12-11-xbrl-us-api-access.md) (retrieved 2026-12-11)
- [XBRL US filings database](../../raw/sources/2026-12-11-xbrl-us-api-filings-database.md) (retrieved 2026-12-11)

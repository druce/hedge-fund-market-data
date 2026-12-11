---
name: Thinknum
slug: thinknum
kind: vendor
aka: []
website: https://www.thinknum.com/
company: null
parent_page: null
categories: [alternative-data]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2014
hq: "New York, NY (per 2018 press; current HQ unverified)"
funding: "$1M seed 2014; $11.6M Series A led by Green Visor Capital 2019-03 ($12.6M total)"
hf_traction: "Named: Balyasny (webinar speaker only), Consumer Edge Research, Fifth Wall per site 2026; Barclays, Goldman Sachs, BofA Merrill per Finovate 2019-03; 150+ corporate/investment-firm clients per TechCrunch 2018-10"
asset_classes: [equities]
data_types: [alternative-data]
delivery: [api, web-app, python-sdk]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Long-running web-scraped alt-data vendor with named banks and funds, but small scale and no current hedge-fund customer list.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Web-scraped alternative-data platform that turns public web content (job listings, store locations, product and property pricing, car inventory, app and Reddit activity) into structured datasets on company-level activity, sold with query, alert and dashboard tools and an API. Founded 2014; the site describes 450,000+ companies covered (company claim, as of 2026-12-11) ([site and docs](../../raw/sources/2026-12-11-thinknum-site-and-docs.md)).

## Data & coverage

Datasets listed on the site as of 2026-12-11: Store Locations, Job Listings, Product Pricing, Property Pricing, Car Inventory, Facebook App Active Users and a Reddit Mentions dataset (r/WallStreetBets, r/Stocks). A 2018 TechCrunch piece describes data on 400,000+ global companies ([product overview](../../raw/sources/2026-07-20-thinknum-product-overview.md)). History depth and point-in-time handling: unverified (the docs list a Historical API but state no depth).

## Delivery & access

Web platform plus API: Query API (filter, group, sort, file export), Historical API, Company API and Upload API; a Python package; results can load into Google Sheets, Power BI Desktop and Tableau Desktop ([site and docs](../../raw/sources/2026-12-11-thinknum-site-and-docs.md)). Update frequency and latency: unverified. No marketplace listing (Snowflake etc.) found; the site does not mention Snowflake.

## AI readiness

Unverified. No MCP server or AI-use licence terms found; terms are at thinknum.com/tos and were not read. Pricing is not public (demo request only; /pricing returned 404 on 2026-12-11).

## Traction

- 2018-10: about $3M ARR and 150+ corporate and investment-firm clients, 18 employees (TechCrunch, via [funding history](../../raw/sources/2026-07-20-thinknum-funding-history.md)).
- 2019-03: $11.6M Series A led by Green Visor Capital; customers named as Barclays, Goldman Sachs and Bank of America Merrill Lynch ([press](../../raw/sources/2026-12-11-thinknum-series-a-press.md)).
- 2026 site: names Consumer Edge Research, Fifth Wall, First Generation Capital; Balyasny appears only as a webinar speaker's affiliation; Citigroup added datasets to its client portal per a linked article. Site claims 300+ enterprise clients since founding (company claim, undated) ([journey page](../../raw/sources/2026-07-20-thinknum-product-overview.md)).

## Position

An early, independent web-data vendor in [Alternative Data](../categories/alternative-data.md). Operating under its own name in 2026 and cited in vendor roundups, but there is little recent press and no recent named hedge-fund customer list; scale looks small (about 11-50 staff per a LinkedIn snippet, not opened). Rated 3 on that basis.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with sources: no acquisition or ownership change found as of 2026-12-11, but ownership is not stated on the site.
- Current HQ unverified (New York per 2018 press; the journey page states none).
- Balyasny is a webinar-speaker affiliation only, not a confirmed customer.

## Sources

- [thinknum-funding-history](../../raw/sources/2026-07-20-thinknum-funding-history.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki; read)
- [thinknum-product-overview](../../raw/sources/2026-07-20-thinknum-product-overview.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki; read)
- [site and docs](../../raw/sources/2026-12-11-thinknum-site-and-docs.md) (retrieved 2026-12-11)
- [Series A press](../../raw/sources/2026-12-11-thinknum-series-a-press.md) (retrieved 2026-12-11)

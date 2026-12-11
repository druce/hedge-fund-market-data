---
name: Morningstar Sustainalytics
slug: morningstar-sustainalytics
kind: product
aka: [Sustainalytics]
website: https://www.sustainalytics.com
company: Morningstar
parent_page: morningstar
categories: [alternative-data]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Wholly owned by Morningstar, Inc. (Nasdaq: MORN); acquisition completed 2020-07-06 per Morningstar release."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, corporate-bonds, private-markets]
data_types: [ratings, alternative-data]
delivery: [api, flat-files-sftp, web-app]
history_depth: unverified
latency: [periodic]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Established ESG ratings house, $112M FY2025 revenue, 16,000+ companies; asset-owner focus, no hedge funds named."
rating_date: 2026-12-11
seed_refs: [curator-addition-2026-12-11]
last_verified: 2026-12-11
---

## What it is

ESG ratings, research and data provider covering more than 16,000 companies, owned by [Morningstar](morningstar.md). Its flagship ESG Risk Ratings assess exposure to and management of over 20 industry-specific material risks on a five-level scale ([ESG data page](../../raw/sources/2026-12-11-morningstar-sustainalytics-esg-data.md)). Also sells controversies research, country risk ratings, screening, regulatory (EU Taxonomy, SFDR, CSRD) and climate data.

## Data & coverage

Per the vendor, "over 200 indicators and over 1,800 data points" across public equity, fixed income and private sectors (as of 2026-12-11). Product data-point counts include ESG Risk Ratings >3,200 and ESG Data >700 ([API and feeds page](../../raw/sources/2026-12-11-morningstar-sustainalytics-api-data-feeds.md)). The SFDR universe is about 13,000 companies. Point-in-time treatment: unverified. History depth: unverified; the WRDS listing is internally inconsistent (range from 1970, "coverage goes back to December 2018") ([WRDS and acquisition](../../raw/sources/2026-12-11-morningstar-sustainalytics-wrds-and-acquisition.md)).

## Delivery & access

Vendor states availability through "Global Access" (web), datafeeds, API and third-party distribution platforms, without naming platforms. Datafeeds deliver reports on a set frequency to an SFTP folder; the API follows OpenAPI/Swagger. WRDS lists the dataset as updated monthly. Pricing is not published; the 10-K calls the business "mostly subscription" ([10-K business](../../raw/sources/2026-12-11-morningstar-fy2025-10k-business.md)).

## AI readiness

Unverified. No MCP server or LLM-use licence terms found in cached sources.

## Traction

Vendor names asset managers, asset owners and banks as users; hedge funds are not named. Group 10-K customer list also omits hedge funds. FY2025 revenue $112.0M, down on "continued streamlining of the licensed-ratings offering" ([FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md)). The 2020 release calls the ratings "a well-known benchmark among institutional asset managers" (vendor statement). Named hedge-fund customers: unverified.

## Position

A long-established ESG ratings house, Morningstar-owned since 2020, aimed at asset managers, owners and banks for ESG integration, screening and regulatory reporting rather than hedge-fund alpha signals. In this wiki it sits under [Alternative Data](../categories/alternative-data.md) as the nearest fit; it is closer to ratings and reference data. Revenue is shrinking as Morningstar trims licensed ratings. Parent mapping: [Morningstar](morningstar.md).

## Flags

- Bloomberg Terminal and other platform distribution (FactSet, Aladdin, RIMES) appeared only in search snippets (blocked pages), so `available_via` is left empty; verify with a primary source.
- Coverage figures differ across the vendor's own pages (3,200+ ratings per product page vs 16,000+ companies overall; different measures).
- India-based clients excluded from ESG information per vendor footer.
- Terms of Use (redistribution, AI use) not read: unverified.
- Founding year and HQ not established from cached sources.

## Sources

- [ESG data page](../../raw/sources/2026-12-11-morningstar-sustainalytics-esg-data.md) (retrieved 2026-12-11)
- [API and data feeds](../../raw/sources/2026-12-11-morningstar-sustainalytics-api-data-feeds.md) (retrieved 2026-12-11)
- [WRDS listing and 2020 acquisition release](../../raw/sources/2026-12-11-morningstar-sustainalytics-wrds-and-acquisition.md) (retrieved 2026-12-11)
- [Morningstar FY2025 10-K business](../../raw/sources/2026-12-11-morningstar-fy2025-10k-business.md) (retrieved 2026-12-11)
- [Morningstar FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md) (retrieved 2026-12-11)

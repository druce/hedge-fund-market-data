---
name: MSCI ESG Ratings
slug: msci-esg-ratings
kind: product
aka: []
website: https://www.msci.com/data-and-analytics/sustainability-solutions/esg-ratings
company: MSCI
parent_page: msci
categories: [alternative-data]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product line of MSCI Inc. (NYSE: MSCI); sits in the Sustainability and Climate segment, 11.3% of FY2025 revenue per the 10-K"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "No named hedge-fund customers found; MSCI lists pension funds, sovereign wealth funds, endowments and asset managers as investor types (MSCI page, 2026-12-11)"
asset_classes: [equities, corporate-bonds]
data_types: [ratings]
delivery: [unverified]
history_depth: "Time series since 2007; 18 years developed markets, 12 years emerging markets as of 2024-12-31 (MSCI)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Category-standard ESG rating from listed MSCI, 17,000+ issuers; no named hedge-fund users found, ESG is secondary for HF front office."
rating_date: 2026-12-11
seed_refs: [curator-addition-2026-12-11]
last_verified: 2026-12-11
---

## What it is

Issuer-level ESG rating and scores product that rates companies AAA to CCC on industry-specific sustainability risks, sold by [MSCI](msci.md) as part of its Sustainability and Climate line. MSCI says it covers more than 17,000 issuers and 999,000 securities as of 2024-06-30 ([product page](../../raw/sources/2026-12-11-msci-esg-ratings-product-page.md)). It has no register row of its own in the seed; it was added by the curator after parent-page research.

## Data & coverage

- Rating: industry-relative letter scale AAA to CCC; scores and underlying key-issue data exist but their field list is unverified in cached sources.
- Coverage: 17,000+ issuers, 999,000 securities (MSCI, as of 2024-06-30). Equity and corporate-debt securities are implied by "securities" but the asset-class split is not stated; `asset_classes` is set conservatively.
- History: MSCI cites time series since 2007, 18 years in developed and 12 in emerging markets at 2024-12-31. Whether history is point-in-time (as originally published) is unverified.
- Update frequency: WRDS lists the dataset as monthly ([WRDS listing](../../raw/sources/2026-12-11-msci-esg-ratings-wrds-listing.md)); MSCI's own refresh cadence is unverified.

## Delivery & access

- Sold direct by MSCI (client-service contract; channel detail unverified).
- [FactSet](factset.md) announced carriage of MSCI ESG ratings and research on 2012-10-25 ([Waters](../../raw/sources/2026-12-11-msci-esg-ratings-factset-waterstechnology.md)); current 2026 carriage is unverified.
- A Bloomberg Terminal offering (October 2020 per a search snippet) could not be opened (HTTP 403), so [Bloomberg](bloomberg.md) is not listed in `available_via`.
- WRDS (academic) carries the dataset monthly ([crsp-wrds](crsp-wrds.md) is the page for that channel; not listed as `available_via` because it is an academic channel for this product).
- Snowflake: MSCI cites Snowflake delivery at group level; the ESG Ratings dataset on [Snowflake Marketplace](snowflake-marketplace.md) is unverified.

## AI readiness

Unverified. No licence text on LLM, RAG or agent use was found. The parent page notes a Private Assets MCP, which is not tied to ESG Ratings.

## Traction

MSCI names pension funds, sovereign wealth funds, endowments and asset managers as users; no named clients and no hedge fund named (product page, 2026-12-11). MSCI publishes a hedge-fund ESG toolkit (PDF unreadable to the fetcher, so content unverified). Sustainability and Climate was 11.3% of MSCI FY2025 revenue (10-K, see [MSCI](msci.md)).

## Position

Large-vendor ESG rating, usually compared with Sustainalytics (Morningstar) and S&P ESG scores. Buy-side use is mainly asset managers and asset owners for screening, benchmarks and regulatory reporting; for a hedge-fund front office it is a secondary dataset. Independent and MSCI-authored research on whether ratings add alpha is mixed (search results, not cached).

## Flags

- Ownership confirmed at group level by the MSCI 10-K segment description ([MSCI parent sources](msci.md)); no separate legal entity named here.
- FactSet carriage source is 2012; Bloomberg carriage (2020 per snippet) unsourced; both need a current check.
- Pricing, licence terms, point-in-time status and Snowflake listing: unverified.
- Category fit: primary category `alternative-data` is the curator's assignment; ESG ratings could equally sit with ratings or research content.

## Sources

- [MSCI ESG Ratings product page](../../raw/sources/2026-12-11-msci-esg-ratings-product-page.md) (retrieved 2026-12-11)
- [WRDS listing](../../raw/sources/2026-12-11-msci-esg-ratings-wrds-listing.md) (retrieved 2026-12-11)
- [FactSet integration, Waters 2012](../../raw/sources/2026-12-11-msci-esg-ratings-factset-waterstechnology.md) (retrieved 2026-12-11)
- [MSCI FY2025 10-K business section](../../raw/sources/2026-12-11-msci-form-10k-fy2025-business.md) (retrieved 2026-12-11)

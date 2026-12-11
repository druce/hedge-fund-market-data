---
name: Bloomberg PORT
slug: bloomberg-port
kind: product
aka: []
website: https://www.bloomberg.com/professional/products/bloomberg-terminal/
company: Bloomberg L.P.
parent_page: bloomberg
categories: [risk-factor-models]
subcategory: null
listed: true
status: subsidiary
ownership_note: Product of Bloomberg L.P. (private; see parent page).
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Bloomberg says PORT Enterprise has 750+ clients, used by large asset managers and asset owners (company claim, 2025-09-23); hedge funds named as target users of AI Portfolio Commentary, no named fund"
asset_classes: [unverified]
data_types: [risk-factors]
delivery: [terminal-desktop, cloud-share]
history_depth: unverified
latency: [periodic]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 4
rating_note: Bloomberg-scale buy-side risk product, 750+ clients (company claim, 2025-09); no named hedge-fund users found, so 4 not 5.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Portfolio and risk analytics product from Bloomberg that "unifies positions, risk and performance in one place," listed under the Terminal product menu; PORT Enterprise is the enterprise version ([product page](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md)). It is a Bloomberg product (see [Bloomberg](bloomberg.md)) and is not sold by any other vendor.

## Data & coverage

Risk and return attribution, using Bloomberg's Multi-Asset Class Hybrid Performance Attribution (MAC HPA) model per the 2025-09-23 release; AI Portfolio Commentary covers fixed income and equity portfolios ([AI commentary](../../raw/sources/2026-12-11-bloomberg-port-ai-commentary.md)). Full list of risk models, asset-class coverage and history depth: unverified. Seed sheet filed it under [Risk & Factor Models](../categories/risk-factor-models.md); it is more a portfolio analytics layer than a factor-model vendor.

## Delivery & access

- Terminal: listed under the Terminal product menu; the Bloomberg page gives only "Contact Us"/demo, no pricing.
- Snowflake: since 2024-12-04, PORT Enterprise clients can receive portfolio analytics data in Snowflake through Data License Plus (DL+), as scheduled overnight reporting, and combine it with Bloomberg pricing, reference and ESG data. Offered to mutual PORT Enterprise and Snowflake clients ([Snowflake release](../../raw/sources/2026-12-11-bloomberg-port-snowflake-release.md)). This is client-account delivery, not a Snowflake Marketplace listing, so `available_via` stays empty.
- Via the [Bloomberg](bloomberg.md) bundle only; standalone terms not shown. Pricing: unverified.

## AI readiness

Bloomberg launched AI Portfolio Commentary in PORT Enterprise on 2025-09-23: it drafts return explanations from attribution data combined with Bloomberg News coverage and company-level data. Licence terms for feeding PORT outputs to external models: unverified.

## Traction

Bloomberg claims more than 600 PORT Enterprise clients (2024-12-04) and more than 750 (2025-09-23); both are company claims and the base is not broken out by buyer type. The 2025 release says it is used by "some of the largest asset managers and asset owners." WatersTechnology lists hedge funds among target users of the AI commentary but names no fund. A secondary search summary of a 2020 Union Investment release says PORT/PORT Enterprise are used by 93 of the top 100 asset managers (release not opened; unverified).

## Position

Bloomberg's buy-side portfolio, risk and attribution product, reached through the Terminal relationship and Data License Plus. Competes with the risk and attribution tools of the [Risk & Factor Models](../categories/risk-factor-models.md) category, with the advantage of sitting on Bloomberg's own pricing and reference data.

## Flags

- Ownership: PORT is presented by Bloomberg as its own product; Bloomberg is private ([ownership & scale](../../raw/sources/2026-12-11-bloomberg-ownership-scale.md)). Curator parent map consistent.
- Client counts differ by date (600+ in 2024-12, 750+ in 2025-09); both company claims. bloomberg.com release pages returned HTTP 403; the 2025 release was read via a syndicated copy.
- Per the seed sheet: "Product of Bloomberg L.P. (private)". Confirmed only via Bloomberg's own pages.
- Seed website points to the Terminal page, not a PORT page.

## Sources

- [PORT page and enterprise catalog](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md) (retrieved 2026-12-11)
- [PORT Enterprise to Snowflake via DL+](../../raw/sources/2026-12-11-bloomberg-port-snowflake-release.md) (retrieved 2026-12-11)
- [AI Portfolio Commentary](../../raw/sources/2026-12-11-bloomberg-port-ai-commentary.md) (retrieved 2026-12-11)
- [Bloomberg ownership & scale](../../raw/sources/2026-12-11-bloomberg-ownership-scale.md) (retrieved 2026-12-11)

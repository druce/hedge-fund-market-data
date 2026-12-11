---
name: Moody's EDF-X
slug: moodys-edf-x
kind: product
aka: []
website: https://www.moodys.com/
company: Moody's
parent_page: moodys
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of Moody's Analytics, part of Moody's Corporation (NYSE: MCO); brochure (c) Moody's Analytics, Inc."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, corporate-bonds]
data_types: [credit-intelligence, entity-data]
delivery: [web-app, api, cloud-share]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 3
rating_note: "Moody's Analytics PD platform with web app, API and Snowflake listing; no named buy-side users found, brochure is 2022."
rating_date: 2026-12-11
seed_refs: [curator-addition-2026-12-11]
last_verified: 2026-12-11
---

## What it is

Probability-of-default platform from Moody's Analytics that pre-calculates default measures (Expected Default Frequency, EDF) for public and private companies worldwide, rated and unrated. The brochure states that "EDF is Expected Default Frequency. EDF-X is the platform name" ([brochure](../../raw/sources/2026-12-11-moodys-edf-x-brochure.md), 2022). It is a product of [Moody's](moodys.md); the parent page lists it as a line without a wiki page until now.

## Data & coverage

- Brochure figures (2022 vintage, company claims): 425M+ entities scored, 200+ countries and territories, 480M+ financial statements, built on Orbis company data plus Moody's PD models.
- The platform "selects the best probability of default (PD) model" depending on the data available: Orbis data, trade payment data, or user-provided financials, with market-condition, credit-cycle or scenario adjustments.
- Historical trends and comparables for 300,000+ peer groups (brochure, 2022).
- The Snowflake partner page describes a separate dataset, "Moody's EDF-X", as daily Expected Default Frequency for public companies worldwide ([Snowflake page](../../raw/sources/2026-12-11-moodys-ratings-data-snowflake-rds.md), 2026-12-11). Whether it is the full platform content or the public-company subset is not stated.
- Asset-class tags reflect equity-linked company PDs and corporate credit; the sources do not list asset classes explicitly.

## Delivery & access

- Web platform and API (brochure, 2022); "trade credit limits" listed as API-only.
- Listed on [Snowflake Marketplace](snowflake-marketplace.md) as a daily-updated dataset (Moody's partner page, 2026-12-11). Moody's states zero-copy sharing is available through Moody's or Snowflake Marketplace (press release, 2026-11-24, cited on the [parent page](moodys.md)).
- Sold by Moody's Analytics sales offices; no pricing on the cached pages.
- Update frequency, history depth and point-in-time handling for the platform: unverified.

## AI readiness

Unverified. Moody's says it offers MCP connectors for AI agents (group press release, 2026-11-24, see the parent page), but which products they cover is not stated, and no AI-use licence terms for EDF-X were found.

## Traction

Brochure audience: lenders, corporates and financial institutions (2022). No named hedge-fund or asset-manager customers found in the cached sources. `hf_traction` stays unverified.

## Position

A credit-risk and counterparty-monitoring product aimed mainly at lenders and risk teams; the brochure also names "bonds & equities for investment strategy execution" as a use case. For a fund it is an alternative to building private-company PDs in-house, and complements ratings in [Moody's ratings data](moodys-ratings-data.md). Peer comparison with other PD vendors is not sourced here.

## Flags

- The only product document is a 2022 brochure; coverage counts are company claims and likely out of date.
- The Snowflake listing describes EDF-X as public-company EDF, while the brochure covers public and private firms: scope of each channel unverified.
- Vendor blocked or returned 404 for the product page and government-marketplace listings; search-snippet claims (SLA, private credit model via API) were not cached and are not used.

## Sources

- [EDF-X brochure](../../raw/sources/2026-12-11-moodys-edf-x-brochure.md) (retrieved 2026-12-11)
- [Moody's Snowflake partner page](../../raw/sources/2026-12-11-moodys-ratings-data-snowflake-rds.md) (retrieved 2026-12-11)

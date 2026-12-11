---
name: Moody's
slug: moodys
kind: parent
aka: []
website: https://www.moodys.com/
company: null
parent_page: null
categories: [cds-loans-ratings, reference-data]
subcategory: null
listed: false
status: public
ownership_note: "Moody's Corporation, listed on the NYSE (ticker MCO), per its FY2025 earnings release (2026-02-18)"
verify_after: null
founded: unverified
hq: "New York, NY, US"
funding: "public company (NYSE: MCO)"
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [ratings, entity-data, reference-data]
delivery: [cloud-share, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 5
rating_note: "NYSE-listed, $7.7B FY2025 revenue; ratings are a source of record, but no named hedge-fund buyers of its data products found."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed credit-ratings and risk-data group that owns Moody's Investors Service (ratings) and Moody's Analytics (data, analytics and software), sold to banks, insurers, corporates and asset managers. This page maps its two products with wiki pages, [Moody's ratings data](moodys-ratings-data.md) and [Moody's Orbis](moodys-orbis.md), to the categories they serve. Moody's Corporation trades on the NYSE as MCO and reported FY2025 revenue of $7.7 billion: $4.1 billion from MIS and $3.6 billion from MA, with about 16,000 employees in more than 40 countries ([FY2025 earnings release](../../raw/sources/2026-12-11-moodys-group-q4-2025-earnings-release.md), 2026-02-18). Headquarters: 7 World Trade Center, New York ([IR page](../../raw/sources/2026-12-11-moodys-group-ir-homepage.md)).

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Moody's ratings data](moodys-ratings-data.md) | [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md) | Moody's Ratings credit ratings as datasets: more than 10,500 organizations and 290,500 instruments, plus US public finance, updated daily (Snowflake partner page, 2026-12-11) | Yes: licensed by Moody's and shared via [Snowflake Marketplace](snowflake-marketplace.md); also redistributed by vendors, per 2013-14 trade press |
| [Moody's Orbis](moodys-orbis.md) | [Reference Data, Corporate Actions & Entities](../categories/reference-data.md) | Private and listed company, ownership and hierarchy data, 650M+ entities per Moody's, from Bureau van Dijk (acquisition completed 2017-08-10) | Yes: demo-request sale by Moody's, also on Snowflake Marketplace |
| [Moody's EDF-X](moodys-edf-x.md) | [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md) | Probability-of-default platform from Moody's Analytics that pre-calculates default measures (Expected Default Frequency, EDF) for public and private companies worldwide, rated and unrated (see product page). | true |

- Other Moody's lines seen on the cached pages but without wiki pages: Economic Forecast Data (EDF-X now has its own page, 2026-12-11) (named on the Snowflake partner page). They are not researched here.
- The group says it already offers MCP connectors for AI agents, including through Snowflake (press release, 2026-11-24). Which products they cover is not stated.
- Third-party content redistributed: Orbis draws on 145+ data providers and includes Bitsight cyber ratings, per the Orbis product page. Moody's does not state this as a resale arrangement, so no bundled third-party dataset is recorded.

## Data & coverage

The two product pages carry the detail. Group-wide, MIS produces the ratings and MA produces the data and analytics products; the split of MA revenue by line is not in the cached sources. Coverage figures for each product are on its own page.

## Delivery & access

Across the two products, the cached sources show Snowflake zero-copy sharing through [Snowflake Marketplace](snowflake-marketplace.md), MCP connectors (group claim), and for Orbis a web app, APIs, bulk feed and Office add-ins. See each product page for the specifics.

## AI readiness

Moody's said on 2026-11-24 that it offers MCP connectors giving AI agents access to its data, also via Snowflake ([source](../../raw/sources/2026-12-11-moodys-ratings-data-connected-intelligence-pr.md)). Licence terms for AI and LLM use are unverified for both products.

## Traction

Listed company with 2025 record revenue of $7.7 billion, up 9% (earnings release, 2026-02-18). Named hedge-fund or asset-manager buyers of its data products: unverified. `hf_traction` stays unverified.

## Position

Moody's is one of the standard credit-rating agencies, and Orbis is a widely used private-company reference source, so a fund often meets its content through other vendors' feeds or terminals rather than directly. For a fund, the relevant direct routes are Snowflake-native ratings and entity data. Peer comparison with S&P Global and Fitch is not sourced here.

## Flags

- `listed: false` as a conglomerate parent; the listing is of Moody's Corporation, not a product.
- Earnings release mentions a divestiture of MA's Learning Solutions business; close status and relevance to the data products were not sourced (not in scope here).
- Founding year not stated in the cached sources: `unverified`.
- Revenue by MA product line not found, so how much of MA's $3.6 billion is ratings or entity data is unknown.

## Sources

- [FY2025 earnings release, 2026-02-18](../../raw/sources/2026-12-11-moodys-group-q4-2025-earnings-release.md) (retrieved 2026-12-11)
- [Moody's IR homepage](../../raw/sources/2026-12-11-moodys-group-ir-homepage.md) (retrieved 2026-12-11)
- [Press release on Snowflake and MCP, 2026-11-24](../../raw/sources/2026-12-11-moodys-ratings-data-connected-intelligence-pr.md) (retrieved 2026-12-11)
- [Orbis product page](../../raw/sources/2026-12-11-moodys-orbis-product-page.md) (retrieved 2026-12-11)

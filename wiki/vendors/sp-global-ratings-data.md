---
name: S&P Global Ratings data
slug: sp-global-ratings-data
kind: product
aka: [S&P Global Ratings data (RatingsDirect / Xpressfeed)]
website: https://www.spglobal.com/ratings/en/
company: S&P Global
parent_page: sp-global
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Ratings produced by S&P Global Ratings, distributed as RatingsXpress by S&P Global Market Intelligence; parent S&P Global Inc. (NYSE: SPGI), per 8-K filed 2026-02-10."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [corporate-bonds, munis, structured-credit, loans]
data_types: [ratings]
delivery: [api, flat-files-sftp, cloud-share, mcp-server]
history_depth: "Packages with history back to 1922 (2012 release, S&P company claim)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: S&P is a major rating agency and ratings are source of record; no named buy-side users of this feed found
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Credit-ratings dataset covering issuer- and security-level ratings from S&P Global Ratings, sold as RatingsXpress by S&P Global Market Intelligence.

The ratings themselves are S&P Global Ratings' opinions; the data product is distributed through the Market Intelligence side of [S&P Global](sp-global.md). The seed label also names "RatingsDirect" (S&P's ratings-research platform); no cached source covers RatingsDirect, so this page covers the data feed only (see Flags).

## Data & coverage

- Per the 2026-09-28 release: nearly 1 million issuer- and security-level credit ratings, plus outlooks, CreditWatch status and ratings actions ([AI Data Portal release](../../raw/sources/2026-12-11-sp-global-ratings-data-ai-data-portal.md)).
- History: the 2012 Xpressfeed release describes packages (Global Issuers, Structured Finance, Public Finance) with "historical data back to 1922"; this is an old company claim ([Xpressfeed release](../../raw/sources/2026-12-11-sp-global-ratings-data-xpressfeed-release.md)).
- Marketplace excerpts: entity- and security-level data in one schema; Credit Grade Indicator added 2026-03-06; a Consolidated Agency Ratings solution exists for clients licensed with two or more agencies ([listing excerpts](../../raw/sources/2026-12-11-sp-global-ratings-data-marketplace-and-parent.md)).
- Point-in-time behaviour: unverified (history is described, but no source says ratings are as-of dated).

## Delivery & access

- Xpressfeed: zipped packages posted to FTP; the Xpressfeed Loader loads them into a relational database; ratings "near real time, daily and monthly" (2012 release).
- S&P Global Marketplace listing (excerpts, 2026-12-11): channels API, Cloud, Feed; platforms include API, API Drive, S&P Capital IQ Workbench, Snowflake, XpressAPI, Xpressfeed.
- [Snowflake Marketplace](snowflake-marketplace.md): RatingsXpress Credit Ratings is named among S&P datasets there in a 2025-11-18 release.
- Sold directly by S&P Global; pricing is not published (unverified).

## AI readiness

Since 2026-09-28 the data is available through the S&P Global AI Data Portal for any MCP-enabled AI application. Deterministic Retrieval (structured API queries) was available at the release date; Adaptive Retrieval (natural language across datasets) was due "in the coming weeks". The release states no licence terms for AI or LLM use, so `ai_use_terms` stays unverified.

## Traction

No named hedge-fund or asset-manager customers found. S&P's 2024 case studies describe a tech feed provider, a fintech provider and a US wealth manager, all unnamed. Scale evidence is at parent level: S&P Global Ratings revenue was $4,724 million of $15,336 million total in FY2025 (8-K, 2026-02-10).

## Position

S&P Global Ratings is one of the major rating agencies, so its ratings are a reference input for credit mandates, index eligibility and risk limits; the feed is the licensed way to load them. Peers in this category: [Moody's ratings data](moodys-ratings-data.md) and [Fitch Solutions ratings data](fitch-solutions-ratings-data.md). The product competes with ratings shown inside terminals; the cached sources do not compare them. Rated 4 rather than 5 because no buy-side use of this feed specifically was found.

## Flags

- Ownership: S&P Global parentage confirmed by the 8-K cached in the marketplace-and-parent source; ratings and the data product sit in different S&P segments (Ratings vs Market Intelligence).
- Seed label "RatingsDirect": not sourced; RatingsDirect is not covered here. Whether it belongs on this page or a separate one is for the curator.
- Marketplace and product-snapshot details are known from search excerpts only (pages returned 403 or title only).
- Pricing, point-in-time handling, redistribution and AI-use terms: unverified.
- Source of record for the Open item "Several S&P Global product URLs unverified": the RatingsXpress product URL is `spglobal.com/market-intelligence/en/solutions/products/ratingsxpress`; the CSV URL (`/ratings/en/`) is the Ratings division site. Left unchanged for the main session.

## Sources

- [Xpressfeed ratings release, 2012](../../raw/sources/2026-12-11-sp-global-ratings-data-xpressfeed-release.md) (retrieved 2026-12-11)
- [AI Data Portal and Snowflake releases](../../raw/sources/2026-12-11-sp-global-ratings-data-ai-data-portal.md) (retrieved 2026-12-11)
- [Marketplace listing excerpts and S&P Global 8-K](../../raw/sources/2026-12-11-sp-global-ratings-data-marketplace-and-parent.md) (retrieved 2026-12-11)

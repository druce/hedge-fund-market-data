---
name: Morningstar
slug: morningstar
kind: parent
aka: []
website: https://www.morningstar.com
company: null
parent_page: null
categories: [terminals-platforms, index-constituents]
subcategory: null
listed: false
status: public
ownership_note: "Morningstar, Inc., listed on Nasdaq (MORN), HQ Chicago (FY2025 results release, 2026-12-11)."
verify_after: null
founded: unverified
hq: "Chicago, US"
funding: unverified
hf_traction: unverified
asset_classes: [funds-etfs, equities, multi-asset]
data_types: [fund-flows, index-data, ownership-holdings, ratings, ai-research]
delivery: [api, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [per-seat, enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "FY2025 revenue $2.45B, Nasdaq-listed; fund/ETF data standard and CRSP owner, but asset-manager rather than hedge-fund core; no funds named."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed investment-research and data company whose fund, ETF and manager analytics, indexes, credit ratings, private-market data and ESG ratings are sold to asset managers, allocators and advisors. This page maps the group's products to the wiki's categories; it is a parent page, not a listed vendor.

As of 2026-12-11 Morningstar, Inc. trades on Nasdaq as MORN, is headquartered in Chicago, and reported FY2025 revenue of $2,445.5 million ([FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md)).

## Products & bundle

Segments per the FY2025 10-K and results release ([10-K business](../../raw/sources/2026-12-11-morningstar-fy2025-10k-business.md)). FY2025 revenue in brackets.

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Morningstar Direct](morningstar-direct.md) | [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md) | Fund, ETF and manager research and analytics application, built on Morningstar's securities database and third-party data; the lead product of the Direct Platform segment [$830.6M]. Direct AI (agents) launched 2026-10-07. | true: licensed by Morningstar |
| Morningstar Data (Direct Platform segment) | Not a separate wiki page | Licensed data feeds, APIs and AI integrations for product development, investor communications and research (10-K). | true: licensed by Morningstar |
| [CRSP / WRDS](crsp-wrds.md) (CRSP part) | [Fundamentals & Estimates](../categories/fundamentals-estimates.md) | Historical US stock data and CRSP indexes; Morningstar completed the acquisition from the University of Chicago on 2026-02-02 ([acquisition](../../raw/sources/2026-12-11-crsp-wrds-morningstar-acquisition.md)). The WRDS distribution platform is run by Wharton, not Morningstar. | true (CRSP), WRDS via Wharton |
| [Morningstar Indexes](morningstar-indexes.md) | [Index Constituent Licensing](../categories/index-constituents.md) | Indexes licensed for product creation and data licensing; $252.3B of asset value linked to them at 2025-12-31 [$87.7M, within Corporate and All Other]. | true |
| [PitchBook](pitchbook.md) | [Due Diligence & Data-Room Agents](../categories/due-diligence-data-room.md) | Private-market data and insights plus public equity research; priced mainly per licensed user, direct data products by volume and specification [$671.8M]. | true |
| [Morningstar DBRS](morningstar-dbrs.md) | [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md) | Credit ratings, with revenue from issuer fees and surveillance, plus research and data feeds [$354.4M]. | true |
| [Morningstar Sustainalytics](morningstar-sustainalytics.md) | [Alternative Data](../categories/alternative-data.md) | ESG data, research and ratings for institutional investors, mostly subscription [$112.0M; fell on streamlining of licensed ratings]. | true |
| Morningstar Wealth, Retirement, Advisor Workstation | Out of scope (advisor and plan-sponsor tools) | Investment management, model portfolios and retirement services; not front-office data. | n/a |

Third-party content: the 10-K says products draw on licensed third-party providers, internal development and public sources such as regulatory filings, without naming providers. Specific redistributed datasets: unverified. Yahoo Finance names Morningstar as one of its underlying data providers ([Yahoo Finance](yahoo-finance.md)).

## Data & coverage

Per the 10-K, coverage runs across funds, ETFs and managers (Direct), indexes, credit ratings, private markets and ESG. The university-library listing for Direct names open-end and closed-end funds, ETFs, money market funds, offshore funds, hedge funds, stocks, ownership and market indexes (see the [Morningstar Direct](morningstar-direct.md) page). History depth and point-in-time treatment at group level: unverified.

## Delivery & access

Morningstar Data is licensed as data feeds and APIs (10-K). Direct is a desktop-style application with a browser-based Direct AI interface. Not shown as carried by [Bloomberg](bloomberg.md) or [FactSet](factset.md) in cached sources. The 10-K says products are licensed "generally for a fee, using our standard agreement forms"; prices are not published in cached sources.

## AI readiness

The 10-K states a goal to "Make Morningstar AI-native", with AI offerings combining internally developed and third-party models. Morningstar Direct AI (2026-10-07) adds agents; Morningstar research is also reachable inside Claude, Microsoft Copilot and ChatGPT per press coverage ([Direct AI launch](../../raw/sources/2026-12-11-morningstar-direct-ai-launch.md)). Licence terms for LLM use, training and RAG: unverified.

## Traction

Group scale: FY2025 revenue $2,445.5M, up 7.5%; Direct Platform $830.6M, up 5.4%; about $378B assets under management and advisement at 2025-12-31 ([FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md)). The 10-K customer list names asset managers and advisors and does not mention hedge funds. Named hedge-fund customers: unverified.

## Position

A scaled, listed group that is the category reference for fund and ETF data and, since 2026-02-02, owns CRSP's index and historical-data franchise. It is closer to an asset-manager and allocator vendor than a hedge-fund one: strong for fund selection, manager due diligence and private-market data (PitchBook), thinner for trading-desk workflows. It competes with the fund and index units of [FactSet](factset.md) and [Bloomberg](bloomberg.md) rather than replacing a terminal.

## Flags

- CRSP to Morningstar (CLAUDE.md open item): resolved. Announced 2025-09-23 at $375M, completed 2026-02-02 at $365M subject to adjustments, per Morningstar releases ([acquisition](../../raw/sources/2026-12-11-crsp-wrds-morningstar-acquisition.md)). The seed sheet's "~$375M" is the announced price.
- Hedge-fund traction unverified: rating rests on group scale and category standing, not named funds.
- 10-K was read through a summarising fetch of roughly the first 100,000 characters; segment details outside that are unread.
- PitchBook, Morningstar DBRS, Morningstar Sustainalytics and Morningstar Indexes got pages on 2026-12-11 (curator addition); see their pages for sourcing.

## Sources

- [FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md) (retrieved 2026-12-11)
- [FY2025 10-K business](../../raw/sources/2026-12-11-morningstar-fy2025-10k-business.md) (retrieved 2026-12-11)
- [CRSP acquisition](../../raw/sources/2026-12-11-crsp-wrds-morningstar-acquisition.md) (retrieved 2026-12-11, cached for the CRSP page)
- [Direct AI launch](../../raw/sources/2026-12-11-morningstar-direct-ai-launch.md) (retrieved 2026-12-11, cached for the Direct page)

---
name: Moody's ratings data
slug: moodys-ratings-data
kind: product
aka: []
website: https://www.moodys.com/
company: Moody's
parent_page: moodys
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of Moody's Corporation (NYSE: MCO); Moody's Analytics is the distribution arm per 2014 trade press"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [corporate-bonds, govt-bonds, munis, structured-credit]
data_types: [ratings]
delivery: [cloud-share, mcp-server]
history_depth: unverified
latency: [periodic]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: "unverified: terms bar copying, redistribution and storage for reuse without Moody's consent (2024-10); licence tiers not found"
ai_use_terms: "unverified: the Ratings Data terms (2024-10) do not address AI/LLM use"
available_via: [sp-global, snowflake-marketplace]
direct: "true"
rating: 4
rating_note: "Moody's ratings: a source of record, redistributed by LSEG and S&P; direct buy-side licence and fund adoption not evidenced."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Credit-ratings data licence for Moody's Ratings (the former Moody's Investors Service) opinions on corporates, financial institutions, sovereigns, structured finance and US public finance, delivered as datasets rather than research. Buyers are risk, compliance, credit and portfolio teams that need ratings in their own systems; hedge-fund use is not evidenced in the sources found.

## Data & coverage

Per Moody's Snowflake partner page (retrieved 2026-12-11), the Risk Data Suite carries three ratings datasets: organization ratings for more than 10,500 corporate, financial, sovereign and structured-finance issuers; instrument ratings for more than 290,500 instruments; and US public-finance ratings (more than 581,000 at organization, instrument and sale levels). Each includes market identifiers and regulatory attributes. Moody's says the suite "provides daily updates of Moody's Ratings credit ratings and related information" ([source](../../raw/sources/2026-12-11-moodys-ratings-data-snowflake-rds.md)). Adjacent but separate products on the same page: EDF-X probability-of-default (daily) and Economic Forecast Data (monthly). A 2023-11-30 Moody's release adds affiliate-agency ratings feeds (Korea Investors Service, Moody's Local in Latin America, ICRA in India) to the suite; it was seen only in a fetch summary and is not cached. History depth and point-in-time handling: unverified.

## Delivery & access

Moody's offers the data in Snowflake accounts through zero-copy sharing on Snowflake Marketplace ([Snowflake Marketplace](snowflake-marketplace.md)), per its press release of 2026-11-24 ([source](../../raw/sources/2026-12-11-moodys-ratings-data-connected-intelligence-pr.md)). Historically, Moody's Analytics supplied ratings to [S&P Global](sp-global.md)'s Capital IQ XpressFeed through a Ratings Delivery Service updated every five minutes (WatersTechnology, 2014-11-13) and to Morningstar's datafeeds (2013-04-04); both are old and not re-verified. A search snippet says LSEG carries a Moody's ratings feed, but the LSEG page fetched did not mention Moody's, so it is not recorded as a channel. Pricing and free tier: unverified (no public price list found).

## AI readiness

Moody's says it already offers MCP connectors giving AI agents on-demand access to its intelligence, including via Snowflake (press release, 2026-11-24). Whether ratings data is in those connectors is not stated. The Ratings Data terms (last updated October 2024, Octus-hosted copy) bar copying, redistribution and storage for subsequent use without Moody's consent and say nothing on AI, ML or LLM use, so RAG and training rights are unverified and would be negotiated ([source](../../raw/sources/2026-12-11-moodys-ratings-data-redistribution-and-terms.md)).

## Traction

No hedge-fund or asset-manager customers named in the sources cached. Third-party redistribution by S&P Capital IQ (2014) and Morningstar (2013) is documented in trade press. Moody's Corporation is public (NYSE: MCO); its FY2025 10-K (filed 2026-02-18 per a third-party tracker) reports MIS and MA segments, but ratings-data revenue was not extracted.

## Position

Moody's ratings are one of the standard credit opinions that data vendors embed, so many buyers get them bundled in a terminal or reference-data feed rather than licensing from Moody's. Buy direct for Snowflake-native workflows, regulatory attributes or the EDF and forecast products; buy via a vendor when ratings are a minor input. S&P and Fitch ratings are the usual peers (not compared in cached sources).

## Flags

- Ownership (`company`, `parent_page`) from the curator's parent map; the 10-K excerpt fetched confirms only Moody's Corporation's MIS/MA segment structure, not this product's placement.
- Seed sheet (2026-12-11): "Public (NYSE: MCO)". Consistent with the 10-K filing found (ticker not cached beyond that).
- Redistribution channels cited from 2013-2014 press may have changed; LSEG channel unconfirmed (snippet only).
- Latency recorded as `periodic` (daily updates per Moody's); no real-time claim. The Octus-hosted terms say the service is not real-time.
- Founded/HQ/funding left unverified for this product.

## Sources

- [Risk Data Suite ratings datasets (Snowflake partner page)](../../raw/sources/2026-12-11-moodys-ratings-data-snowflake-rds.md) (retrieved 2026-12-11)
- [Moody's press release on Snowflake and MCP, 2026-11-24](../../raw/sources/2026-12-11-moodys-ratings-data-connected-intelligence-pr.md) (retrieved 2026-12-11)
- [Ratings Data terms and trade-press redistribution](../../raw/sources/2026-12-11-moodys-ratings-data-redistribution-and-terms.md) (retrieved 2026-12-11)

---
name: SIX Financial Information
slug: six-financial-information
kind: vendor
aka: []
website: https://www.six-group.com/en/products-services/financial-information.html
company: "SIX Group"
parent_page: null
categories: [reference-data]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Business unit of SIX Group, owned by its users (about 120 financial institutions, no majority holder) per SIX media release 2026-03-24"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, govt-bonds, corporate-bonds, funds-etfs, crypto, multi-asset]
data_types: [reference-data, corporate-actions, prices-realtime, prices-historical, index-data, entity-data]
delivery: [api, streaming-feed, flat-files-sftp, cloud-share, terminal-desktop]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Large bank-owned data arm (CHF 408m 2025 segment income, 36m instruments); no hedge-fund customers named, asset-manager focus
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Reference-data, market-data and regulatory-data provider, the financial information business of Swiss exchange operator SIX Group. It sells instrument reference data, corporate actions, pricing, indices, tax/regulatory data and ESG data, mainly to banks, wealth managers and asset managers.

## Data & coverage

- Product lines (as of 2026-12-11): Indices; Market & Reference Data (pricing, reference, corporate actions, fixed income, funds, crypto asset, master data); Regulatory & Compliance; ESG Data & Services ([overview](../../raw/sources/2026-12-11-six-financial-information-overview.md)).
- Scale claims by SIX: 36 million instruments, 360 billion price points a month, 53 million reference-data updates a day. The Market & Reference Data page says "over 30 million instruments", so the figures are inconsistent between SIX's own pages.
- Reference data spans equities, bonds, derivatives and funds, with ISIN/VALOR/CUSIP/SEDOL cross-references, classification, ratings, redemption and legal-entity data, sourced from exchanges, depositories, issuer agents and aggregators ([reference data](../../raw/sources/2026-12-11-six-financial-information-reference-data.md)).
- History depth and point-in-time availability: unverified (not stated on the reference-data page).

## Delivery & access

Web API, Bulk API, Market Data Feed, SIX iD display, SIX Flex and Valordata file feeds, and cloud delivery via Snowflake with zero-copy sharing. Reference data is described as updated continuously and delivered at 15-minute intervals. The Snowflake link is SIX's own listing, not the wiki's [Snowflake Marketplace](snowflake-marketplace.md) aggregator, so `available_via` is left empty. Category: [Reference Data](../categories/reference-data.md).

## AI readiness

Unverified. No LLM/agent-use licence terms or MCP server found.

## Traction

Serves "the wealth and asset management industry" and global financial institutions per SIX. No hedge-fund customers named in anything cached; `hf_traction` stays unverified. Financial Information segment net operating income was CHF 408.2 million in 2025, up 2.0% ([group results](../../raw/sources/2026-12-11-six-group-ownership-results.md)).

## Position

Strong in European, especially Swiss, reference data and corporate actions and in regulatory/tax data. A bank-oriented, regional-strength alternative to the bundled reference data of the large terminals; relative position versus other reference-data vendors is unverified here.

## Flags

- Per the seed sheet (2026-12-11): "Product of SIX Group (owned by ~120 banks)". Confirmed in substance: SIX says it is owned by about 120 financial institutions, "owned by its users"; third-party sites give 125 or 140, so the count varies by source.
- Instrument-count figures contradict each other on SIX's own pages (36 million vs over 30 million).
- Pricing, licence/redistribution terms and point-in-time support are not publicly stated in the sources read.

## Sources

- [overview](../../raw/sources/2026-12-11-six-financial-information-overview.md) (retrieved 2026-12-11)
- [reference data](../../raw/sources/2026-12-11-six-financial-information-reference-data.md) (retrieved 2026-12-11)
- [group results and ownership](../../raw/sources/2026-12-11-six-group-ownership-results.md) (retrieved 2026-12-11)

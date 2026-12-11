---
name: CEIC Data
slug: ceic-data
kind: vendor
aka: [CEIC Data (ISI Markets)]
website: https://www.ceicdata.com/
company: "ISI Markets"
parent_page: null
categories: [macro-economic]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Part of ISI Markets, a Montagu business (Montagu agreed to acquire ISI Emerging Markets Group from CITIC Capital and Caixin Global, announced 2020-11-16); Preqin/Mergr snippets mention Trustar Capital, unresolved."
verify_after: null
founded: unverified
hq: "UK (ISI Markets, per Montagu portfolio page)"
funding: unverified
hf_traction: "Company claim, undated: 200+ asset management firms and hedge funds use CEIC; Waters Technology 2024 Best Alternative Data Provider to the Buyside (2024-11-04); no named funds"
asset_classes: [unverified]
data_types: [macro-economic, alternative-data]
delivery: [api, cloud-share, mcp-server, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: 30-year EM macro database under Montagu-owned ISI Markets; Waters 2024 buy-side award; no named funds, claims 200+ HF/AM users.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Macroeconomic and emerging-markets time-series database covering 200+ countries and regions, sold by CEIC, a product line of ISI Markets (a Montagu business). Per the vendor, it also carries nowcasts and alternative/high-frequency series (as of 2026-12-11).

## Data & coverage

- Vendor claims about 40 million series from 4,000+ sources, 200+ countries (ISI Markets page, 2026-12-11). Other vendor material gives 22 million+ (Snowflake release) and 7.3 million (older page): the figures conflict, so treat all as company claims.
- Five premium databases: ASEAN, Brazil, China, India, Russia.
- Weekly nowcasts (GDP, inflation, other) for 31 economies; inflation nowcasts reached 18 economies in 2023-10.
- History depth, point-in-time/vintage handling: unverified.

## Delivery & access

Channels listed by the vendor: API, feeds, platform, Snowflake, MCP. The Snowflake Marketplace listing launched 2023-09-28 and was expanded per a 2026 release. Pricing, licence tiers: unverified (not found).

## AI readiness

An MCP server and "AskISI" natural-language series search are listed on the vendor page; no detail on either was found. AI-use and redistribution terms: unverified.

## Traction

Company claim (undated): 200+ asset managers and hedge funds use it. Waters Technology 2024 Best Alternative Data Provider to the Buyside (CEIC release, 2024-11-04). No named funds found.

## Position

Long-established emerging-markets macro source, strongest on Asia/EM series, competing with Haver, Macrobond and Bloomberg/LSEG macro sets. Sits alongside EPFR in the ISI Markets group.

## Flags

- Ownership: Montagu portfolio page and 2020-11-16 press release confirm Montagu control; some aggregator snippets name Trustar Capital as seller/co-owner, which conflicts with the CITIC/Caixin seller. Unresolved. The seed's "Montagu via ISI Markets" is otherwise confirmed.
- Series-count claims conflict across vendor pages.
- Founding year unverified (vendor says 30+ years).

## Sources

- [ISI Markets CEIC product page](../../raw/sources/2026-12-11-ceic-data-isi-markets-product.md) (retrieved 2026-12-11)
- [Montagu ownership](../../raw/sources/2026-12-11-ceic-data-montagu-ownership.md) (retrieved 2026-12-11)
- [Snowflake Marketplace](../../raw/sources/2026-12-11-ceic-data-snowflake.md) (retrieved 2026-12-11)

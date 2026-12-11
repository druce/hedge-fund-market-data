---
name: ICE
slug: ice
kind: parent
aka: []
website: https://www.ice.com
company: null
parent_page: null
categories: [terminals-platforms, realtime-tick-derivatives, fixed-income-pricing]
subcategory: null
listed: false
status: public
ownership_note: "Listed company (NYSE: ICE); FY2025 net revenues $9.9B, Fixed Income and Data Services $2.4B, per ICE release 2026-02-05"
verify_after: null
founded: 2000
hq: "unverified (release dateline: Atlanta & New York)"
funding: public
hf_traction: "ICE-wide company claim: 37 of the top global hedge funds subscribe to ICE data solutions (2022-12 statistic, per ICE brochure); no named funds"
asset_classes: [multi-asset, corporate-bonds, munis, govt-bonds, cds, equities, futures, fx, commodities]
data_types: [evaluated-pricing, prices-realtime, prices-historical, tick-order-book, reference-data, index-data, news]
delivery: [streaming-feed, api, flat-files-sftp, cloud-share, terminal-desktop, excel-add-in, mcp-server]
history_depth: unverified
latency: [real-time, intraday, eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 5
rating_note: "Listed ($9.9B FY2025 net revenue); evaluated-pricing/NYSE data incumbent; claims 37 of top global hedge funds (2022)"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed exchange, clearing and data group whose data arm sells evaluated pricing, real-time and historical market data, indices, reference data and NYSE tick history to buy-side firms. Intercontinental Exchange, Inc. (NYSE: ICE) says it was founded in 2000 ([about](../../raw/sources/2026-12-11-ice-group-about.md)) and reported FY2025 net revenues of $9.9 billion, split Exchanges $5.4B, Fixed Income and Data Services $2.4B and Mortgage Technology $2.1B ([FY2025 release](../../raw/sources/2026-12-11-ice-group-fy2025-segments.md), 2026-02-05). This page is the parent for the three ICE products in the wiki; for a buyer the data business is the Fixed Income and Data Services segment plus the NYSE exchange data lines.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [ICE Data Services](ice-data-services.md) | [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md) | Umbrella enterprise offer: evaluated pricing, streaming and historical pricing, reference data on 35M+ instruments, 6,050+ fixed income indices, signals and sentiment; ICE Consolidated Feed, APIs, files, Snowflake, MCP connector (ICE's own figures, 2026-12-11). | Yes, sold by ICE; no reseller channel confirmed |
| [ICE Pricing & Reference Data](ice-pricing-reference-data.md) | [Fixed Income Pricing & Trade Data](../categories/fixed-income-pricing.md) | End-of-day and intraday (CEP) fixed income evaluations for about 2.5-2.9M instruments; history from 1996. | Yes (`direct: true`); no resale via Bloomberg, FactSet or LSEG found |
| [NYSE TAQ](nyse-taq.md) | [Real-Time, Tick & Derivatives Data](../categories/realtime-tick-derivatives.md) | Daily consolidated-tape trade and quote files, history from 1993, next-day SFTP/cloud delivery. | Yes (`direct: true`); also listed via [CRSP / WRDS](crsp-wrds.md) |

Third-party content ICE distributes through its developer catalog (ICE Connect, Consolidated Feed, ICE Data API; each as listed on ICE's catalog on 2026-12-11, not a statement of exclusivity): [S&P Dow Jones Indices](sp-dow-jones-indices.md) index data (from 1995), [Dow Jones Newswires](dow-jones-newswires.md) news, [S&P Global Platts](sp-global-platts.md) energy and metals prices (from 1970), [ICIS](icis.md) and [OPIS](opis.md) energy and fuel price assessments. Within the ICE pricing product, third-party valuations are redistributed for CLOs/CDOs (BofA Securities PriceServe), Canadian-dollar bonds (CanDeal) and auction rate securities (Pluris). Each of these content owners also sells direct (see their pages); which terms apply to redistributed content is unverified. Other ICE lines (exchange futures data, mortgage data, Black Knight-origin products) have no page here.

## Data & coverage

Unverified at group level beyond the products above. Fixed Income and Data Services FY2025 revenue by line: Fixed Income Data and Analytics $1,234M; Data and Network Technology $722M; CDS Clearing $338M; Fixed Income Execution $125M ([source](../../raw/sources/2026-12-11-ice-fy2025-results-segment.md)). Exchanges' Data and Connectivity Services revenue was $1,031M ([FY2025 release](../../raw/sources/2026-12-11-ice-group-fy2025-segments.md)).

## Delivery & access

Common to the products: ICE Connect desktop, ICE Consolidated Feed and Consolidated History, ICE Data API, files (SFTP, cloud), Excel add-in and ICE Global Network colocation. Details per product page; NYSE TAQ is file-only.

## AI readiness

ICE's market-data page mentions an MCP connector for LLM workflows ([ICE Data Services page](ice-data-services.md)); no licence clause on AI/LLM use found for any ICE product. Group-level: `unverified`.

## Traction

Company claim in an ICE brochure (statistics as of 2022-12, covering its data solutions): 48 of the top 50 global asset managers, 45 of the top 50 banks and 37 of the top global hedge funds subscribe ([source](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md)). No funds named.

## Position

Public-company incumbent that is both an exchange owner and a data vendor: the same group sells NYSE tape history, benchmark fixed income evaluations and a catalog of third-party datasets. Overlaps [Bloomberg](bloomberg.md) and other enterprise data vendors mainly in fixed income pricing and reference data. Bundle choice is by product: buy evaluated pricing or TAQ direct; use the catalog when one contract and one feed for several content owners matters.

## Flags

- Headquarters not stated in cached sources (release dateline reads Atlanta and New York): `unverified`.
- Ownership of NYSE by ICE rests on the release listing NYSE among its exchanges and ICE copyright on NYSE documents; no acquisition history was sourced or asserted.
- Seed sheet rating 5 was set for the highest product row; page rating re-based on the group evidence above. The hedge-fund statistic is a 2022 company claim.
- Catalog listings of third-party datasets do not establish exclusivity or the licence terms for redistributed content.

## Sources

- [ICE FY2025 results: segment revenue](../../raw/sources/2026-12-11-ice-fy2025-results-segment.md) (retrieved 2026-12-11)
- [ICE FY2025 results: group scale and segments](../../raw/sources/2026-12-11-ice-group-fy2025-segments.md) (retrieved 2026-12-11)
- [ICE about page](../../raw/sources/2026-12-11-ice-group-about.md) (retrieved 2026-12-11)
- [ICE brochure and fact sheet extract](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md) (retrieved 2026-12-11)
- [ICE developer catalog entries (S&P DJI)](../../raw/sources/2026-12-11-sp-dow-jones-indices-ice-catalog.md), [(Dow Jones)](../../raw/sources/2026-12-11-dow-jones-newswires-ice-catalog-and-algo-feed.md), [(Platts)](../../raw/sources/2026-12-11-sp-global-platts-databricks-ice-listings.md), [(ICIS)](../../raw/sources/2026-12-11-icis-ice-catalog.md), [(OPIS)](../../raw/sources/2026-12-11-opis-rack-api-and-ice.md) (retrieved 2026-12-11)

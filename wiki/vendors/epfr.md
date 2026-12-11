---
name: EPFR
slug: epfr
kind: vendor
aka: []
website: https://www.epfr.com/
company: "ISI Markets"
parent_page: null
categories: [securities-lending-flows]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Owned by ISI Markets (formerly ISI Emerging Markets Group), a Montagu portfolio company; ISI Markets announced the EPFR acquisition 2024-08-01 (per press release mirror); Montagu bought EPFR from Informa in 2022"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Hedge funds named among user types in ISI Markets press release, 2024-08 (company claim); no named funds"
asset_classes: [funds-etfs, equities, fx]
data_types: [fund-flows, positioning]
delivery: [api, web-app]
history_depth: "flow and allocation data back to 1995 (company claim)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Widely used fund-flow dataset, 30+ yrs history, claims all bulge-bracket banks; hedge-fund use only generically claimed"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Fund-flow and asset-allocation dataset tracking money moving into and out of mutual funds and ETFs by country, asset class and security. EPFR is now sold by ISI Markets, which is owned by the private-equity firm Montagu; per the ISI Markets product page it covers over 155,000 fund share classes and more than $70 trillion in assets (company claim, as of 2026-12-11) ([product page](../../raw/sources/2026-12-11-epfr-isi-markets-product-page.md)).

## Data & coverage

Company claims ([product page](../../raw/sources/2026-12-11-epfr-isi-markets-product-page.md)): about 93% of global equity fund products by AUM, 75 developed and emerging markets, security-level demand for more than 25,000 stocks, plus China share class allocations, FX allocations and hedge fund flows. Positioning is trackable daily, weekly and monthly; flow and allocation data go back to 1995. Point-in-time status: unverified.

## Delivery & access

The product page lists API, platform and data feeds. Pricing is not published (demo request only). Distribution through Bloomberg, FactSet, LSEG or marketplaces: unverified (not found). Sold directly by ISI Markets.

## AI readiness

Unverified. The EPFR page describes no AI features, and no licence terms on LLM use were found. ISI Markets site navigation lists an MCP Server, but the page does not tie it to EPFR.

## Traction

The ISI press release names asset managers, hedge funds and banks as users (company claim, 2024-08), and the product page claims 100% of bulge-bracket banks rely on EPFR. No named hedge funds found ([ownership source](../../raw/sources/2026-12-11-epfr-ownership-isi-markets-montagu.md)).

## Position

Long-running fund-flow dataset in [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md), sitting beside macro data business [CEIC](ceic-data.md) inside ISI Markets. Rated 4 on longevity and sell-side/buy-side breadth; named hedge-fund evidence is missing.

## Flags

- Ownership contradiction in dates: the seed sheet says "Acq. by Montagu from Informa (2022-07)"; search results show 2022-07-19 as the signing date (subject to regulatory approvals) while the ISI release text says the carve-out occurred October 2022. Closing date not directly sourced.
- Resolves the CLAUDE.md open item "EPFR owner: Montagu vs ISI Markets": both are right. ISI Markets owns EPFR (announced 2024-08-01, closing not stated in the release); Montagu owns ISI Markets (since 2020-12) and bought EPFR from Informa in 2022.
- Hedge-fund-specific flow dataset (EPFR hedge fund flows, with BarclayHedge) seen only in search snippets: unverified.

## Sources

- [ISI Markets EPFR product page](../../raw/sources/2026-12-11-epfr-isi-markets-product-page.md) (retrieved 2026-12-11)
- [ISI Markets acquisition release and Montagu/Informa history](../../raw/sources/2026-12-11-epfr-ownership-isi-markets-montagu.md) (retrieved 2026-12-11)

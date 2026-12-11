---
name: RELX
slug: relx
kind: parent
aka: []
website: https://www.relx.com
company: null
parent_page: null
categories: [sec-filings-ownership, commodities-physical-flows]
subcategory: null
listed: false
status: public
ownership_note: "Listed (LSE: REL; Euronext Amsterdam: REN; NYSE ADS: RELX per RELX press kit, 2026-12-11); FY2025 revenue £9,590m"
verify_after: null
founded: unverified
hq: "unverified (offices: London and New York)"
funding: public
hf_traction: unverified
asset_classes: [equities, commodities]
data_types: [filings, commodity-prices, news]
delivery: [web-app, api, cloud-share, excel-add-in]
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
rating_note: "FTSE-scale listed group (£9.6B FY2025 revenue) but its two wiki products are niche; no buy-side use evidenced"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed information and analytics group whose Legal and Risk businesses own two products a fund may license: the Intelligize SEC-filings platform and the ICIS commodity price service. RELX describes itself as "a global provider of information-based analytics and decision tools for professional and business customers" ([press kit](../../raw/sources/2026-12-11-relx-press-kit.md)). It reported FY2025 revenue of £9,590m and adjusted operating profit of £3,342m ([FY2025 results](../../raw/sources/2026-12-11-relx-2025-results.md), published 2026-02). Four segments: Risk, Scientific, Technical & Medical, Legal, and Exhibitions. For a hedge fund only a small slice is relevant; most of the group sells to lawyers, scientists, insurers and trade-show attendees.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Intelligize](intelligize.md) | [SEC Filings, Ownership & Regulatory Data](../categories/sec-filings-ownership.md) | SEC filings, comment letters, ESG reports, M&A agreements and standards in one research tool with a Protege AI assistant; sold by LexisNexis Legal & Professional to corporates and law and accounting firms (company statements, 2026-12-11). | Yes; trial or demo request, no list price; no resale through [Bloomberg](bloomberg.md), [FactSet](factset.md) or [LSEG](lseg.md) seen |
| [ICIS](icis.md) | [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md) | Price assessments, news and analytics for chemicals, energy and fertilizers; API, Excel and [Snowflake Marketplace](snowflake-marketplace.md) delivery. | Yes (`direct: true`); also listed in [ICE](ice.md)'s data catalog |

Other RELX lines (LexisNexis legal research, LexisNexis Risk Solutions, Elsevier, exhibitions) have no page here. Third-party datasets redistributed by RELX: none sourced.

## Data & coverage

Group-level: no unified dataset. Coverage is product by product; see [Intelligize](intelligize.md) (SEC filings and related disclosure content) and [ICIS](icis.md) (chemicals, energy, fertilizer prices). Customers in more than 180 countries and territories, offices in about 40 (press kit, 2026-12-11).

## Delivery & access

No group-wide channel. Each product is licensed on its own terms; see the product pages. Neither product is confirmed on a terminal other than ICIS content in ICE's catalog.

## AI readiness

RELX's CEO says AI has been "a key driver of our business for well over a decade" ([FY2025 results](../../raw/sources/2026-12-11-relx-2025-results.md)). Product level: Intelligize+ AI with Protege and an "Ask ICIS" assistant (the latter unconfirmed); group-wide LLM licence terms for customer use: unverified.

## Traction

RELX is a large employer (more than 37,000 people, about 40% in North America; [press kit](../../raw/sources/2026-12-11-relx-press-kit.md)). No hedge fund or asset manager is named as a customer of either wiki product in any cached source.

## Position

A scaled listed group whose financial-data footprint is small and indirect: filings research aimed at legal and compliance work, and a commodity price reporter aimed at industrials. It competes with [S&P Global](sp-global.md) Platts and [ICE](ice.md)-distributed assessments in commodities, and with EDGAR-based tools in filings. Rated at the lower edge of 4 on group scale, not on buy-side evidence.

## Flags

- Segment placement of ICIS (Risk, via LexisNexis Risk Solutions) and Intelligize (Legal, via LexisNexis Legal & Professional) is not stated in either cached RELX page; ICIS's own release says "a division of RELX" (see [ICIS](icis.md)). Unverified at group level.
- Employee figure varies by source (37,000+ per press kit); headquarters not stated on cached pages.
- Segment revenue split not in cached sources.

## Sources

- [RELX FY2025 results](../../raw/sources/2026-12-11-relx-2025-results.md) (retrieved 2026-12-11)
- [RELX press kit](../../raw/sources/2026-12-11-relx-press-kit.md) (retrieved 2026-12-11)

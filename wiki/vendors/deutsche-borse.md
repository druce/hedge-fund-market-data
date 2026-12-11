---
name: Deutsche Börse
slug: deutsche-borse
kind: parent
aka: []
website: unverified
company: null
parent_page: null
categories: [index-constituents, risk-factor-models]
subcategory: null
listed: false
status: public
ownership_note: "Listed group (ticker Xetra: DB1 per the seed sheet only, not in a cached source). Agreed 2026-02-11 to buy General Atlantic's remaining 20% of ISS STOXX; close not confirmed as of 2026-12-11."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [index-data, risk-factors]
delivery: [unverified]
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
rating_note: "Listed exchange group, EUR 1.3bn Investment Management Solutions segment incl. Index and ESG (FY2025); no named hedge-fund use sourced."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Exchange and market-infrastructure group that owns two index-and-risk data lines relevant to this wiki: the STOXX index family (inside ISS STOXX) and the Axioma factor risk models (inside SimCorp). Deutsche Börse Group reports four segments: Trading & Clearing, Securities Services, Fund Services and Investment Management Solutions; the last holds SimCorp software plus an "ESG & Index" business ([FY2025 release](../../raw/sources/2026-12-11-deutsche-borse-fy2025-results.md)). This page covers the group as a vendor parent, not its trading venues or clearing.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [STOXX](stoxx.md) | [Index Constituent Licensing](../categories/index-constituents.md) | Benchmark and custom indices (10,000+ per STOXX's own site), index data files and corporate actions; part of ISS STOXX. Licensed to product issuers and asset managers. | Yes: direct index licensing agreement with STOXX ([STOXX](stoxx.md)) |
| [Axioma](axioma.md) | [Risk & Factor Models](../categories/risk-factor-models.md) | Equity, fixed income and multi-asset factor risk models, risk platform and optimizer; sold as a brand within SimCorp. | Yes: model licences and platform; also on [Snowflake Marketplace](snowflake-marketplace.md) ([Axioma](axioma.md)) |
| [Deutsche Börse Market Data + Services](deutsche-borse-market-data-services.md) | [Real-Time, Tick & Derivatives Data](../categories/realtime-tick-derivatives.md) | Exchange market-data distributor and analytics unit of Deutsche Börse Group, selling proprietary Xetra and Eurex data (real-time, delayed, historical, index and reference data) plus the cloud-based A7 analytics platform (see product page). | true |

- Segment scale, FY2025 (preliminary, 2026-02-11): Investment Management Solutions net revenue EUR 1,331 million, of which Software Solutions EUR 745 million and ESG & Index EUR 585 million (ESG 260, Index 221, other 104). The release does not split out Axioma or STOXX ([source](../../raw/sources/2026-12-11-deutsche-borse-fy2025-results.md)).
- Other group data lines (ISS governance and ESG data, SimCorp; Market Data + Services now has its own page, 2026-12-11) exist but have no page here; not sourced beyond the above.
- Third-party datasets redistributed: unverified.

## Data & coverage

Group-level: index data (STOXX) and factor-risk model data (Axioma); see the product pages for coverage. Group net revenue without treasury result EUR 5,189 million in FY2025 (+9%); total net revenue EUR 6,026 million ([source](../../raw/sources/2026-12-11-deutsche-borse-fy2025-results.md)).

## Delivery & access

Per product: STOXX licenses directly and via data vendors; Axioma ships through its platform, model licences and Snowflake Marketplace. No group-wide delivery or entitlement layer sourced.

## AI readiness

Unverified. No group-level AI or LLM licence terms found; see product pages.

## Traction

- ISS STOXX (company figures, 2026-02-11): about 5,500 clients, 3,800+ staff ([release](../../raw/sources/2026-12-11-stoxx-db-iss-stoxx-stake-release.md)).
- Axioma: company claim of 380+ investment managers (2023-11) ([source](../../raw/sources/2026-12-11-axioma-simcorp-merger-announcement.md)).
- Named hedge-fund customers of the group's data lines: unverified.

## Position

An exchange group whose data business is a diversification line rather than its core; the index and risk-model assets are established and scaled but sold mainly to asset managers, ETF issuers and portfolio-construction users. Rated 4: scale and market position are clear, hedge-fund adoption is not documented in sources.

## Flags

- Open item (CLAUDE.md): General Atlantic's 20% of ISS STOXX. Deutsche Börse agreed on 2026-02-11 to buy it for EUR 1.1bn in two tranches, exit expected at end of March 2026 ([release](../../raw/sources/2026-12-11-stoxx-db-iss-stoxx-stake-release.md)). No completion notice found as of 2026-12-11; German press headlines (Börsen-Zeitung, dpa-AFX via onvista, 2026-02-12) describe a full takeover but are not a close notice. Treat as agreed, close unconfirmed. Status stays `public`; the deal affects only the minority stake.
- Ticker "Xetra: DB1" comes from the seed sheet and register, not a cached source.
- Axioma-into-SimCorp merger: announced 2023-11-07, completion date not sourced; the seed says "merged 2024".
- Market Data + Services got its own page on 2026-12-11 (curator addition).

## Sources

- [Deutsche Börse FY2025 preliminary results release](../../raw/sources/2026-12-11-deutsche-borse-fy2025-results.md) (retrieved 2026-12-11)
- [Deutsche Börse release on GA's ISS STOXX stake](../../raw/sources/2026-12-11-stoxx-db-iss-stoxx-stake-release.md) (retrieved 2026-12-11, cached for STOXX)
- [SimCorp–Axioma merger announcement](../../raw/sources/2026-12-11-axioma-simcorp-merger-announcement.md) (retrieved 2026-12-11, cached for Axioma)

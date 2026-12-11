---
name: TMX Group
slug: tmx-group
kind: parent
aka: []
website: https://www.tmx.com
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: false
status: public
ownership_note: "TMX Group Limited, listed on the Toronto Stock Exchange (TSX: X) per its release of 2026-02-05"
verify_after: null
founded: unverified
hq: "Toronto, Canada (dateline of Q4/2025 release)"
funding: unverified
hf_traction: unverified
asset_classes: [equities, options, multi-asset]
data_types: [unverified]
delivery: [unverified]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "TSX-listed exchange group; Datalinx (WSH, Verity) is a niche data arm, with no named hedge-fund customers."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed Canadian exchange and market-infrastructure group whose data and analytics arm, TMX Datalinx, sells event-calendar, insider-transaction and Canadian market data. This page maps the group's products to the wiki's categories; it is a parent page, not a listed vendor.

TMX Group Limited is listed on the Toronto Stock Exchange (TSX: X) and datelines its releases from Toronto ([Q4/2025 release](../../raw/sources/2026-12-11-tmx-group-q4-2025-results.md), 2026-02-05). Its reporting segment "Global Insights" (formerly "Global Solutions, Insights and Analytics") holds TMX Trayport, TMX Datalinx and TMX VettaFi. In Q4/2025 Global Insights revenue was C$185.6M, of which Datalinx was C$69.4M (up 18% on Q4/2024, mainly from the Verity acquisition) (same source). Full-year revenue: unverified (not read).

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Wall Street Horizon](wall-street-horizon.md) | [Fundamentals & Estimates](../categories/fundamentals-estimates.md) | Corporate event calendar (earnings, dividends, splits, options expirations, conferences; 40+ event types); acquired 2022, sits in TMX Datalinx. | Yes (direct and via FactSet marketplace, per its page) |
| [Verity](verity.md) | [SEC Filings, Ownership & Regulatory Data](../categories/sec-filings-ownership.md) | VerityData insider/ownership datasets plus VerityRMS research management system; acquired 2025-10-01 via TMX Datalinx. | Yes (direct, per its page) |

Other sourced lines (no wiki page): TMX Trayport and TMX VettaFi (Global Insights segment); TMX Datalinx historical market data via a webstore (custom trade/quote queries, S&P/TSX index notices) ([source](../../raw/sources/2026-12-11-tmx-group-q4-2025-results.md)). Also named in the same release: Bond Indices (acquired 2025-02-20) and ETF Stream (acquired 2025-06-16); not mapped to wiki pages.

Third-party datasets redistributed: unverified. Whether WSH and Verity are sold as a joint bundle: unverified; TMX Datalinx said it will bring Verity to its "5,000+ clients" ([Verity source](../../raw/sources/2026-12-11-verity-tmx-acquisition.md)).

## Data & coverage

Group-level coverage is the union of the products above; see each page. Datalinx historical market data (trade/quote, S&P/TSX index notices) is described only at portal level. Details: unverified.

## Delivery & access

Delivery is per product (WSH: XML, API, streaming; Verity: files and web app). A TMX Webstore sells market data, analytics and applications. No aggregator channel is sourced at group level; `available_via` stays empty (WSH is on [FactSet](factset.md) per its own page).

## AI readiness

Unverified. TMX Datalinx said it will advance AI capabilities in Verity products; no group-level AI-use licence terms found.

## Traction

- Scale: TSX-listed; Q4/2025 revenue C$457.8M, Datalinx C$69.4M ([source](../../raw/sources/2026-12-11-tmx-group-q4-2025-results.md)).
- Hedge-fund use: no named funds at group level; product pages carry unnamed or company-claimed evidence only.

## Position

An exchange group rather than a data house: most revenue is trading, clearing, listings and Trayport. The data arm is a bolt-on roll-up (WSH 2022, Verity 2025) of niche buy-side datasets that compete with the event and insider modules inside [FactSet](factset.md) and similar bundles. Rated by the data arm's standing, not the exchange's size.

## Flags

- Full-year 2025 revenue not read; only Q4 figures cited.
- Verity close rests on the "has acquired" wording of the 2025-10-01 release; the Q4/2025 results state "acquired October 1, 2025", consistent. WSH close (2022-11-09) is from counsel's note.
- Seed-sheet "Verity to TMX (2025-10)" open item: confirmed by primary TMX release and results; resolved.
- Founded: unverified.

## Sources

- [TMX Group Q4/2025 results and site](../../raw/sources/2026-12-11-tmx-group-q4-2025-results.md) (retrieved 2026-12-11)
- [Verity acquisition](../../raw/sources/2026-12-11-verity-tmx-acquisition.md) (retrieved 2026-12-11)
- [Wall Street Horizon acquisition](../../raw/sources/2026-12-11-wall-street-horizon-tmx-acquisition.md) (retrieved 2026-12-11)

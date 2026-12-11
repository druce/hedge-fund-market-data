---
name: Wall Street Horizon
slug: wall-street-horizon
kind: product
aka: []
website: https://www.wallstreethorizon.com/
company: TMX Group
parent_page: tmx-group
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: acquired
ownership_note: "TMX Group (via TMX Datalinx) announced 2022-11-07; closing reported 2022-11-09 per Torys; terms undisclosed"
verify_after: null
founded: unverified
hq: Boston, US (per 2022-11 press release)
funding: unverified
hf_traction: "Company claim: data provider to many of the largest hedge funds (no funds named), wallstreethorizon.com/partners, 2026-12-11"
asset_classes: [equities, options]
data_types: [event-calendar]
delivery: [api, streaming-feed]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [factset]
direct: "true"
rating: 4
rating_note: Long-running event-data specialist under TMX; FactSet marketplace and broker integrations; no named funds.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Corporate event-calendar dataset covering earnings dates, dividends, splits, spinoffs, options expirations, mergers and investor conferences. It is bought by traders, quants, risk teams and academics who need forward-looking event timing. Wall Street Horizon (WSH) is owned by [TMX Group](tmx-group.md), where it sits within TMX Datalinx.

## Data & coverage

- Forward-looking and historical event data; "more than 40 corporate event types"; products include interim, ETF, global events, economic calendar and historical sets (site, 2026-12-11).
- Coverage claims differ by date: about 9,000 companies (press release, 2022-11-07); more than 11,000 (website, 2026-12-11); over 7,500 for the Enchilada DataFeed on FactSet (2019-11-19). Company claims, not audited.
- Point-in-time treatment, history depth and latency: unverified.

## Delivery & access

- Delivered as "XML, API and streaming feeds" (website, 2026-12-11).
- Sold direct and through [FactSet](factset.md): the Enchilada DataFeed was listed on the Open:FactSet Marketplace on 2019-11-19; current listing status not re-checked.
- Integration partners named on its partners page: Cboe Global Markets, IHS Markit, Interactive Brokers, Intrinio, ORATS, Quantinsti, RavenPack, Xignite; Charles Schwab named in text. These show embedding, not necessarily resale.
- Pricing, free tier, redistribution terms: unverified.

## AI readiness

Unverified. No MCP server or LLM-use licence terms found in cached sources.

## Traction

- Company claim: "a data provider to many of the largest hedge funds and financial firms worldwide"; no funds named (partners page, 2026-12-11).
- Broker and platform integrations (Interactive Brokers, Charles Schwab) are retail-leaning evidence.
- Funding: unverified; acquired by TMX in 2022 (terms undisclosed).

## Position

A specialist in event calendars, a niche usually covered more thinly inside the fundamentals and estimates bundles of [FactSet](factset.md) and similar vendors. It is licensable direct and via the FactSet marketplace; the parent [TMX Group](tmx-group.md) pitches it alongside its other data. Buyers should compare its dates against estimates-vendor calendars and ask for point-in-time revision history.

## Flags

- Ownership: TMX announced the deal 2022-11-07 and Torys reports completion 2022-11-09. The close comes from counsel's deal note, not a TMX closing release; see [source](../../raw/sources/2026-12-11-wall-street-horizon-tmx-acquisition.md).
- Coverage figures conflict across dates (7,500 / 9,000 / 11,000); not reconciled.
- Seed sheet cited "Acq. by TMX Group (2022-11)": consistent with sources.
- No CLAUDE.md open item names this vendor beyond the Phase 8 `ma-map` mention (TMX-Verity/WSH).
- Rating 4 is a judgment call: established and distributed, but no named fund customers.

## Sources

- [TMX acquisition](../../raw/sources/2026-12-11-wall-street-horizon-tmx-acquisition.md) (retrieved 2026-12-11)
- [Website and partners](../../raw/sources/2026-12-11-wall-street-horizon-site-partners.md) (retrieved 2026-12-11)
- [FactSet marketplace listing](../../raw/sources/2026-12-11-wall-street-horizon-factset-marketplace.md) (retrieved 2026-12-11)

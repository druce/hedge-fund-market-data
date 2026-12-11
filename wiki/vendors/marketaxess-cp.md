---
name: MarketAxess CP+
slug: marketaxess-cp
kind: vendor
aka: ["MarketAxess Composite+", "CP+"]
website: https://www.marketaxess.com/data-solutions
company: MarketAxess Holdings Inc.
parent_page: null
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of MarketAxess Holdings (Nasdaq: MKTX), per S&P release of 2024-10-31"
verify_after: null
founded: unverified
hq: unverified
funding: public
hf_traction: unverified
asset_classes: [corporate-bonds, govt-bonds, munis]
data_types: [evaluated-pricing, prices-realtime]
delivery: [terminal-desktop]
history_depth: unverified
latency: [real-time, intraday]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [factset, sp-global]
direct: "true"
rating: 3
rating_note: "Nasdaq-listed owner, S&P and FactSet distribution; but no named hedge-fund users found, so capped at 3."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Algorithmic bond-pricing engine from MarketAxess that produces real-time two-sided prices for corporate, sovereign and municipal bonds. It combines MarketAxess platform data, TraX trade data and public data such as TRACE, and was first introduced in 2017 ([sources](../../raw/sources/2026-12-11-marketaxess-cp-coverage-and-arcesium.md)). The company says clients use it for price discovery, transaction cost analysis and automated trading ([source](../../raw/sources/2026-12-11-marketaxess-cp-sp-partnership.md)).

## Data & coverage

- Asset classes: investment-grade and high-yield corporates, emerging and developed sovereigns, rates; municipals added 2024-12 (about 930,000 bonds) ([source](../../raw/sources/2026-12-11-marketaxess-cp-coverage-and-arcesium.md)).
- Bond counts differ by source and date: more than 290,000 bonds and 50 million two-sided levels (WatersTechnology, 2024-05); about 40,000 securities in global credit and rates (FactSet-related article, 2025-09) ([FactSet source](../../raw/sources/2026-12-11-marketaxess-cp-factset-distribution.md)). Not reconciled.
- Update frequency: two-sided prices every 15 to 60 seconds per the 2024-10-31 S&P release; the 2024 trade press describes output as daily levels. History depth and point-in-time: unverified.

## Delivery & access

- Direct from MarketAxess: delivery format and pricing page not found; contract terms unverified. MarketAxess uses DataBP for market data licensing administration (2022-03).
- Via [FactSet](factset.md): in the Workstation desktop since 2025-09-09, described as exclusive in-terminal access. A feed/API claim is unconfirmed by an opened source.
- Via [S&P Global](sp-global.md): included in S&P Global Market Intelligence's Evaluated Bond Pricing service; integration expected from the first half of 2025 ([source](../../raw/sources/2026-12-11-marketaxess-cp-sp-partnership.md)).
- Via Arcesium: integrated into the Aquata and Opterra platforms (dated 2026-10-08).

## AI readiness

Unverified. No MCP server, API documentation or LLM/RAG licence terms found. CP+ itself uses AI/ML for pricing; that is unrelated to licence terms for AI use of the data.

## Traction

- No named hedge-fund or asset-manager users found. FactSet and Arcesium both position it at hedge funds and asset managers; S&P says it was used mainly by trading desks and is extending to asset managers (ETF creation/redemption), per a search summary, not an opened page.
- MarketAxess won best market data provider (vendor) at the 2024 Inside Market Data & Inside Reference Data Awards.
- MarketAxess platform is used by over 2,000 firms (2024-10-31), which is the trading platform, not CP+ subscribers.

## Position

An exchange-style trading venue's own pricing, built on dealer-to-client RFQ and TraX data, in contrast to pure evaluated-pricing vendors such as [Bloomberg BVAL](bloomberg-bval.md), [ICE Data Services](ice-data-services.md) and [LSEG Pricing Service](lseg-pricing-service.md). Buying it through FactSet or S&P avoids a separate MarketAxess contract; buy direct if you need the full level set.

## Flags

- Coverage figures conflict (290,000+ vs about 40,000 vs 930,000 municipal alone); likely different scopes, not resolved.
- Per the seed sheet (2026-12-11): "feeds S&P evaluated pricing (2025-09)". Sources show the partnership announced 2024-10-31 with integration expected from H1 2025; the 2025-09 go-live date is unconfirmed.
- LSEG appears to list MarketAxess CP+ (Level 1 quotes) per a search summary; the LSEG page could not be confirmed, so `lseg` is not in `available_via`.
- Whether TraX is a MarketAxess subsidiary or a separately branded product: unverified; sources only call it MarketAxess data.
- Hedge-fund adoption unverified; rating capped at 3.

## Sources

- [S&P partnership release](../../raw/sources/2026-12-11-marketaxess-cp-sp-partnership.md) (retrieved 2026-12-11)
- [FactSet distribution](../../raw/sources/2026-12-11-marketaxess-cp-factset-distribution.md) (retrieved 2026-12-11)
- [Coverage and Arcesium](../../raw/sources/2026-12-11-marketaxess-cp-coverage-and-arcesium.md) (retrieved 2026-12-11)

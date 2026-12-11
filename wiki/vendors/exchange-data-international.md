---
name: Exchange Data International
slug: exchange-data-international
kind: vendor
aka: [Exchange Data International (EDI)]
website: https://www.exchange-data.com/
company: null
parent_page: null
categories: [reference-data]
subcategory: null
listed: true
status: unverified
ownership_note: null
verify_after: null
founded: "1994 (company website: serving the industry since 1994)"
hq: "London, UK (registered address, company website 2026-12-11)"
funding: unverified
hf_traction: "Partnership with Code Willing to supply a front-office security master to hedge-fund and asset-manager users, 2025-01-21; no hedge fund customers named"
asset_classes: [equities, options, futures, fx, corporate-bonds, munis, funds-etfs]
data_types: [reference-data, corporate-actions, prices-historical, prices-delayed, evaluated-pricing, macro-economic, short-interest]
delivery: [api, flat-files-sftp, cloud-share, web-app]
history_depth: "unverified (US historical reference data and adjusted closes offered; depth not stated)"
latency: [eod, delayed, real-time]
point_in_time: partial
pricing_model: [subscription]
free_tier: "free trial mentioned on homepage (2026-12-11); terms unverified"
redistribution: "unverified: licences specific to each client; perpetual ownership rights claimed"
ai_use_terms: "unverified: no AI terms found"
available_via: [snowflake-marketplace]
direct: "true"
rating: 3
rating_note: "Three decades in corporate actions/reference data, 21 Snowflake products; few named buy-side clients, ownership unclear."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Securities reference data, corporate actions and end-of-day pricing provider based in London, selling worldwide corporate actions, security reference files, fixed income reference and evaluated pricing, FX, economic and short-interest data under client-specific licences. It says it has served the financial industry since 1994; CEO is Jonathan Bloch ([homepage](../../raw/sources/2026-12-11-exchange-data-international-homepage-products.md), [partnerships](../../raw/sources/2026-12-11-exchange-data-international-partnerships.md)).

## Data & coverage

- Product groups (website, 2026-12-11): corporate actions, reference data, pricing, economic, fixed income, derivatives and short interest, tax, investment funds, alternative data. Claims 700 market sources, 35 languages, 25 million corporate actions a year ([homepage](../../raw/sources/2026-12-11-exchange-data-international-homepage-products.md)).
- Asset classes named: equities, options and futures, fixed income (including municipal and sovereign), funds, FX, structured notes.
- A 2019 company overview lists Worldwide Corporate Actions, Worldwide Dividends, Security Reference File, Worldwide Fixed Income, evaluated pricing and end-of-day prices; the Security Reference File field list includes a "Point In Time (PIT)" field, so `point_in_time` is set to `partial`: no wider point-in-time history guarantee is stated ([service info, 2019](../../raw/sources/2026-12-11-exchange-data-international-service-info-pdf.md)).
- History depth is not stated.

## Delivery & access

- 2019 overview: CSV, tab-separated, fixed-width, XML and ISO 15022 (MT 564/568) files by FTP, end of day or three times daily, plus a web interface with email alerts ([service info, 2019](../../raw/sources/2026-12-11-exchange-data-international-service-info-pdf.md)). Current website: "SFTP, API and more"; APIs for OTC data, 15-minute delayed US prices and Ortex short interest; near real-time US equity prices "under 100ms" ([homepage](../../raw/sources/2026-12-11-exchange-data-international-homepage-products.md)).
- Listed on [Snowflake Marketplace](snowflake-marketplace.md): 21 products added, per FinanceFeeds 2025-01-29 ([partnerships](../../raw/sources/2026-12-11-exchange-data-international-partnerships.md)). No Bloomberg, FactSet or LSEG channel sourced.
- Pricing: client-specific licences, pay for selected data, free trial offered; no price list found (2026-12-11).

## AI readiness

Unverified. No MCP server, AI product or LLM licence clause found; licences are described as specific to each client.

## Traction

- 2025-01-21: Code Willing partnership puts EDI reference, corporate actions and pricing data into the CWIQ platform as a front-office security master aimed at hedge funds and asset managers; no fund named ([partnerships](../../raw/sources/2026-12-11-exchange-data-international-partnerships.md)).
- No named hedge-fund customers found. A 2025 integration with the Athena order management system and a "Best Corporate Actions Data Provider USA 2025" award appear in search results only and are unverified.

## Position

A long-running, lower-cost alternative to the large vendors for corporate actions and security reference data, sold direct and via Snowflake. Evidence of buy-side use is thin, which holds the rating at 3 despite three decades of operation.

## Flags

- Ownership unresolved: a CB Insights snippet lists EDI as "Acquired" (by Information Publishing, 1995) and a UK registry aggregator lists Information Publishing Plc as a controlling person, while the seed sheet says "Independent" and EDI materials present it as founder-led. Neither was opened at primary level; `status` left `unverified` until Companies House filings are checked.
- Per the seed sheet (2026-12-11): "Independent". Not confirmed.
- 2019 delivery and product details may be out of date.

## Sources

- [homepage and products](../../raw/sources/2026-12-11-exchange-data-international-homepage-products.md) (retrieved 2026-12-11)
- [company service information PDF, 2019](../../raw/sources/2026-12-11-exchange-data-international-service-info-pdf.md) (retrieved 2026-12-11)
- [partnerships and ownership snippets](../../raw/sources/2026-12-11-exchange-data-international-partnerships.md) (retrieved 2026-12-11)

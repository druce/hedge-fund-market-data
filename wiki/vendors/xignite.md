---
name: Xignite
slug: xignite
kind: vendor
aka: []
website: https://www.xignite.com/
company: QUODD Financial Information Services
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: acquired
ownership_note: Acquired by QUODD, announced 2023-02-16 (QUODD site); terms undisclosed
verify_after: null
founded: 2000
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, options, futures, fx, funds-etfs, corporate-bonds, multi-asset]
data_types: [prices-realtime, prices-historical, reference-data, fundamentals]
delivery: [api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Large API catalog (500+ endpoints) but now a QUODD unit; customers are brokers/wealth/fintech, no fund names found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Cloud market-data API catalog covering real-time, historical, reference and fundamental data across asset classes, now part of QUODD. Per QUODD's 2023-02-16 announcement, QUODD acquired Xignite, which it described as having more than 500 market data APIs covering millions of instruments, drawn from 150+ sources ([source](../../raw/sources/2026-12-11-xignite-quodd-acquisition.md)). Trade press gives a 2000 founding date (same file).

## Data & coverage

- Data types named by the acquirer: real-time, historical, reference and fundamental data.
- Trade coverage (Finovate, 2023-02) lists stock, options, futures, mutual fund, ETF, FX and bond prices.
- Coverage is described as "all asset classes" by the acquirer; per-asset depth, history length and point-in-time support are `unverified`.

## Delivery & access

- API-driven catalog with early cloud delivery, per the acquirer ([source](../../raw/sources/2026-12-11-xignite-quodd-acquisition.md)).
- As of 2026-12-11, xignite.com returns a 301 redirect to quodd.com, which does not mention Xignite. QUODD's current offer is programmatic access via the QX Marketplace and developer portal (QX Lookup, Query, Automate) ([source](../../raw/sources/2026-12-11-xignite-site-redirect-quodd.md)). Whether the Xignite APIs are still sold as a separate product is `unverified`.
- Pricing, free tier, latency and redistribution terms: `unverified`. QUODD's site says only "highly flexible pricing model" with no figures.

## AI readiness

Unverified. No MCP server or AI-use licence terms found; QUODD's page does not mention MCP.

## Traction

- Combined Xignite and QUODD reportedly serve 2,200+ companies (Finovate, 2023-02); QUODD alone claims 1,800+ institutions (company claim, 2026-12-11). Named QUODD clients: Addepar, Charles River, FIS, SoFi, Stocktwits, Wealthfront, Principal. These are not attributed to Xignite specifically.
- Xignite's customer base is described as brokerage, wealth management and fintech. No hedge-fund customers found. A WatersTechnology headline (2023-02-25) says QUODD executives eye hedge funds after the deal; the body is paywalled and was not read.

## Position

Established API vendor (about 23 years old at the 2023 deal) that sells to platforms and fintechs more than to funds. Since the QUODD acquisition it appears folded into QUODD's catalog and marketplace. Compare [Financial Modeling Prep](financial-modeling-prep.md) and [Intrinio](intrinio.md) for API-first alternatives.

## Flags

- Seed sheet (2026-12-11): "Acq. by QUODD (2023-02)". Confirmed by the acquirer's own announcement dated 2023-02-16; closing is stated as done ("QUODD acquired Xignite").
- Brand status unclear: xignite.com redirects to quodd.com. The page may need a rename or `status: defunct` for the brand if the product is retired.
- QUODD owner reported as NewSpring Holdings' Financeware (bought 2019, Finovate); single secondary source.

## Sources

- [QUODD announcement and trade coverage of the acquisition](../../raw/sources/2026-12-11-xignite-quodd-acquisition.md) (retrieved 2026-12-11)
- [xignite.com redirect and QUODD offer](../../raw/sources/2026-12-11-xignite-site-redirect-quodd.md) (retrieved 2026-12-11)

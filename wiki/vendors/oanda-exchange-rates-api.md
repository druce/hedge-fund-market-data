---
name: OANDA Exchange Rates API
slug: oanda-exchange-rates-api
kind: vendor
aka: []
website: https://developer.oanda.com/exchange-rates-api/
company: OANDA
parent_page: null
categories: [developer-apis]
subcategory: broker-fx-apis
listed: true
status: subsidiary
ownership_note: OANDA group owned by CVC Asia Fund IV from 2018; acquired by FTMO, closed 2025-12-01 (OANDA press release 2025-12-02)
verify_after: null
founded: unverified
hq: unverified
funding: Not applicable (unit of OANDA group; owner FTMO, price undisclosed)
hf_traction: unverified
asset_classes: [fx, commodities]
data_types: [prices-realtime, prices-historical]
delivery: [api, streaming-feed]
history_depth: Over 32 years (company claim, 2026-12-11)
latency: [real-time]
point_in_time: unverified
pricing_model: [subscription]
free_tier: 7-day trial key with unlimited quotes; no permanent free plan found
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Long-running FX rates source from a major FX group with published pricing; buy-side use only generic (hedge fund managers listed)
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Foreign-exchange rates API from OANDA, an FX broker and data group, delivering spot, historical, average and forward rates for over 200 currencies, commodities and precious metals. It is aimed mainly at corporate treasury, ERP and fintech integrations rather than trading desks.

## Data & coverage

- Over 38,000 currency pairs; rates for 200+ currencies, commodities and precious metals; rates from 100+ central banks ([product](../../raw/sources/2026-12-11-oanda-exchange-rates-api-product.md), 2026-12-11).
- Up to 96 historical fixings per day; average rates over daily to custom periods; forward rates and tick-level data are listed on the product page.
- History: "over 32 years" (company claim). Point-in-time handling and licensed-source methodology: not stated in sources read.

## Delivery & access

- REST (JSON, XML, CSV) over HTTPS with API key; real-time streaming bid/ask/mid via REST or FIX API per the product page. The pricing page states rates update every five seconds, with a "5 second spot" feature listed for Premium plus and above ([pricing](../../raw/sources/2026-12-11-oanda-exchange-rates-api-pricing.md)). The two statements are not reconciled in the sources.
- Plans (list prices, 2026-12-11): Lite $450/month or $4,850/year (100,000 quotes/month); Premium $840 / $9,000; Premium plus $1,160 / $13,500; Premium + Crypto $1,680 / $17,000; unlimited quotes above Lite. Custom plans via sales.
- Pre-built ERP integrations (Oracle, Microsoft, SAP, Sage Intacct listed). Not sold through any aggregator in the sources read.
- The legacy developer URL redirected to a different domain on 2026-12-11.

## AI readiness

- No MCP server or AI documentation found. Licence terms on LLM use, training, RAG and redistribution: not found (`unverified`).

## Traction

- Product page shows logos of PwC, Airbnb, FedEx, Amazon and Disney and lists "hedge fund managers" generically among users; no named hedge fund or asset manager found (2026-12-11).

## Position

Long-established FX rate source in [Developer APIs](../categories/developer-apis.md) with unusually deep history and a rate card that is published rather than quote-only. Its customers are mostly corporates and ERP users; evidence of buy-side research use is generic. Rated 3.

## Flags

- Per the seed sheet (2026-12-11): "Product of OANDA (ownership unverified)". Confirmed: CVC owned the group from 2018; FTMO completed its acquisition on 2025-12-01 per OANDA's own release ([ownership](../../raw/sources/2026-12-11-oanda-exchange-rates-api-ownership.md)). Deal is closed, so no pending flag.
- Update-frequency statements differ (real-time streaming vs five-second updates); latency set to real-time from the product page only.
- Pricing page monthly/yearly column assignment was inferred by the fetch tool from table order; the figures are consistent with a yearly discount.
- Founding year and HQ of the data unit not sourced.

## Sources

- [pricing page](../../raw/sources/2026-12-11-oanda-exchange-rates-api-pricing.md) (retrieved 2026-12-11)
- [product and developer pages](../../raw/sources/2026-12-11-oanda-exchange-rates-api-product.md) (retrieved 2026-12-11)
- [ownership: CVC and FTMO](../../raw/sources/2026-12-11-oanda-exchange-rates-api-ownership.md) (retrieved 2026-12-11)

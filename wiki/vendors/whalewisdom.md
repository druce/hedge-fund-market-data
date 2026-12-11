---
name: WhaleWisdom
slug: whalewisdom
kind: vendor
aka: []
website: https://whalewisdom.com
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: "Tennessee, US (per 2011 trade press)"
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [ownership-holdings, positioning]
delivery: [api, flat-files-sftp, excel-add-in, web-app]
history_depth: "13F data back to 2001 via API (Standard/Pro); free tier 2 years, per pricing page 2026-12-11"
latency: [periodic]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: "Free plan: past 2 years of 13F data, limited tools (2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Long-running 13F tracker (API since 2011) with API and FTP tiers; no named fund customers found; retail-leaning positioning.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Web platform, API and file feed for 13F institutional holdings, built to track and replicate what large money managers buy and sell, with screening, backtesting and fund-comparison tools on top.

## Data & coverage

Per the [homepage](../../raw/sources/2026-12-11-whalewisdom-homepage.md) and [pricing page](../../raw/sources/2026-12-11-whalewisdom-pricing.md) (2026-12-11): 13F holdings with fund performance, a stock screener, heat map, combined-holdings and overlap reports, and (Enterprise) Schedule 13D/G files. API history runs back to 2001 on paid plans; the free plan shows the past 2 years. Coverage is US 13F filers only. 13F data is quarterly and lagged by the filing regime. Point-in-time handling (restatement or amendment treatment) is unverified.

## Delivery & access

Web app, Excel Add-in, and a signed-request HTTP GET API returning JSON or CSV ([API help](../../raw/sources/2026-12-11-whalewisdom-api-help.md)). Documented limit: 20 requests per minute; Standard export limited to 50 filers per quarter. Plan quotas per the pricing page: Standard $90/quarter, 50 funds and 50 stocks per 90 days; Pro $150/quarter, 200 and 200; Enterprise by quote with "Unlimited 13F data through the API" and nightly FTP files for 13F and 13D/G. No trial accounts. No aggregator carriage found.

## AI readiness

No MCP server, LLM licence or AI-use clause found. The Terms of Use page was not retrievable (the /terms URL returned 404), so `redistribution` and `ai_use_terms` are unverified. Structured JSON/CSV API output is machine-readable.

## Traction

Unverified. No named hedge-fund or asset-manager customers found. The homepage targets individual investors; a 2011 [WatersTechnology](../../raw/sources/2026-12-11-whalewisdom-waterstechnology-2011.md) article said the API would appeal to smaller investment firms. Enterprise tier allows up to 5 team members per account.

## Position

One of the longest-running dedicated 13F tools (API announced mid-2011). Competes with [Fintel](fintel.md) and with building directly from [SEC EDGAR](sec-edgar-apis.md) filings; its added value is cleaned, linked holdings plus analytics. Positioning is retail-leaning with an institutional Enterprise tier.

## Flags

- Per the seed sheet (2026-12-11): "Independent (ownership unverified)". No ownership or company entity found in sources (homepage gives only a copyright notice; 2011 article names founder Daniel Collins); `status: independent` is provisional.
- Founding date, current headquarters, funding unsourced. Terms of Use not retrieved.
- Pricing is from the vendor page as retrieved 2026-12-11; the page has an Annual toggle whose prices were not captured.

## Sources

- [WhaleWisdom homepage](../../raw/sources/2026-12-11-whalewisdom-homepage.md) (retrieved 2026-12-11)
- [Pricing page](../../raw/sources/2026-12-11-whalewisdom-pricing.md) (retrieved 2026-12-11)
- [API help](../../raw/sources/2026-12-11-whalewisdom-api-help.md) (retrieved 2026-12-11)
- [WatersTechnology, 2011](../../raw/sources/2026-12-11-whalewisdom-waterstechnology-2011.md) (retrieved 2026-12-11)

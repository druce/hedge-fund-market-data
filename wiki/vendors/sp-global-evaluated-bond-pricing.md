---
name: S&P Global Evaluated Bond Pricing
slug: sp-global-evaluated-bond-pricing
kind: product
aka: ["S&P Global evaluated bond pricing", "IHS Markit bond pricing"]
website: https://www.spglobal.com/marketintelligence/en/mi/products/pricing-data-bonds.html
company: S&P Global
parent_page: sp-global
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of S&P Global Market Intelligence; heritage IHS Markit pricing business (IHS Markit-branded materials now redirect to spglobal.com, 2026-12-11)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [corporate-bonds, govt-bonds, munis, structured-credit]
data_types: [evaluated-pricing, reference-data]
delivery: [unverified]
history_depth: unverified
latency: [intraday, eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Scaled S&P/IHS Markit service, 2025 WatersTechnology award; no named hedge-fund users found, so capped at 3.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Evaluated-pricing service for corporate, sovereign, agency, municipal and securitized bonds, sold by S&P Global Market Intelligence and inherited from the IHS Markit pricing business. Banks, asset managers and other institutions use it for valuation, risk and compliance. The name "S&P Global Evaluated Bond Pricing" appears in the company's own 2024-10-31 press release ([source](../../raw/sources/2026-12-11-sp-global-evaluated-bond-pricing-marketaxess-release.md)); a trade-press article calls it S&P Global's "evaluated bond pricing service".

## Data & coverage

- Asset classes: corporate, sovereign, agency, municipal, money market and securitized bonds ([award article](../../raw/sources/2026-12-11-sp-global-evaluated-bond-pricing-waterstechnology-award.md), 2025-06-03).
- Size: the figures differ by source and date. S&P's 2024-10-31 release says "over 1.2 million Corporate, Sovereign and Municipal bonds"; WatersTechnology (2025-06-03) says more than 2.9 million bonds including securitized; the IHS Markit-branded brochure (undated, c. 2023) lists 200,000+ corporate/sovereign bonds in one panel and 1.2M+ bonds in another ([brochure](../../raw/sources/2026-12-11-sp-global-evaluated-bond-pricing-brochure.md)). Treat counts as marketing figures and ask for the current coverage file.
- Frequency: intraday and end-of-day pricing, with liquidity scoring and reference data offered alongside (award article; brochure).
- Methodology: evaluated prices; per the award article, data cleaning uses machine-learning thresholds on historical data, and S&P supplies methodology documents, back-testing reports and challenge statistics (relevant to SEC Rule 2a-5 fair-value work). The brochure promises direct access to pricing evaluators.
- MarketAxess CP+: announced 2024-10-31 as an input to the service (two-sided prices every 15 to 60 seconds, integration expected from H1 2025); a September 2025 S&P post, seen only through a search summary, says it is in place and municipals are next.
- Pricing also feeds indices such as iBoxx (brochure). History depth and point-in-time availability: unverified.

## Delivery & access

Sold directly by S&P Global Market Intelligence (`direct: "true"` on the basis that S&P itself markets and sells it; contract terms unverified). Datasets named "Fixed Income Pricing Suite" and "GSAC Bond Pricing" appear on the S&P Global Marketplace, but only their titles were readable, so delivery formats are unverified; the brochure refers only to "flexible delivery" and integration partners. Pricing is not published (assumed enterprise contract; unverified). Part of the [S&P Global](sp-global.md) bundle; category: [Fixed Income Pricing](../categories/fixed-income-pricing.md).

## AI readiness

Unverified. No API, MCP or LLM-use licence terms were found in cached sources.

## Traction

Won "Best evaluated pricing data provider" at the WatersTechnology Asia Awards 2025 (2025-06-03). The brochure says "some of the world's largest and most sophisticated banks and asset managers" use the data, without names. No named hedge-fund users found as of 2026-12-11.

## Position

Large-scale evaluated pricer alongside [Bloomberg](bloomberg.md) BVAL and other vendors in the category; the IHS Markit heritage gives it strength in thinly traded credit and securitized products per its own materials. Sold as a standalone data licence rather than only inside a terminal; compare coverage and price-challenge terms against peers before choosing.

## Flags

- Ownership (`company`, `parent_page`) from the curator's parent map; the IHS Markit heritage and redirect from ihsmarkit.com to spglobal.com are sourced, but the merger itself is not cached here.
- Website corrected 2026-12-11: the scaffolded URL (`.../solutions/products/evaluated-pricing`) returned 403 and could not be confirmed; `https://www.spglobal.com/marketintelligence/en/mi/products/pricing-data-bonds.html` is the target of a 301 from the IHS Markit product URL, but also returned 403 to our fetcher, so its text was not read.
- Coverage figures conflict across sources (1.2M vs 2.9M bonds); not reconciled.
- Name: "S&P Global Evaluated Bond Pricing" taken from the 2024-10-31 press release; the product page title was not read.
- Seed sheet (2026-12-11): "Product of S&P Global (NYSE: SPGI); URL unverified." URL now addressed above; NYSE listing not sourced here.
- Pricing model, history depth, point-in-time, redistribution and AI terms unverified.

## Sources

- [MarketAxess partnership release](../../raw/sources/2026-12-11-sp-global-evaluated-bond-pricing-marketaxess-release.md) (retrieved 2026-12-11)
- [WatersTechnology award](../../raw/sources/2026-12-11-sp-global-evaluated-bond-pricing-waterstechnology-award.md) (retrieved 2026-12-11)
- [Pricing data brochure](../../raw/sources/2026-12-11-sp-global-evaluated-bond-pricing-brochure.md) (retrieved 2026-12-11)

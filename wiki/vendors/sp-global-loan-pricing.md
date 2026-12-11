---
name: S&P Global loan pricing
slug: sp-global-loan-pricing
kind: product
aka: [S&P Global loan pricing (LPC / LCD)]
website: https://www.spglobal.com/marketintelligence/en/mi/products/pricing-data-loans.html
company: S&P Global
parent_page: sp-global
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: subsidiary
ownership_note: Product of S&P Global Market Intelligence; factsheet is IHS Markit-hosted but carries S&P Global Market Intelligence copyright (2023)
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [loans]
data_types: [evaluated-pricing, prices-historical, reference-data]
delivery: [web-app, api, flat-files-sftp, excel-add-in]
history_depth: "20+ years (company claim, 2024-07-09)"
latency: [intraday]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: S&P Global MI loan pricing, 650+ institutional clients (company claim), 60+ dealer desks; no named hedge-fund users found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Loan-pricing service giving bid-offer composite and evaluated prices, liquidity measures and analytics for leveraged loans, sold by S&P Global Market Intelligence. Contributor-based pricing is built from dealer quotes (60+ trading desks per the factsheet) and, since the 2024-07-09 expansion, supplemented by an evaluated method so each loan gets one price whether composite or evaluated ([press release](../../raw/sources/2026-12-11-sp-global-loan-pricing-expanded-release.md)). The scaffold's "LPC / LCD" label is not confirmed by these sources: neither mentions LPC or LCD (see Flags).

## Data & coverage

- Coverage: 6,000+ leveraged loan facilities globally in the 2023 factsheet; 6,700+ priced daily and 65,000+ facilities of reference data on the same sheet; "more than 8,000" leveraged loans in the 2024-07-09 release. Counts are company figures that differ by date ([factsheet](../../raw/sources/2026-12-11-sp-global-loan-pricing-factsheet.md)).
- Fields: bid-offer pricing, number of dealers quoting, quote size and average size, non-attributed view of underlying dealer quotes.
- Extras on the factsheet: return decomposition (price, interest, redemption, total) on 3,000 loans, sector curves, a model-pricing and yield calculator.
- History: "over twenty years" (company claim, factsheet and release). Point-in-time treatment: unverified.

## Delivery & access

Intraday updates (factsheet, 2023) through a web interface with download or export to Excel, SFTP, API, Price Viewer, S&P Capital IQ Pro or the WSO platform. Sold directly by S&P Global Market Intelligence (`direct: "true"` because S&P markets it itself); a "Loans Pricing" dataset also appears on the S&P Global Marketplace, but only its title was readable. Pricing is not published (unverified). Category: [CDS, Loans & Ratings](../categories/cds-loans-ratings.md); bundle context: [S&P Global](sp-global.md).

## AI readiness

Unverified. No MCP or LLM-use licence terms found; the factsheet's only terms are a generic no-reproduction notice.

## Traction

Factsheet (2023) claims 650+ institutional clients across buy side, sell side, trustees and fund administrators, and advisors; no names. The 2024 release targets portfolio managers, traders and risk managers and names no clients. No named hedge-fund users found as of 2026-12-11.

## Position

One of the few independent loan-pricing sources with dealer-quote transparency and 20-year history, per S&P's own material; sold standalone and inside Capital IQ Pro. Peer comparison (other loan pricers, Bloomberg) is not sourced here.

## Flags

- Ownership: factsheet carries S&P Global Market Intelligence copyright (2023) and the press release is from S&P, supporting `company`/`parent_page`; the factsheet is hosted on the legacy IHS Markit CDN, so heritage (IHS Markit or Loan Pricing Corporation) is unsourced.
- Scaffold website (`.../solutions/products/leveraged-loan-pricing`) returned 403 and is replaced by `.../mi/products/pricing-data-loans.html`, which appeared in search results as the product page but also returned 403 to our fetcher (text unread).
- "LPC / LCD" label unresolved: LCD (Leveraged Commentary & Data) is S&P's leveraged-finance news and analytics unit and is not shown to be this pricing product; LPC is not mentioned in cached sources. Whether LCD needs its own page is for the curator.
- Coverage counts conflict across dates (6,000 / 6,700 / 8,000+); not reconciled.
- Pricing model, point-in-time, redistribution, AI terms unverified.
- Seed sheet (2026-12-11): "Product of S&P Global (NYSE: SPGI); URL unverified." URL addressed above; NYSE listing not sourced here.

## Sources

- [Pricing Data - Loans factsheet](../../raw/sources/2026-12-11-sp-global-loan-pricing-factsheet.md) (retrieved 2026-12-11)
- [Expanded loan pricing press release](../../raw/sources/2026-12-11-sp-global-loan-pricing-expanded-release.md) (retrieved 2026-12-11)

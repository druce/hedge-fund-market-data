---
name: LSEG Pricing Service
slug: lseg-pricing-service
kind: product
aka: [LSEG Pricing Service (evaluated pricing)]
website: https://www.lseg.com/en/data-analytics/financial-data/pricing-and-market-data/fixed-income-pricing-data
company: London Stock Exchange Group (LSEG)
parent_page: lseg
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of LSEG (rebranded from Refinitiv; Refinitiv brand retired per LSEG, 2026-12-11)"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Aimed at asset managers and mutual funds per LSEG factsheet; no named funds found (2026-12-11)"
asset_classes: [govt-bonds, corporate-bonds, munis, structured-credit, loans, rates, cds]
data_types: [evaluated-pricing]
delivery: [flat-files-sftp, api, cloud-share, web-app]
history_depth: unverified
latency: [eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [lseg]
direct: "true"
rating: 4
rating_note: "LSEG evaluated pricing, 3M+ instruments, SOC1, 2a-5 packet; but no named buy-side customers found, so held at 4."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Evaluated-pricing service for fixed income, derivatives and bank loans, sold by LSEG (formerly the Refinitiv Pricing Service). It gives valuation prices for liquid and illiquid instruments and is aimed at asset managers, custodians, mutual funds, banks and accounting firms who need independent prices for NAV, risk and regulatory valuation. It is a distinct product from the [LSEG Workspace](lseg-workspace.md) desktop, which is not named as a delivery route for evaluated pricing on LSEG's product page.

## Data & coverage

- Scale: "over 3 million fixed income instruments, derivatives and bank loans" per LSEG's product page (2026-12-11); an older LSEG factsheet says "over 2.7 million" (date unverified). Both are vendor-stated.
- Asset classes: government, corporate and municipal debt, structured and exotic derivatives, bank loans, including hard-to-value and illiquid assets.
- Methodology: blends dealer quotes, trade prices and comparable-instrument data, adjusted for credit, liquidity and market risk; spreads are measured against curves built from at least five bonds per currency, rating or sector ([source](../../raw/sources/2026-12-11-lseg-pricing-service-fixed-income-page.md)). LSEG says methodologies align with FASB ASC 820 and IFRS 13 and describes an "open book" showing inputs, recipes and market observations.
- Controls: pricing controls audited and documented in a SOC1/ISAE 3402 report; clients can challenge prices through a price challenge and transparency portal ([source](../../raw/sources/2026-12-11-lseg-pricing-service-evaluated-pricing.md)).
- LSEG's broader fixed income page cites 9.7M active fixed income RICs, 3.1M daily instrument evaluations and 1,700 price contributors; these describe LSEG fixed income pricing data generally and may not be the evaluated service alone.
- Pricing timing/frequency and history depth: unverified.

## Delivery & access

- Delivered through the DataScope suite: DataScope Select (GUI), SFTP, REST API and cloud delivery. DataScope Select is the named channel; historical data via DataScope Select, Tick History REST API and the LSEG Data Library.
- Sold directly by LSEG; part of the [LSEG](lseg.md) bundle (`available_via: lseg`). Whether prices appear inside Workspace screens is unverified; the Workspace Curve Chart app shows yield curves from the broader fixed income data.
- Pricing: enterprise contract; no public price list. Free tier: none found.
- Licensing and redistribution terms: not stated on LSEG's pages (only general website terms). Unverified.

## AI readiness

No MCP server or LLM-specific terms found. Data comes as files and REST API, which suits programmatic use. AI/LLM use terms: unverified (not in cached sources). LSEG's 2025 article on the topic describes industry discussion of AI in pricing but not LSEG's own use.

## Traction

LSEG's factsheet names asset managers, custodian banks, mutual funds, investment banks, accounting firms and research providers as target users. A quarterly SEC Rule 2a-5 documentation packet (methodologies, FAQ, back-testing results) goes to existing customers, and LSEG says investment-adviser valuation committees are increasingly meeting evaluated-pricing vendors (2025-06-19) ([source](../../raw/sources/2026-12-11-lseg-pricing-service-2a5-and-rebrand.md)). LSEG's page shows a Waters Technology award graphic ("Best Buy-side Evaluated Pricing Service", 2025); not independently checked. No named hedge-fund customers found.

## Position

One of the established evaluated-pricing vendors for the buy-side, alongside [Bloomberg BVAL](bloomberg-bval.md) and S&P Global's evaluated pricing. Differentiator per LSEG: open-book inputs and loan/structured coverage. For a fund already on DataScope or LSEG feeds, buying direct is the natural route; funds on other terminals will likely use their incumbent vendor's pricing. See [Fixed Income Pricing](../categories/fixed-income-pricing.md).

## Flags

- Ownership (`company`, `parent_page`) now sourced to LSEG pages; the rebrand from Refinitiv is per LSEG.
- Coverage figures conflict by source: 3M+ (web page), 2.7M+ (older factsheet), 9.7M RICs (broader data page). Not reconciled.
- Per the seed sheet (2026-12-11): "Product of LSEG (LSE: LSEG)". LSEG listing not separately sourced here.
- Waters Technology award claim is a graphic on LSEG's page; unverified externally.
- Rating held at 4 because `hf_traction` has no named buy-side customers.

## Sources

- [LSEG evaluated pricing page](../../raw/sources/2026-12-11-lseg-pricing-service-evaluated-pricing.md) (retrieved 2026-12-11)
- [LSEG fixed income pricing data page](../../raw/sources/2026-12-11-lseg-pricing-service-fixed-income-page.md) (retrieved 2026-12-11)
- [Rule 2a-5 article, factsheet and rebrand](../../raw/sources/2026-12-11-lseg-pricing-service-2a5-and-rebrand.md) (retrieved 2026-12-11)

---
name: Bloomberg BVAL
slug: bloomberg-bval
kind: product
aka: []
website: https://www.bloomberg.com/professional/products/data/pricing-data/bval/
company: Bloomberg L.P.
parent_page: bloomberg
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: subsidiary
ownership_note: Product of Bloomberg L.P. (private); SEC order 2023-01-23 names Bloomberg Finance L.P., a subsidiary of Bloomberg L.P., as the BVAL provider
verify_after: null
founded: unverified
hq: New York, NY (Bloomberg L.P.)
funding: unverified
hf_traction: 'SEC order 2023-01-23: BVAL customers include "mutual funds, money managers, and hedge funds" (no funds named)'
asset_classes: [govt-bonds, corporate-bonds, munis, structured-credit, loans, rates, fx, cds, commodities, equities]
data_types: [evaluated-pricing, reference-data]
delivery: [terminal-desktop, api, flat-files-sftp]
history_depth: unverified
latency: [eod, intraday]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [bloomberg]
direct: 'true'
rating: 5
rating_note: Bloomberg-scale evaluated pricer; 1,300+ institutional clients incl. hedge funds per SEC order (2023); 2.7M securities.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Evaluated-pricing service for fixed income and OTC derivatives, run by Bloomberg as a product of [Bloomberg](bloomberg.md). BVAL (Bloomberg Valuation) produces daily and intraday evaluated prices and curves for bonds, loans and securitized products where exchange prices are thin or absent, and each price carries a BVAL Score showing how much market data supports it. It belongs to [Fixed Income Pricing](../categories/fixed-income-pricing.md). Bloomberg describes it as a sold service (paid subscriptions and licences) with 1,300+ institutional customers at the time of a 2023 SEC order ([SEC order](../../raw/sources/2026-12-11-bloomberg-bval-sec-order.md)).

## Data & coverage

- **Size:** "over 2.7 million securities" on Bloomberg's product page (undated, as served 2026-12-11); the SEC order of 2023-01-23 said "over 2.5 million"; WatersTechnology's 2022 award piece said 2.7 million and 100M+ data points processed daily. In 2010 the service priced roughly 80 to 85% of an estimated 2.5-3 million cash instruments ([product page](../../raw/sources/2026-12-11-bloomberg-bval-product-page.md); [Waters](../../raw/sources/2026-12-11-bloomberg-bval-waters-bst-2022.md)).
- **Fixed income:** government, sovereign and agency; IG and HY corporates and convertibles; CLOs; emerging markets; private placements; syndicated loans; defaulted bonds; agency and non-agency MBS, CMBS, ABS and international securitizations; municipals (tax-exempt, taxable, refunded, housing). Headline figures on the page: 1M+ securitized, 939K US municipals, 12K curves, and a 317K figure labelled "GSAC" (not defined on the page).
- **OTC derivatives valuation:** rates, FX, equities, commodities, credit, inflation and hybrids, plus BVOL volatility surfaces. Whether this sits under the BVAL brand or a sibling product is not clear from the page.
- **Methodology (SEC order, para 9):** a direct-observations algorithm (trades, executable levels and indicative quotes; quotes must be corroborated by at least two sources inside a time and price band), falling back to an observed-comparables algorithm. Evaluators can add a single data point through an Evaluator Input Tool.
- **BVAL Score:** defined by Bloomberg as "a proprietary measure showing the relative amount and consistency of market data used to generate each evaluated price". Thinly traded securities receive lower scores ([SEC order](../../raw/sources/2026-12-11-bloomberg-bval-sec-order.md)). The numeric scale and any cap are not stated in a cached source: unverified.
- **History depth, point-in-time:** unverified.

## Delivery & access

- Fixed income: Bloomberg Terminal, or an enterprise data feed. Derivatives: Terminal plus Bloomberg Data License, REST API or SFTP. Prices and curves come at predefined snapshot times, intraday, or on demand; 11 daily snapshots were cited in 2022 ([product page](../../raw/sources/2026-12-11-bloomberg-bval-product-page.md); [Waters](../../raw/sources/2026-12-11-bloomberg-bval-waters-bst-2022.md)).
- B-PIPE delivery of BVAL: not found in cached sources, unverified.
- Sold direct by [Bloomberg](bloomberg.md); no third-party channel confirmed.
- Pricing: not published. The SEC order says paid subscriptions and licences. Redistribution terms: unverified.
- Regulatory/audit use: the product page cites "internal governance and external audit requirements" and a SOC 1/2/3 control framework, but names no specific standard. No cached source ties BVAL to IFRS 13 or ASC 820 level classification; unverified. The SEC order notes registered funds and private funds use BVAL for NAV marks, and Bloomberg said in 2022 it planned a price transparency tool to help judge "readily available" quotes under SEC Rule 2a-5.

## AI readiness

Unverified. No cached source states terms on LLM, agent or RAG use of BVAL data; no MCP server found.

## Traction

- SEC order (2023-01-23): customers include mutual funds, money managers and hedge funds; 1,300+ financial institution customers; funds use BVAL prices for NAV ([SEC order](../../raw/sources/2026-12-11-bloomberg-bval-sec-order.md)).
- WatersTechnology BST Awards 2022: best buy-side evaluated pricing service; an unnamed tier-one asset manager praised its team. No named client is cached.
- Operating since at least 2010 (WatersTechnology, 2010-06-14).

## Position

One of the large evaluated-pricing providers alongside [S&P Global](sp-global.md) and [LSEG](lseg.md) offerings; its pull is the tie to the [Bloomberg Terminal](bloomberg-terminal.md) and Bloomberg security master. No cached source compares vendors, so relative share is unverified.

## Flags

- SEC cease-and-desist order, 2023-01-23 (settled, no admission): from at least 2016 to October 2022 Bloomberg did not disclose that a small fraction of thinly traded securities could be priced largely on one uncorroborated broker quote entered through the Evaluator Input Tool; $5M penalty; the order found no evidence prices were erroneous. Bloomberg published additional disclosures in October 2022.
- Coverage figures differ across sources and dates (2.5M in 2023 order, 2.7M on page), and the page's curve counts are not reconciled.
- Search-result snippets described a 1-10 BVAL Score scale; not confirmed in a cached source, so not stated here.
- Per the seed sheet (2026-12-11): "Product of Bloomberg L.P. (private)". Consistent with the SEC order.

## Sources

- [BVAL product page](../../raw/sources/2026-12-11-bloomberg-bval-product-page.md) (retrieved 2026-12-11)
- [SEC order, Release 33-11150](../../raw/sources/2026-12-11-bloomberg-bval-sec-order.md) (retrieved 2026-12-11)
- [WatersTechnology BST Awards 2022](../../raw/sources/2026-12-11-bloomberg-bval-waters-bst-2022.md) (retrieved 2026-12-11)

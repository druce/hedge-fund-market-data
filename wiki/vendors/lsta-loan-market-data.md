---
name: LSTA loan market data
slug: lsta-loan-market-data
kind: vendor
aka: []
website: https://www.lsta.org/
company: null
parent_page: null
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: 1995
hq: New York, NY
funding: unverified
hf_traction: unverified
asset_classes: [loans]
data_types: [evaluated-pricing, trade-reporting, index-data]
delivery: [flat-files-sftp, web-app]
history_depth: unverified
latency: [periodic, eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Loan-market trade association; source of record for secondary loan volumes and MTM prices; buy-side use unverified
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Trade-association publisher of syndicated-loan market statistics: secondary trading and settlement data, mark-to-market loan price files and loan index data. The Loan Syndications and Trading Association (LSTA) says it has worked with the corporate loan market since 1995 ([source](../../raw/sources/2026-12-11-lsta-loan-market-data-analysis-data.md)). It is a trade body, not a data vendor, so the data is a by-product of its standards and advocacy work. Several products are produced with partners ([LSEG](lseg.md) for pricing, [Morningstar](morningstar.md) for indices).

## Data & coverage

As of 2026-12-11 the LSTA Analysis & Data page lists ([source](../../raw/sources/2026-12-11-lsta-loan-market-data-analysis-data.md)):

- Historical Trade and Settlement data file (monthly): secondary loan trading volumes, price levels, liquidity metrics, settlement statistics. History start date not stated.
- Secondary Trading publication (monthly) and Secondary Trading/Settlement Study (quarterly).
- LSTA/LSEG Mark-to-Market pricing files (monthly and quarterly). The public quarterly file reportedly covers loans quoted by 5 or more broker/dealers ([source](../../raw/sources/2026-12-11-lsta-loan-market-data-mtm-pricing.md), search-summary level).
- Morningstar/LSTA Leveraged Loan 100 Index pricing file and historical index statistics (daily); Morningstar/LSTA Leveraged Loan Index publication (monthly).
- BSL market overview with chart data (monthly); private credit and covenant-trend publications.

Loan-level, portfolio-wide pricing is a separate LSEG LPC service distributed through LoanConnector, per LSEG pages summarised in the MTM source; not an LSTA product.

## Delivery & access

Publications and data files on lsta.org; the site says non-members can create a free account, but which files are free, member-only or paid is not stated. History start, file format and price are not stated; LSTA directs enquiries to connect@lsta.org. No API, feed or marketplace listing found, so `available_via` is empty. Related loan pricing detail sits in the [CDS, Loans & Ratings](../categories/cds-loans-ratings.md) category.

## AI readiness

Unverified. No licence or terms page for the data files was read; no AI, MCP or machine-readable delivery found.

## Traction

No named hedge-fund or asset-manager users found. LSTA says it represents buy-side and sell-side participants ([source](../../raw/sources/2026-12-11-lsta-loan-market-data-analysis-data.md)); LSEG says its MTM service reaches "hundreds of institutions" (company claim, summarised in the MTM source). Membership size and composition were not stated on pages read.

## Position

Reference source for loan market volume and quarter-end indicative prices, widely cited in trade press as the market's statistics provider (press citations seen in search results, not cached). It complements, rather than replaces, vendor evaluated pricing and the [LSEG](lseg.md) LPC service. Rated 4 on source-of-record status and multi-decade operation, held below 5 because buy-side adoption evidence and licensing terms are unverified.

## Flags

- Per the seed sheet (2026-12-11): "Non-profit trade association (member data)". Non-profit status is not stated on the pages read; `status: public-good` is a judgment (trade association) and should be confirmed.
- Access terms (free vs member vs paid) for each file unverified.
- MTM pricing details come from search-result summaries, not fully fetched pages; LSEG/LPC branding varies across sources.
- No page for LSEG LPC loan pricing was checked for whether it has its own wiki row.

## Sources

- [LSTA Analysis & Data, home and about pages](../../raw/sources/2026-12-11-lsta-loan-market-data-analysis-data.md) (retrieved 2026-12-11)
- [LSTA/LSEG mark-to-market pricing](../../raw/sources/2026-12-11-lsta-loan-market-data-mtm-pricing.md) (retrieved 2026-12-11)

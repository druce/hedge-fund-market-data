---
name: FINRA short interest
slug: finra-short-interest
kind: vendor
aka: []
website: https://www.finra.org/finra-data/browse-catalog/equity-short-interest
company: null
parent_page: null
categories: [securities-lending-flows]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [short-interest]
delivery: [web-app, flat-files-sftp, api]
history_depth: 'Five rolling years in the web grid and Equity API; historical CSV files for 2017-2026 on the files page; archive from 2014 is OTC-only (per FINRA catalog, 2026-12-11)'
latency: [periodic]
point_in_time: unverified
pricing_model: [free]
free_tier: 'Aggregate short interest published free of charge on finra.org (per FINRA filing SR-FINRA-2026-012); API fee page lists Public credential at $0 but shows no dataset-level price'
redistribution: 'display-only: site terms permit own non-commercial personal or professional use only; no copying or database building without FINRA consent; API terms bar redistribution and bulk-distributor use'
ai_use_terms: 'unverified: no AI/LLM clause found in the site or API terms retrieved'
available_via: []
direct: 'true'
rating: 4
rating_note: SRO source of record for US short interest; free, near-universal reference input; no named HF users sourced.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Twice-monthly aggregate short interest report for US exchange-listed and OTC equities, collected by FINRA from its member broker-dealers under Rule 4560 and published free on finra.org. It is the public source of record for short positions held at US broker-dealers, and the series that most commercial short-interest products repackage.

## Data & coverage

- **Coverage:** short positions in all exchange-listed and OTC equity securities ([catalog](../../raw/sources/2026-12-11-finra-short-interest-catalog.md)).
- **Per-security fields** (per FINRA's own filing, [SR-FINRA-2026-012](../../raw/sources/2026-12-11-finra-short-interest-terms-and-rule-filing.md)): settlement date, name, symbol, listing exchange or OTC, current aggregate short interest, change since the prior settlement date, plus FINRA-calculated average daily volume and days to cover. Corrections carry a revision flag and only the latest data is kept.
- **Cadence:** members report twice a month (positions as of the 15th and month-end settlement dates); FINRA publishes on the 7th business day after the settlement date, so the data lags positions by roughly a week and a half.
- **History:** five rolling years in the grid and API; CSV files for 2017-2026; an archive back to 2014 covers OTC securities only.
- **Point in time:** unverified. Only the latest revision is retained, which weakens point-in-time use.
- **Scope limit:** it is a gross short-position count at member firms, not securities lending or borrow-cost data. Positions held through arranged financings are not captured under current rules (the proposal below would add them).

## Delivery & access

Direct from FINRA: interactive web grid, downloadable CSV files, and the Equity / Consolidated Short Interest API on developer.finra.org. The catalog page states no price. The [API fee page](../../raw/sources/2026-12-11-finra-short-interest-catalog.md) lists $1,650 per month for Firm and Organization credentials and $0 for Public, with dataset-level access shown as "limited" for Equity and blank for Consolidated Short Interest, so what each credential gets for this dataset is unverified. No marketplace or aggregator channel was sourced, so `available_via` is empty.

## AI readiness

No AI or LLM clause was found in the [website Terms of Use or API Terms of Service](../../raw/sources/2026-12-11-finra-short-interest-terms-and-rule-filing.md). Machine-readable CSV and an API exist. The website terms limit use to non-commercial personal or professional use and bar scraping and database building from the site; the API terms bar redistribution, derivative works, competing products and bulk-distributor use. Commercial or model-training use therefore needs a written read of the terms or FINRA's consent: unverified.

## Traction

No named hedge-fund users were sourced. FINRA's filing describes the audience as investors, regulators and market participants, and says the free publication serves investors generally and retail investors in particular. Buy-side adoption is inferred only from the data being the public benchmark series; not sourced.

## Position

Free and authoritative, but slow (twice monthly, about seven business days of lag) and only gross short counts. Funds that need timelier positioning or borrow cost buy securities-lending datasets from vendors in [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md); many of those cite or repackage this series. FINRA has a pending proposal (SR-FINRA-2026-012) to move to weekly reporting with a one-business-day turnaround and publication five business days after settlement, and to add arranged-financing positions. Approval and effective date were not established as of 2026-12-11.

## Flags

- Per the seed sheet (2026-12-11): "Non-profit / SRO (free)". Confirmed that FINRA publishes the aggregate free (filing text); the API fee page is ambiguous on dataset-level access.
- Pending rule change SR-FINRA-2026-012 (weekly reporting): check the SEC outcome and any Regulatory Notice with the effective date.
- Contradiction to watch: the catalog and filing say the data is free, while the website terms restrict use to non-commercial personal or professional use and the API terms restrict redistribution. Commercial reuse rights are unclear.
- The 2014 archive is OTC-only per the files page; start of the full exchange-plus-OTC history is not stated.

## Sources

- [Catalog, files and API fee pages](../../raw/sources/2026-12-11-finra-short-interest-catalog.md) (retrieved 2026-12-11)
- [Terms, API terms and SR-FINRA-2026-012](../../raw/sources/2026-12-11-finra-short-interest-terms-and-rule-filing.md) (retrieved 2026-12-11)

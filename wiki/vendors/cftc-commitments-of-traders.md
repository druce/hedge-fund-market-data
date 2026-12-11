---
name: CFTC Commitments of Traders
slug: cftc-commitments-of-traders
kind: vendor
aka: []
website: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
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
funding: "government (US federal agency)"
hf_traction: unverified
asset_classes: [futures, options, commodities, fx, rates, equities]
data_types: [positioning]
delivery: [api, web-app]
history_depth: "Legacy report from 1986-01-15; Disaggregated and TFF from 2006-06-13; CIT supplement from 2006-01-03 (CFTC, 2026-12-11)"
latency: [periodic]
point_in_time: partial
pricing_model: [free]
free_tier: "Entire service is free (US government publication)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Source of record for US futures positioning; free and category-standard, but no named fund customers; weekly lag.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Weekly US government report of futures and options-on-futures positions by trader category, published by the Commodity Futures Trading Commission (CFTC). It breaks down each Tuesday's open interest for markets where 20 or more traders hold reportable positions ([source](../../raw/sources/2026-12-11-cftc-commitments-of-traders-about.md)). It is a free public-good source and the standard reference for futures positioning data.

## Data & coverage

Four reports, each in futures-only and futures-and-options-combined versions (as of 2026-12-11):

| Report | Trader categories | History from |
|---|---|---|
| Legacy | commercial, non-commercial, non-reportable | 1986-01-15 |
| Commodity Index Trader supplement | index traders | 2006-01-03 |
| Disaggregated | producer/merchant, swap dealers, managed money, other reportable | 2006-06-13 |
| Traders in Financial Futures (TFF) | dealers, asset managers, leveraged funds, other | 2006-06-13 |

Markets drop out of the report when reportable traders fall below 20. Classification relies on the business purpose traders self-report on CFTC Form 40; traders can be classified differently by commodity (not in TFF), and the CFTC does not publish individual classifications. Pre-1992-09-30 Legacy data is mid-month and month-end only, and the CFTC warns it may contain uncorrectable errors ([source](../../raw/sources/2026-12-11-cftc-commitments-of-traders-historical.md)).

## Delivery & access

- Weekly static reports and annual compressed historical files (text and Excel).
- Since October 2022, a public reporting environment at publicreporting.cftc.gov offers search, filter and download in CSV, RDF, RSS, TSV and XML; each report is a dataset with a machine-readable endpoint (the Legacy Futures Only dataset metadata responded at retrieval). Rate limits and terms of the endpoint: `unverified`.
- Email release notices via GovDelivery.
- Release: generally Friday 3:30 pm Eastern, with data as of the preceding Tuesday; holidays can shift it ([source](../../raw/sources/2026-12-11-cftc-commitments-of-traders-about.md)).
- Aggregator carriage: not sourced; `available_via` left empty. Commercial vendors commonly repackage COT series, but no cached source here shows it.

## AI readiness

Unverified. No licence or AI-use clause was found in cached sources. The data are structured tables with a machine-readable endpoint, but no MCP server or LLM-specific offering was found.

## Traction

Buy-side adoption is `unverified` as a named-customer matter: no fund case studies or customer lists exist for a free government dataset. Indirect evidence: the TFF "Leveraged Funds" category is described as typically hedge funds and other money managers, and the OFR Hedge Fund Monitor builds a consolidated series from TFF ([source](../../raw/sources/2026-12-11-cftc-commitments-of-traders-ofr-tff.md), secondary, from a search summary). The CFTC's public reporting environment story page showed 2,371,578 views at retrieval (all users, not only funds).

## Position

A source of record for positioning in US-listed futures, rather than a competitor to vendors. It is lagged (Tuesday data, Friday release), aggregated by category, and does not cover OTC or non-US markets, so funds use it as a sentiment/positioning input and vendors layer cleaned series and analytics on top. Compare [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md) peers for other flow and positioning sources.

## Flags

- Per the seed sheet (2026-12-11): "Government (free)". Confirmed: published free by a US federal agency.
- Historical data is not revised once published (CFTC FAQ), so series are effectively as-published; `point_in_time: partial` reflects that, with no explicit point-in-time database statement.
- Redistribution and AI-use terms not found; `unverified`.
- Hedge-fund traction is indirect only.

## Sources

- [CFTC COT about / FAQ](../../raw/sources/2026-12-11-cftc-commitments-of-traders-about.md) (retrieved 2026-12-11)
- [CFTC COT historical files and public reporting environment](../../raw/sources/2026-12-11-cftc-commitments-of-traders-historical.md) (retrieved 2026-12-11)
- [OFR Hedge Fund Monitor TFF note](../../raw/sources/2026-12-11-cftc-commitments-of-traders-ofr-tff.md) (retrieved 2026-12-11)

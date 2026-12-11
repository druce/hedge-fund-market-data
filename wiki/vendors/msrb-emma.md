---
name: MSRB EMMA
slug: msrb-emma
kind: vendor
aka: [MSRB EMMA (munis)]
website: https://emma.msrb.org/
company: null
parent_page: null
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: public-good
ownership_note: "Operated by the Municipal Securities Rulemaking Board, the municipal-securities SRO (per MSRB pages, retrieved 2026-12-11)"
verify_after: null
founded: unverified
hq: unverified
funding: n/a (public-good)
hf_traction: unverified
asset_classes: [munis]
data_types: [trade-reporting, prices-realtime, prices-delayed, prices-historical, filings, ratings, event-calendar]
delivery: [web-app, api, streaming-feed, flat-files-sftp]
history_depth: "Historical trade sets sold in 12-month blocks; sample reflects trades since July 2016 (per MSRB page, 2026-12-11)"
latency: [real-time, delayed, periodic]
point_in_time: partial
pricing_model: [free, subscription]
free_tier: "EMMA website free to the public; free use limited to individual investors, one item or small collections at a time, no resale"
redistribution: "redistribution-licensed: redistribution fee charged in addition to the standard subscription fee"
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Official muni disclosure/trade repository; fee-based feeds. No named hedge-fund users found, so hf_traction caps at 3."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Public repository and data service for US municipal securities, run by the Municipal Securities Rulemaking Board (MSRB), the sector's self-regulatory organization. EMMA (Electronic Municipal Market Access) holds official statements, continuing disclosures, trade price data from the Real-Time Transaction Reporting System (RTRS) and short-term rate data. It is free on the web; the MSRB sells computer-to-computer feeds and historical sets to dealers, data vendors and investors ([source](../../raw/sources/2026-12-11-msrb-emma-data-access-policy.md)).

## Data & coverage

EMMA comprises four services ([source](../../raw/sources/2026-12-11-msrb-emma-data-access-policy.md)):

- **Primary market disclosure:** official statements, preliminary official statements, advance refunding documents and amendments (public-service launch approved 2009 per MSRB notice 2009-22).
- **Continuing disclosure:** filings under SEC Rule 15c2-12 undertakings: audited financials and event notices such as rating changes and bond calls.
- **Trade price transparency:** dealer-reported municipal transactions from RTRS (inter-dealer and customer trades).
- **Short-term obligation rate transparency (SHORT):** rates and documents for auction rate securities and variable rate demand obligations.

Historical trade files are sold in consecutive 12-month sets; the sample reflects transactions reported since July 2016, and earlier years may differ in layout ([source](../../raw/sources/2026-12-11-msrb-emma-subscription-pricing.md)). Reporting is dealer-submitted trade records, not evaluated prices; for evaluated muni prices see [Fixed Income Pricing](../categories/fixed-income-pricing.md) peers. Point-in-time status is not documented beyond trade-date and modification/cancellation messages, hence `partial`.

## Delivery & access

Direct from the MSRB; it is a primary source. Paid products (fees as listed on the MSRB price list; trade fees reconfirmed on the MSRB page 2026-12-11, non-trade fees from a copy dated 2017-03-09):

| Product | Latency | Fee |
|---|---|---|
| Real-Time Transaction Data Subscription | real-time | $11,000 / year |
| Comprehensive Transaction Data Subscription | T+1, T+5, T+20 | $5,500 / year |
| Historical trade data | archival | $2,500 per 12-month set + $2,000 first-time fee |
| Academic historical (anonymized dealer IDs) | archival | $500 / year + $500 setup |
| SHORT real-time (ARS/VRDO) | real-time | $11,000 / year (2017 list) |
| Primary market disclosure real-time | real-time | $20,000 / year (2017 list) |
| Continuing disclosure real-time | real-time | $45,000 / year (2017 list) |

Historical sets for SHORT ($5,000), primary market ($10,000) and continuing disclosure ($22,500) are priced per 12-month period plus $2,000 one-time (2017 list). Subscribers need a CUSIP Global Services licence, a subscription agreement and, for real-time products, a subscriber access form ([source](../../raw/sources/2026-12-11-msrb-emma-subscription-pricing.md)).

The real-time trade feed is delivered through a secure web API, with a Replay File retrievable for at least 60 days; RTRS core hours are 7:00 a.m. to 7:00 p.m. ET (RTRS specification v6.5, February 2025). A subscriber file-retrieval web API also exists ([source](../../raw/sources/2026-12-11-msrb-emma-rtrs-spec-and-redistributors.md)). The free website is for individual investors, one item or a small set at a time; automated or bulk access is fee-based and redistribution carries an extra fee ([source](../../raw/sources/2026-12-11-msrb-emma-data-access-policy.md)).

Third-party route: ICE's developer catalog lists MSRB data (ICE Connect, Consolidated Feed, Consolidated History, Data API; history from January 2019). ICE has no vocab slug here, so `available_via` is empty. Academic access is also offered through WRDS.

## AI readiness

No MCP server or AI-specific licence clause found. Subscription data is delivered as XML/PDF streams and CSV historical files, which are machine-readable. The access policy bars resale or redistribution of free data and charges extra for redistribution, so LLM/RAG use beyond internal analysis would need MSRB agreement; the AI position itself is `unverified` ([source](../../raw/sources/2026-12-11-msrb-emma-data-access-policy.md)).

## Traction

As the MSRB's official system for municipal disclosure and dealer trade reporting, it is the primary source behind most muni trade data. No named hedge-fund or asset-manager subscribers were found in cached sources, so `hf_traction` stays `unverified`. Funding: n/a (public-good).

## Position

The authoritative free source for muni official statements, continuing disclosures and trade prints; commercial vendors such as ICE redistribute it. A fund that wants bulk or intraday trade data pays $11,000 a year for the real-time feed, far below terminal or evaluated-pricing costs, but must build ingestion and licence CUSIP identifiers. It gives trades, not evaluated prices, so it complements rather than replaces evaluated-pricing services. See [Fixed Income Pricing](../categories/fixed-income-pricing.md).

## Flags

- Per the seed sheet (2026-12-11): "Non-profit / SRO (free)". Partly contradicted: the website is free but computer-to-computer feeds, bulk and historical data are paid.
- Seed rating was 4; lowered to 3 because no buy-side adoption evidence was cached (`hf_traction: unverified` caps at 3).
- Non-trade fees ($20,000 / $45,000 / etc.) come from a price list copy dated 2017-03-09; current rates not confirmed.
- Only the cached ICE entry was confirmed as a redistributor; LSEG and Bloomberg redistribution not confirmed.
- `ai_use_terms`: no specific clause found; verify with MSRB subscription agreement.

## Sources

- [Subscription pricing and products](../../raw/sources/2026-12-11-msrb-emma-subscription-pricing.md) (retrieved 2026-12-11)
- [Data access fee policy and EMMA services](../../raw/sources/2026-12-11-msrb-emma-data-access-policy.md) (retrieved 2026-12-11)
- [RTRS specification and ICE listing](../../raw/sources/2026-12-11-msrb-emma-rtrs-spec-and-redistributors.md) (retrieved 2026-12-11)

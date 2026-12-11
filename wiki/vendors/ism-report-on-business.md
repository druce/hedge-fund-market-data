---
name: ISM Report On Business
slug: ism-report-on-business
kind: vendor
aka: ["ISM PMI Reports", "ISM Manufacturing PMI", "ISM Services PMI", "ROB"]
website: https://www.ismworld.org
company: "Institute for Supply Management"
parent_page: null
categories: [macro-economic]
subcategory: null
listed: true
status: public-good
ownership_note: "Not-for-profit association; no acquirer."
verify_after: null
founded: "1915 (ISM, per 2014 press release)"
hq: "Tempe, Arizona (dateline of 2014 release)"
funding: "not-for-profit association"
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [macro-economic]
delivery: [web-app]
history_depth: "from 1948 (historical files, per 2014 release)"
latency: [periodic]
point_in_time: unverified
pricing_model: [subscription]
free_tier: "Recent months free per 2014 release; current free window unverified"
redistribution: display-only
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Source of record for the US PMI, a market-moving monthly release; buy-side use inferred from coverage, not named funds.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Monthly survey-based purchasing-managers indexes for US manufacturing and services (the PMI and the Services/Non-Manufacturing index), published by the Institute for Supply Management (ISM). ISM describes itself as a not-for-profit educational association founded in 1915 ([source](../../raw/sources/2026-12-11-ism-report-on-business-subscription-2014.md)). The collective product is now called "ISM PMI Reports" and is also known as "Report On Business" or "ROB" (per Wikipedia, via [source](../../raw/sources/2026-12-11-ism-report-on-business-distribution-and-terms.md)).

## Data & coverage

- Manufacturing PMI and Services PMI diffusion indexes, with sub-indexes (for example new orders, employment, supplier deliveries, prices) and summaries. Index construction: percent "Better" plus half of percent "Same"; 50 means no change (Wikipedia, as cached).
- Historical files go back to 1948 (per the 2014 subscription release). The seed sheet's other details are not sourced.
- Revisions and vintages: `unverified`. A 2014 seasonal-adjustment error and revision is reported by Wikipedia; point-in-time availability is not documented in cached sources.

## Delivery & access

- Direct from ISM: the report is published on ismworld.org; historical data is sold by subscription (2014 price was expected to be $2,500 a year, as of 2014-02) with an online login. Current price is `unverified`.
- ISM's data-licensing offer names data/investment modeling, econometric modeling, historical data redistribution and third-party derivatives, via a contact form (search-result excerpt, not independently opened).
- Third-party carriers seen: Haver Analytics (USECON, SURVEYS), Moody's Analytics (mnemonic PMI.IUSA), and Thomson Reuters News Feed Direct (2012 article; "exclusive" then; current status unverified). A 2014 Bloomberg press release reportedly has ISM distributing directly through [Bloomberg](bloomberg.md), but bloomberg.com returned 403 and the claim rests on a search snippet, so `available_via` is left empty.
- Not on FRED: the St. Louis Fed removed all 22 ISM series on 2016-06-24 at ISM's request ([source](../../raw/sources/2026-12-11-ism-report-on-business-fred-removal.md)). See [FRED](fred.md).

## AI readiness

ISM site terms (as excerpted in search results) allow personal, non-commercial use only and bar creating, distributing or incorporating an index or portion of the reports without authorization. No AI-specific clause was found; `ai_use_terms` stays `unverified`. No MCP server or API was found.

## Traction

Hedge-fund use: `unverified` (no named funds found). Financial media coverage of the release is routine (Wikipedia lists WSJ, FT, MarketWatch, MNI, Bloomberg). Vendors including Haver and Moody's Analytics carry the series.

## Position

A primary source for US manufacturing and services activity surveys, and a widely followed monthly release. Competing or adjacent surveys: [S&P Global PMI](sp-global-pmi.md). Historical data is paywalled and restrictively licensed, so most buyers reach it through a macro-data vendor such as Haver or [Macrobond](macrobond.md) rather than from ISM directly (carriage by Macrobond is not confirmed here).

## Flags

- Per the seed sheet (2026-12-11): "Non-profit (Institute for Supply Management)". Confirmed by the 2014 ISM release.
- ismworld.org pages redirect fetchers to a login page; terms, release time, panel size and current pricing were not read from the primary pages (`unverified`).
- Bloomberg distribution (2014-08-05 press release) known only from a search snippet; Thomson Reuters/LSEG status after 2012 unverified.
- Latency set to `periodic` (monthly release, per Wikipedia and ISM naming); real-time feed latency not sourced.

## Sources

- [ISM historical-data subscription release, 2014](../../raw/sources/2026-12-11-ism-report-on-business-subscription-2014.md) (retrieved 2026-12-11)
- [FRED removal notice, 2016](../../raw/sources/2026-12-11-ism-report-on-business-fred-removal.md) (retrieved 2026-12-11)
- [Distribution and terms excerpts](../../raw/sources/2026-12-11-ism-report-on-business-distribution-and-terms.md) (retrieved 2026-12-11)

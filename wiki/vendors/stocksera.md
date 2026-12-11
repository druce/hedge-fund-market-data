---
name: Stocksera
slug: stocksera
kind: vendor
aka: []
website: https://stocksera.com/
company: null
parent_page: null
categories: [developer-apis]
subcategory: unofficial-scraped
listed: true
status: unverified
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities, options]
data_types: [sentiment, short-interest, insider-transactions, filings, alternative-data]
delivery: [api, python-sdk, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [free]
free_tier: Free account gives an API key (per PyPI usage note; no paid tier found), 2026-12-11
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 1
rating_note: Hobby alt-data app; stocksera.com now redirects to a for-sale page, last PyPI release 2022-03; no buy-side evidence.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Retail-oriented alternative-data aggregator and Python API client built around Reddit/WallStreetBets mentions, short volume, insider trades and government-official trades. It is an MIT-licensed open-source project by an individual developer (GitHub user guanquann), not a commercial data vendor, as far as the cached sources show ([GitHub README](../../raw/sources/2026-12-11-stocksera-github-readme.md)).

## Data & coverage

Per the README (2026-12-11), the app covers ticker pages (insider trades, news sentiment, Google Trends), options chains and max-pain, short volume, failures to deliver, borrowed shares, Reddit and Stocktwits trend tracking, Senate/House trading, ARK trades, macro indicators, IPOs and earnings. It states "more than 60 different alternative data" for retail investors. The data is pulled from third parties the README lists (Yahoo Finance, Finviz, Finnhub, FinancialModellingPrep, IBKR, Reddit, FINRA, SEC, Polygon, Stocktwits, Twitter, others); how each is accessed and whether those terms allow it is not stated. The PyPI client exposes calls such as `wsb_mentions` ([PyPI and site status](../../raw/sources/2026-12-11-stocksera-pypi-and-site-status.md)). History depth and update frequency: unverified.

## Delivery & access

- Python client `stocksera` on PyPI, latest 0.1.21 released 2022-03-27; a free API key came from an account on the pythonanywhere-hosted site.
- Web app, which can be self-hosted from the GitHub repo (local or Docker).
- On 2026-12-11 `stocksera.com` redirected to a GoDaddy for-sale page and `stocksera.pythonanywhere.com` returned HTTP 404, so the hosted API and app may no longer be reachable.
- Not distributed through any aggregator found.

## AI readiness

Unverified. Code is MIT-licensed; no data licence or LLM-use terms found, and the upstream sources carry their own terms.

## Traction

No named institutional customers or press found. The GitHub repo shows 803 stars and 130 forks (README capture, 2026-12-11), which indicates retail and hobbyist interest only.

## Position

A hobbyist social-sentiment and alt-data tool in the [Developer Market-Data APIs](../categories/developer-apis.md) category. It overlaps functionally with commercial sentiment feeds but offers no licence, SLA or provenance a fund could rely on. The project appears dormant (see Flags).

## Flags

- Per the seed sheet (2026-12-11): "Independent". Not sourced; the only identified owner is an individual developer.
- Possibly defunct: the primary domain redirects to a domain-for-sale page and the pythonanywhere host returns 404 (2026-12-11). Only a single fetch each; the GoDaddy page itself returned 403. Status left `unverified` rather than `defunct` until confirmed.
- URL difference: the seed README points to stocksera.pythonanywhere.com, the sheet to stocksera.com. Both observed as dead or parked on 2026-12-11.
- Data is re-sourced from third parties (including Reddit, Twitter, Yahoo) with unclear terms; redistribution rights unverified.

## Sources

- [GitHub README](../../raw/sources/2026-12-11-stocksera-github-readme.md) (retrieved 2026-12-11)
- [PyPI and site status](../../raw/sources/2026-12-11-stocksera-pypi-and-site-status.md) (retrieved 2026-12-11)

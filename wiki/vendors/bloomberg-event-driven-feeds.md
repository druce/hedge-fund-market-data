---
name: Bloomberg Event-Driven Feeds
slug: bloomberg-event-driven-feeds
kind: product
aka: []
website: https://professional.bloomberg.com/products/data/enterprise-catalog/event-driven-feeds
company: Bloomberg L.P.
parent_page: bloomberg
categories: [news-sentiment]
subcategory: institutional-newswires
listed: true
status: subsidiary
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [news, sentiment, event-calendar, corporate-actions, macro-economic]
delivery: [streaming-feed, flat-files-sftp, cloud-share]
history_depth: unverified
latency: [real-time, eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: Bloomberg-run machine-readable news and event feeds; parent scale, but no named buy-side customers or pricing sourced.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Machine-readable real-time news, news-analytics, economic-data and corporate-event feeds from Bloomberg, built for automated ("black box") trading and quant systems. It is a product line within Bloomberg's Data License enterprise catalog ([product page](../../raw/sources/2026-12-11-bloomberg-event-driven-feeds-product-page.md)), part of the [Bloomberg](bloomberg.md) bundle.

## Data & coverage

Per Bloomberg's page (retrieved 2026-12-11):

| Feed | What it carries |
|---|---|
| Textual News | Breaking news from 151 Bloomberg bureaus, "over 10,000 daily headlines and stories", plus third-party web and social content, with company/topic/people metadata |
| News Analytics | Story- and company-level scores: sentiment, novelty, readership heat, social velocity |
| Global Macroeconomic Indicators (ECO) | Economic, central bank and industry datasets |
| EcoNext | Low-latency delivery path for key economic data |
| Corporate Events Calendar (EVTS) | About 300,000 event notifications, 48,000+ companies, 100+ countries; dates predicted up to a year ahead |
| Corporate Actions Calendar (CACS) | 50 corporate-action types across millions of instruments |

In March 2026 Bloomberg expanded its Real-Time News Feeds with "tickerised" versions (company, security and macro-theme targeting) and a News Insights component that aggregates news at entity level ([Hedgeweek](../../raw/sources/2026-12-11-bloomberg-event-driven-feeds-hedgeweek-2026.md), secondary). Whether News Insights and the tickerised feeds are the same product as the catalog's Event-Driven Feeds is not stated. History depth: unverified.

## Delivery & access

- Described as real-time and machine-readable. EcoNext is available in Equinix Secaucus data centers (NY2, NY4, NY5, NY6) with a stated "within milliseconds" latency; no latency figure is given for the other feeds.
- End-of-day packages of Textual News and News Analytics are available through Bloomberg Data License, via the Terminal and major cloud providers (Hedgeweek, 2026-03-05).
- Wire format, API and protocol details are not on the page; a claim of multicast distribution and XML output rests on a search snippet and is unverified.
- Purchase is through a Bloomberg specialist ("Contact a Specialist" form); eligibility, pricing and contract terms are not published. Delivery through other aggregators: none sourced. See [Bloomberg](bloomberg.md) for the Data License and B-PIPE channels.

## AI readiness

Unverified. The feeds are machine-readable and pre-scored (sentiment, novelty), which suits model input, but no cached source states licence terms for LLM, agent or training use, or for redistribution.

## Traction

No customers are named on Bloomberg's page or in the trade-press report. Bloomberg says the feeds can plug into automated market-making, event-driven and quantitative trading systems (Hedgeweek, 2026-03-05), which describes intended use, not adoption. `hf_traction` stays unverified.

## Position

A first-party news and event feed from the largest terminal vendor, aimed at systematic users, competing with other machine-readable news and event-data suppliers in [News & Sentiment Feeds](../categories/news-sentiment.md). Its main advantage, from the sources, is Bloomberg's own newsroom (151 bureaus) as the content base and the ability to buy it inside an existing Bloomberg relationship. Rated 4 on the parent's scale and the product's institutional positioning; the lack of named customers, pricing and latency figures keeps it below 5.

## Flags

- Ownership (`company`, `parent_page`) follows the curator's parent map; [Bloomberg](bloomberg.md) cites ownership sources. Seed note "Product of Bloomberg L.P. (private)" is consistent with them.
- Bloomberg's own press release (bloomberg.com) returned HTTP 403; the March 2026 expansion rests on Hedgeweek. The claimed 8-11 ms speed gain and multicast/XML delivery are from search snippets only (unverified).
- Relationship between the catalog's "Event-Driven Feeds" and the "Real-Time News Feeds" expansion, and whether Data License or B-PIPE is required, is unsourced.
- Hedge-fund customers, pricing, history depth and licence terms not found.

## Sources

- [Event-Driven Feeds product page](../../raw/sources/2026-12-11-bloomberg-event-driven-feeds-product-page.md) (retrieved 2026-12-11)
- [Hedgeweek on Real-Time News Feeds expansion](../../raw/sources/2026-12-11-bloomberg-event-driven-feeds-hedgeweek-2026.md) (retrieved 2026-12-11)
- [Enterprise catalog](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md) (retrieved 2026-12-11; earlier cache, used by the parent page)

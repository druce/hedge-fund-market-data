---
name: Dow Jones Newswires
slug: dow-jones-newswires
kind: product
aka: [Dow Jones Newswires / Factiva]
website: https://www.dowjones.com/
company: News Corp
parent_page: news-corp
categories: [news-sentiment]
subcategory: institutional-newswires
listed: true
status: subsidiary
ownership_note: 'Dow Jones segment of News Corp (Nasdaq: NWSA/NWS), per FY2025 10-K, 2025-06-30'
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: Hedge fund managers named as target audience for the algo feed (WatersTechnology, 2007-03); 10-K says Newswires is an input to automated trading (FY2025); no named funds found
asset_classes: [unverified]
data_types: [news]
delivery: [unverified]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 4
rating_note: Source-of-record newswire, algo-trading input, News Corp segment; no named hedge-fund customers found, so not 5
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Real-time business and financial newswire from Dow Jones, the Dow Jones segment of News Corp. Per News Corp's FY2025 10-K, it "distributes real-time business news, information, analysis, commentary and statistical data" to financial professionals and investors, publishes on average over 17,000 items a day, and "is also used as an input for algorithms supporting automated trading" (as of 2025-06-30). It sits alongside Factiva, the archive/search product, which the 10-K treats separately; the seed sheet row pairs the two ("Dow Jones Newswires / Factiva"). Parent: [News Corp](news-corp.md). Category: [News & Sentiment Feeds](../categories/news-sentiment.md).

## Data & coverage

- Content: business and financial news, analysis, commentary and statistical data; Dow Jones reporting including The Wall Street Journal and Barron's is cited on the ICE catalogue page (2026-12-11).
- Volume: over 17,000 news items a day on average (10-K, FY2025).
- Machine-readable tagging: a 2007 trade-press article describes an XML "Elementized News Feed" with machine-readable tags for quant models; current product naming and tag set are `unverified`.
- Factiva: about 1.1 million activated users as of 2025-06-30 (10-K); Factiva coverage and licensing are not researched here.

## Delivery & access

- Delivery formats, latency figures, history depth and point-in-time handling are `unverified` from current sources. The 10-K says "real-time" for the service; no measured latency was found.
- ICE lists Dow Jones Newswires in its developer catalogue and shows the ICE Consolidated Feed as carrying news (2026-12-11); the page does not state that Newswires is delivered on that feed. ICE is not an `available_via` vocabulary value, so it is not recorded in frontmatter.
- Dow Jones sells direct; pricing is `unverified`. dowjones.com and newscorp.com blocked the fetcher.

## AI readiness

Unverified for Newswires specifically. News Corp says it licenses content "for use by generative artificial intelligence" platforms (10-K, consumer products section) and that its professional information business "faces increasing competition from a variety of AI-powered platforms and services." No Newswires-specific AI-use terms were found.

## Traction

- Per the 10-K, Newswires serves financial professionals and investors and is used as an algorithmic trading input (FY2025). No named hedge-fund customers were found.
- The 2007 algo-feed launch article named hedge fund managers among the intended users; no customers named.

## Position

Established newswire from a listed publisher, used as a source of record and as an automated-trading input. Competes in [News & Sentiment Feeds](../categories/news-sentiment.md) with institutional newswires and NLP/sentiment vendors. Rated 4 rather than 5 because buy-side adoption evidence found is generic, not named.

## Flags

- Ownership confirmed from News Corp's FY2025 10-K (see sources); scaffold flag cleared.
- Per the seed sheet (2026-12-11): "Product of News Corp (Nasdaq: NWSA)". Confirmed by the 10-K (listed as NWSA and NWS).
- Seed row bundles Newswires with Factiva; one page covers both, with Factiva detail unresearched. Curator may want a split.
- Algo-feed evidence is from 2007; current API/feed products unverified.

## Sources

- [News Corp FY2025 10-K extract](../../raw/sources/2026-12-11-dow-jones-newswires-news-corp-10k.md) (retrieved 2026-12-11)
- [ICE catalogue and 2007 algo-feed article](../../raw/sources/2026-12-11-dow-jones-newswires-ice-catalog-and-algo-feed.md) (retrieved 2026-12-11)

---
name: Reuters News via LSEG
slug: reuters-news-via-lseg
kind: product
aka: [Reuters News via LSEG (Machine Readable News)]
website: https://www.lseg.com/
company: London Stock Exchange Group (LSEG)
parent_page: lseg
categories: [news-sentiment]
subcategory: institutional-newswires
listed: true
status: subsidiary
ownership_note: Product of LSEG; Reuters content supplied under a 30-year agreement with Thomson Reuters that began in 2018 (Thomson Reuters/LSEG release, 2023-01-17).
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [news, sentiment]
delivery: [streaming-feed, api, flat-files-sftp, terminal-desktop, mcp-server]
history_depth: Reuters news archive from 1996; news analytics from 2003 (LSEG, 2026-12-11)
latency: [real-time]
point_in_time: 'yes'
pricing_model: [enterprise]
free_tier: unverified
redistribution: non-display
ai_use_terms: 'unverified: licences cover programmatic internal use incl. algorithmic trading; no LLM/RAG clause found'
available_via: [lseg]
direct: 'true'
rating: 4
rating_note: Exclusive Reuters distributor for finance; MRN sold for algo/event trading; no named fund customers found, so 4 not 5.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---


## What it is

Machine-readable newswire feed carrying Reuters news plus third-party newswires, sold by LSEG for algorithmic and event-driven use. The product family (per the [LSEG news page](../../raw/sources/2026-12-11-reuters-news-via-lseg-mrn-product.md)) comprises a textual news service, news analytics, a news archive and Headlines Direct, a headline-only low-latency feed. Part of the [LSEG](lseg.md) bundle.

## Data & coverage

- Reuters: "2,600 journalists reporting from 200 worldwide locations, generating 4m stories each year", plus "scores of third-party newswires and exchanges" (LSEG, 2026-12-11). Developer docs cite 10,000+ sources in product and 7,000 via API ([developer terms](../../raw/sources/2026-12-11-reuters-news-via-lseg-developer-terms.md)). Languages: unverified.
- Archive: Reuters history back to 1996; news analytics (sentiment, relevance, novelty; premium adds significance and readership) back to 2003 for 40,000+ companies, focused on equities and commodities/energy.
- Text Analytics metadata is listed with partners Exponential Technology and MarketPsych.

## Delivery & access

- Streaming, request-response API and bulk files, JSON. Headlines Direct uses binary multicast messages delivered at the New York trading centre. Real-time delivery is stated "in milliseconds"; no numeric latency SLA found.
- LSEG states news is delivered via "direct feeds, APIs, MCP connectors and LSEG Workspace". Desktop access is through LSEG Workspace.
- Carried by [LSEG](lseg.md); sold direct by LSEG. Whether MRN is on Snowflake or Databricks marketplaces: unverified (LSEG's marketplace releases do not mention it).
- Pricing: no public price; treated as enterprise (unverified detail).

## AI readiness

LSEG offers MCP connectors for news and GenAI features (Super Summaries, Company News Briefs) per its news page; licensing terms for these are not stated. Developer docs describe feeds licensed mainly for "programmatic internal end uses" (algorithmic trading, risk, surveillance); standard licences "do not permit distribution or redistribution"; other uses need separate licences. No LLM, RAG or training clause found: `ai_use_terms` stays unverified. Archive is described as point-in-time ("30 years of long point-in-time streamed news data"), useful for backtesting.

## Traction

`hf_traction` unverified: LSEG positions machine-readable news on its hedge-fund solutions page for strategy development and portfolio risk but names no hedge-fund customers there or on the MRN page (2026-12-11). Reuters is the dominant financial wire and LSEG says it is the exclusive provider of Reuters news to the financial community under a 30-year agreement from 2018 ([Thomson Reuters/LSEG release](../../raw/sources/2026-12-11-reuters-news-via-lseg-reuters-agreement.md), 2023-01-17).

## Position

Rated 4: category-defining source of record (exclusive Reuters finance distribution, 30-year archive), but no named buy-side adopters found, so held below 5. Competes with [Dow Jones Newswires](dow-jones-newswires.md) and [Bloomberg Event-Driven Feeds](bloomberg-event-driven-feeds.md) as institutional newswire feeds; sentiment is offered as metadata rather than a separate NLP vendor.

## Flags

- Ownership: Reuters content is supplied by Thomson Reuters under a long-term agreement; the product is sold by LSEG (parent map confirmed by LSEG news page, 2026-12-11).
- Seed sheet said "Product of LSEG"; consistent with sources.
- Contract terms from a search summary of a Thomson Reuters 2018 Form 40-F ($325M minimum annual payment) were not opened; not used in the page body.
- Latency figures, pricing, languages, marketplace availability: unverified.

## Sources

- [LSEG MRN and news pages](../../raw/sources/2026-12-11-reuters-news-via-lseg-mrn-product.md) (retrieved 2026-12-11)
- [LSEG developer portal terms](../../raw/sources/2026-12-11-reuters-news-via-lseg-developer-terms.md) (retrieved 2026-12-11)
- [Thomson Reuters / LSEG news agreement release](../../raw/sources/2026-12-11-reuters-news-via-lseg-reuters-agreement.md) (retrieved 2026-12-11)

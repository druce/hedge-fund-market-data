---
name: The Fly
slug: the-fly
kind: vendor
aka: []
website: https://thefly.com/
company: TipRanks
parent_page: null
categories: [news-sentiment]
subcategory: institutional-newswires
listed: true
status: acquired
ownership_note: Acquired by TipRanks Ltd.; announced 2023-01-04 with close expected Q1 2023 (PR Newswire); TipRanks itself said it acquired The Fly in January 2023 (2023-08-15). Exact close date not sourced.
verify_after: null
founded: 1998
hq: Summit, NJ (per search summary of directory listings; PR says New Jersey)
funding: unverified
hf_traction: 'Company-claim only: TipRanks CEO says it serves thousands of portfolio managers and data companies incl. Bloomberg (2023-08-15); RavenPack redistributes its content (2016-10); no named funds'
asset_classes: [equities]
data_types: [news, kpis, event-calendar, broker-research]
delivery: [web-app, api]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [subscription]
free_tier: 7-day free trial of Premium (homepage, 2026-12-11)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Newswire since 1998 redistributed by data vendors, but fund customers are company-claimed only; retail-leaning owner.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Real-time equity news service from Theflyonthewall.com Inc. (d/b/a The Fly), covering analyst actions, earnings, events and other items that move stocks, published as short text headlines. It has operated since 1998 and has been owned by TipRanks since January 2023. Sold as a web subscription, with a News API for qualified professional accounts.

## Data & coverage

Per the owner's release, staff monitor analyst notes, press releases, SEC filings, newspapers, blogs, social media and trading-desk sources ([acquisition](../../raw/sources/2026-12-11-the-fly-tipranks-acquisition.md)). The site also offers KPI data gathered manually from investor-relations materials and updated within minutes of an earnings release, screeners, earnings and events calendars, and Street Research ([FAQ](../../raw/sources/2026-12-11-the-fly-faq-products.md)). A 2016 integration into RavenPack covered analyst ratings, earnings surprises, insider trading and M&A news, with an archive described as nearly 20 years deep by RavenPack's CEO ([RavenPack](../../raw/sources/2026-12-11-the-fly-ravenpack.md)). Current archive depth and point-in-time handling: unverified.

## Delivery & access

Web app subscription, billed monthly or annually (20% annual discount; price amounts on a separate page not retrieved), with possible multi-user discounts above 20 users. A News API is available "for qualified professional accounts" and custom content integrations on request, via support@thefly.com ([FAQ](../../raw/sources/2026-12-11-the-fly-faq-products.md)). Fly Cast audio runs 8 AM to 4:30 PM ET on trading days. Format, protocol and latency figures for the API are not documented publicly: unverified. TipRanks says Bloomberg is among its data-company customers (company claim); no Bloomberg, FactSet or LSEG listing was sourced, so `available_via` is empty.

## AI readiness

No MCP server or LLM-use terms found. Terms of Use were linked but not retrieved: unverified.

## Traction

TipRanks' CEO describes the service as serving "thousands of portfolio managers" and some of the largest data companies, including Bloomberg (2023-08-15; company claim, not independently verified) ([TipRanks](../../raw/sources/2026-12-11-the-fly-tipranks-acquisition.md)). RavenPack agreed in 2016 to provide The Fly content to its clients ([RavenPack](../../raw/sources/2026-12-11-the-fly-ravenpack.md)). No named hedge fund customers found.

## Position

An established, text-first equity newswire now under a retail-investor platform owner. For a fund it is a secondary or complementary headline source, mainly reached through the web app or a negotiated News API, or through intermediaries such as RavenPack. Compare [Benzinga APIs](benzinga-apis.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent; unverified". Contradicted: the owner's release says TipRanks agreed to acquire it (2023-01-04) and TipRanks later said it had acquired it (2023-08-15). Close date not sourced.
- Deal price is reported inconsistently in press (about $15 million per Calcalist; not disclosed per the release and MediaPost); not recorded as fact.
- Whether the Bloomberg relationship (TipRanks CEO claim) is a current Terminal or Data License listing is unverified.
- HQ town comes from directory listings via search results, not opened; treat as unverified beyond "New Jersey".

## Sources

- [TipRanks acquisition and CEO message](../../raw/sources/2026-12-11-the-fly-tipranks-acquisition.md) (retrieved 2026-12-11)
- [FAQ and homepage](../../raw/sources/2026-12-11-the-fly-faq-products.md) (retrieved 2026-12-11)
- [RavenPack integration](../../raw/sources/2026-12-11-the-fly-ravenpack.md) (retrieved 2026-12-11)

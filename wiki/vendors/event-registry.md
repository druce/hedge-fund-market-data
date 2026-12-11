---
name: Event Registry
slug: event-registry
kind: vendor
aka: [Event Registry / NewsAPI.ai]
website: https://newsapi.ai/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: low-cost-news-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: '2017 (secondary source: CB Insights, company slide deck)'
hq: Ljubljana, Slovenia
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [news, sentiment]
delivery: [api, python-sdk, mcp-server]
history_depth: Archive since 2014 (paid plans); free plan last 30 days
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, usage, subscription]
free_tier: 2,000 tokens one time, last 30 days only (2026-12-11)
redistribution: 'display-only: no resale or redistribution of raw data; headlines, short excerpts and links allowed; derived work owned by customer'
ai_use_terms: 'permitted: AI processing incl. third-party providers if they do not retain data to train their models'
available_via: []
direct: 'true'
rating: 3
rating_note: Multi-year news-analytics API, public pricing, 1000+ claimed customers; no hedge-fund customer named.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

News-analytics API and monitoring platform that aggregates articles from publishers worldwide and tags each with entities, topics, sentiment and event clusters. NewsAPI.ai is the API product of Event Registry, a Ljubljana company. Buyers are developers and analysts who want a low-cost, enriched news feed rather than an institutional newswire.

## Data & coverage

Per the vendor (2026-12-11): 150,000+ publishers, 50+ languages, "1M+" articles a day, archive searchable back to 2014. Each article carries disambiguated entities, a taxonomy of "5,000+ topics", sentiment from -1 to +1, and grouping of articles into events with counts by language and publisher. Content is described as available "just minutes after it has been published online". Point-in-time handling and licensed-versus-scraped mix of sources are unverified. All figures are company claims.

## Delivery & access

REST API with official Python and Node.js SDKs, plus a hosted MCP server. Sold direct; no aggregator listing sourced. Self-serve token pricing (2026-12-11): free 2,000 tokens one time (last 30 days only); paid plans from $90/month (5,000 tokens) to $3,000/month (500,000 tokens), custom above that. A last-30-days search costs 1 token, archive searches 5 tokens per year covered, event searches 5 tokens; unused tokens do not roll over; overage optional at $0.015 per token. See [plans](../../raw/sources/2026-12-11-event-registry-newsapi-plans.md).

## AI readiness

Hosted MCP server and SDKs are offered. Terms ([terms](../../raw/sources/2026-12-11-event-registry-terms.md)) allow processing with AI systems, including third-party providers, provided they do not retain the data to train their own models; training the customer's own models is not expressly addressed. Derived work (models, summaries, classifications) belongs to the customer. Raw data may not be resold or redistributed.

## Traction

Company claims "1000+ companies and institutions"; logos shown include Spotify, IBM, Accenture, Bloomberg, BBVA, World Bank Group, BASF (logo wall, not verified use cases). No hedge fund or asset manager named. The company offers an "Investment Intelligence" solution and ESG monitoring, with no financial clients named. Funding: secondary sources say it began in 2017 with Google funding as a Jozef Stefan Institute spin-off; amounts unverified. See [overview](../../raw/sources/2026-12-11-event-registry-newsapi-overview.md).

## Position

A low-cost news API competing with developer-tier news feeds rather than institutional newswires or NLP/sentiment vendors. Its distinguishing features are multilingual breadth, event clustering and a public price list. Funds needing licensed, low-latency or point-in-time news would look at institutional newswires; this suits research prototyping and alternative-signal work. See [News & Sentiment](../categories/news-sentiment.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent; unverified". Independence is not sourced beyond the company describing itself as operator of the product; status set to independent on that basis.
- Founding year and HQ rest on secondary sources (CB Insights, slide deck), not the company site.
- Latency is "minutes after publication" per the company; not mapped to a vocab value.
- No hedge-fund use evidenced; rating held at 3 for that reason.
- Source licensing (what share of the 150,000 publishers are licensed versus scraped) unverified.

## Sources

- [NewsAPI.ai / Event Registry overview](../../raw/sources/2026-12-11-event-registry-newsapi-overview.md) (retrieved 2026-12-11)
- [Plans and token pricing](../../raw/sources/2026-12-11-event-registry-newsapi-plans.md) (retrieved 2026-12-11)
- [Terms of service](../../raw/sources/2026-12-11-event-registry-terms.md) (retrieved 2026-12-11)

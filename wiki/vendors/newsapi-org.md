---
name: NewsAPI.org
slug: newsapi-org
kind: vendor
aka: []
website: https://newsapi.org/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: low-cost-news-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [unverified]
data_types: [news]
delivery: [api]
history_depth: Up to 5 years of search on paid plans, 1 month on free plan (pricing page, 2026-12-11)
latency: [delayed, real-time]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: 'Developer plan: 100 requests/day, 24-hour delay, dev/testing only'
redistribution: 'display-only: no public release of data or republishing copyrighted material (terms, 2026-12-11)'
ai_use_terms: 'unverified: terms do not mention AI or ML'
available_via: []
direct: 'true'
rating: 2
rating_note: Real, widely used developer news API with public pricing; no named buy-side customers found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Low-cost REST API for searching and retrieving news article metadata and snippets from sources across the web. It is a self-serve developer product, separate from [Event Registry / NewsAPI.ai](event-registry.md), which has a similar name but is a different service.

## Data & coverage

Endpoints are Everything, Top headlines and Sources; results can be filtered by language. Number of sources and countries is not stated in the docs. No plan returns full article text; results carry a URL to the article. Enterprise adds an extended source library and 20 extra data points per article ([docs and terms](../../raw/sources/2026-12-11-newsapi-org-docs-terms.md), [pricing](../../raw/sources/2026-12-11-newsapi-org-pricing.md), 2026-12-11).

## Delivery & access

HTTP REST API. Plans as of 2026-12-11: Developer free (100 requests/day, 24-hour delay, 1 month search, dev/testing only); Business $449/month (250,000 requests/month, real-time, 5-year search); Advanced $1,749/month (2M requests/month, 99.95% uptime SLA); Enterprise by quote with on-premise option. No aggregator listing found.

## AI readiness

The terms do not mention AI or machine-learning use. They bar public release of the data and republishing copyrighted material. Whether storing results to build a model corpus is allowed is unclear (caching is not addressed); treat as unverified.

## Traction

No named hedge-fund or asset-manager customers found in searches on 2026-12-11. Unverified.

## Position

A cheap prototyping and headline-monitoring feed for developers. Snippets only and a free tier that bans internal use put it below institutional newswires and NLP/sentiment vendors in [News & Sentiment](../categories/news-sentiment.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent; unverified". Ownership, founder, HQ and funding remain unsourced; status `independent` is the scaffold default pending a source.
- Name collision with [Event Registry / NewsAPI.ai](event-registry.md): separate products; do not merge.

## Sources

- [Pricing](../../raw/sources/2026-12-11-newsapi-org-pricing.md) (retrieved 2026-12-11)
- [Docs and terms](../../raw/sources/2026-12-11-newsapi-org-docs-terms.md) (retrieved 2026-12-11)

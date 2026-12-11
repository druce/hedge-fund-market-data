---
name: Marketaux
slug: marketaux
kind: vendor
aka: []
website: https://www.marketaux.com/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: low-cost-news-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified (site says hosted in the UK, terms under UK law; a third-party listing says Vancouver, Canada)
funding: unverified
hf_traction: unverified
asset_classes: [equities, funds-etfs, commodities, futures, fx, crypto]
data_types: [news, sentiment]
delivery: [api]
history_depth: No archive length stated; entity-stats lookback windows from 7 days (minute) to 10 years (quarter/year) per docs, 2026-12-11
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: 'Free plan: 25 requests/day, 3 articles per request (pricing page, 2026-12-11)'
redistribution: 'display-only: terms license content for personal, non-commercial use; commercial use only if endorsed'
ai_use_terms: 'unverified: terms do not mention AI, ML or training'
available_via: []
direct: 'true'
rating: 2
rating_note: Low-cost news and sentiment API with tiered plans; no named customers, terms restrict to personal use.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

News API that tags financial articles with entities and sentiment scores, sold by self-serve subscription from a free tier to custom plans. The company says it covers 80+ markets, 5,000+ sources and 30+ languages. Nothing on the site names customers or the company behind it.

## Data & coverage

- **Content:** global financial news, with each article tagged to entities (stocks, indices, ETFs, commodities, mutual funds, futures, currencies, crypto). Company claims: 80+ markets, 5,000+ sources, 30+ languages, 200,000+ entities tracked "every minute" ([pricing and home page](../../raw/sources/2026-12-11-marketaux-pricing.md)).
- **Sentiment:** per-entity `sentiment_score` (average over highlighted text) and per-highlight sentiment, range -1 to +1; `match_score` for entity relevance ([documentation](../../raw/sources/2026-12-11-marketaux-documentation.md)).
- **Entity stats:** intraday and aggregated sentiment/volume time series and trending entities, on Standard plans and above.
- **History:** no archive length stated. Stats lookback is 7 days at minute level up to 10 years at quarter/year level. Pagination caps at 20,000 articles per query.
- Point-in-time handling: unverified.

## Delivery & access

REST API returning JSON; raw HTTP examples in six languages, no official SDKs (docs, 2026-12-11). Daily request caps by plan: Free 25, Basic 2,500, Standard 10,000, Pro 25,000, Pro 50K 50,000; custom plan adds a custom SLA. Plans also cap articles per request (3 to 100). Prices listed 2026-12-11: Basic $29, Standard $49, Pro $99, Pro 50K $199 per month, about 20% less billed annually (the page's monthly/annual labels appear swapped in one view). Sold direct; no aggregator channel found. Latency: no statement in the docs.

## AI readiness

JSON API with pre-computed sentiment; no MCP server found and no AI-specific product. The terms are silent on AI, ML and training use, so `ai_use_terms` stays unverified ([terms](../../raw/sources/2026-12-11-marketaux-terms.md)).

## Traction

No named customers, no hedge-fund or asset-manager evidence found on the vendor's site or in search (2026-12-11). Third-party API directories list it; that shows availability, not buy-side use.

## Position

Competes in the low-cost news API tier, where it offers entity-tagged news and sentiment at a published price ladder. Its terms restrict content to personal, non-commercial use unless endorsed, which a fund would need to clear in writing before production use. Institutional newswires and NLP vendors are the contrast cases in [News & Sentiment](../categories/news-sentiment.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent; unverified". Status `independent` is the working label; no ownership source found and no legal entity named on the site.
- Contradiction: a third-party listing gives a free plan of 100 requests/day and HQ in Vancouver; the vendor's pricing page says 25/day and the terms say UK hosting and law. Vendor page used; HQ left unverified.
- Source licensing of the underlying articles is not described; redistribution and commercial rights need written confirmation.

## Sources

- [pricing and home page](../../raw/sources/2026-12-11-marketaux-pricing.md) (retrieved 2026-12-11)
- [API documentation](../../raw/sources/2026-12-11-marketaux-documentation.md) (retrieved 2026-12-11)
- [terms](../../raw/sources/2026-12-11-marketaux-terms.md) (retrieved 2026-12-11)

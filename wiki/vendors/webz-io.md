---
name: Webz.io
slug: webz-io
kind: vendor
aka: [Webhose, Webhose.io]
website: https://webz.io/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: low-cost-news-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2014 (secondary sources, unverified)
hq: 'Israel (city unverified: sources say Bnei Brak or Tel Aviv)'
funding: unverified
hf_traction: SESAMm (fintech) named as an example user in Webz.io marketing, not confirmed on a fetched page; no fund named (2026-12-11)
asset_classes: [multi-asset]
data_types: [news, alternative-data]
delivery: [api]
history_depth: Archive "over a decade" claimed; up to 10 years on High Volume/OEM plans; limited on Free/Scale (2026-12-11)
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, usage, enterprise]
free_tier: $5 free credits per month, no card, Search and Open Web APIs, limited history (2026-12-11)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Multi-year web-data API with public usage pricing; named customers are media monitors, no hedge fund named.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Web-data API provider that crawls news, blogs, forums, reviews and dark-web sources and returns them as structured, searchable feeds. Formerly Webhose. Its core buyers are media-monitoring, cybersecurity and AI companies; finance is a marketed use case, not the main business.

## Data & coverage

Per the vendor (2026-12-11): open, deep and dark web content, "millions of web sources", with news, blogs, forums, reviews and archived content going back "over a decade". Structured metadata and filtering are offered. Finance-specific enrichment (entity tagging to tickers, sentiment scores) is not described in the sources read: unverified. Licensed versus scraped source mix and point-in-time handling are unverified. See [overview](../../raw/sources/2026-12-11-webz-io-overview.md).

## Delivery & access

API access (Search, Answers and bulk Data Feed endpoints). Sold direct; no aggregator listing sourced. Pricing (2026-12-11): free plan with $5 monthly credits; pay-as-you-go per call and per result (Search API $0.001 per call plus $0.0005 per result; Answers $0.005-$0.008 per call); custom High Volume/OEM plans with archive up to 10 years. Free and Scale plans have "limited" history. See [pricing](../../raw/sources/2026-12-11-webz-io-pricing.md).

## AI readiness

Positioned for AI use: News Answers returns answers with citations, search is semantic, and the vendor names "AI and data platforms embedding external web data into their own products or foundation models" as ideal customers. No MCP server found. Licence terms on AI/LLM use, training and redistribution were not retrievable (the terms-of-service URL tried returned 404); the vendor points to sales for licensing. Unverified.

## Traction

Named testimonials are Isentia, AFTRDRK and Mention, all monitoring or media-intelligence firms; Mention says Webz.io data supports "key financial insights in real time" but gives no detail. Webz.io marketing names SESAMm, a fintech selling AI-based investment signals, as an example user in finance; this came from search snippets and was not confirmed on a fetched page. No hedge fund or asset manager is named. A finance white paper and webinar exist. Founding and HQ come from secondary sources only. Funding unverified. See [background](../../raw/sources/2026-12-11-webz-io-company-background.md).

## Position

A general-purpose web-data API with a free entry tier, closer to a raw alternative-data and news-crawl input than to an institutional newswire or an NLP/sentiment vendor. Compare [Event Registry](event-registry.md) for a similar developer-tier news API. Funds wanting licensed, point-in-time, ticker-tagged news would look elsewhere; this fits research prototyping and AI/RAG data pipelines. See [News & Sentiment](../categories/news-sentiment.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent; unverified". No owner or acquirer found in sources read; status set to independent on that basis (absence of evidence).
- HQ conflict in secondary sources (Bnei Brak vs Tel Aviv); founding year conflicts at data aggregators (2006, 2010, 2014). The about-us page returned 404.
- AI/redistribution terms not retrieved; terms page needs a manual check.
- SESAMm relationship unconfirmed on a fetched page.

## Sources

- [overview](../../raw/sources/2026-12-11-webz-io-overview.md) (retrieved 2026-12-11)
- [pricing](../../raw/sources/2026-12-11-webz-io-pricing.md) (retrieved 2026-12-11)
- [background](../../raw/sources/2026-12-11-webz-io-company-background.md) (retrieved 2026-12-11)

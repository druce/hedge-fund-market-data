---
name: Accern
slug: accern
kind: vendor
aka: []
website: https://www.accern.com/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: nlp-sentiment-analytics
listed: true
status: acquired-pending
ownership_note: 'Wand AI acquired Accern per LinkedIn page title and Wand blog (snippet); close date unsourced (seed: 2025-02)'
verify_after: 2027-03-11
founded: 2013-2014 (sources conflict)
hq: New York, NY
funding: $37.8M-$42.3M total per profile snippets (conflicting, unverified)
hf_traction: 'Markets Media (c. 2016-17): some of the largest hedge funds use its feed, none named; Datarade (2026-12-11) names Allianz, IBM, Jefferies as customers'
asset_classes: [equities]
data_types: [news, sentiment]
delivery: [api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 2
rating_note: Early NLP-sentiment vendor with older hedge-fund use claims; acquired by small agent company 2025, current data product unclear.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

News and sentiment analytics vendor, founded in New York in 2013-2014, that sold sentiment, impact and reliability scores derived from public news and blogs to hedge funds and asset managers, and later repositioned as a no-code NLP and RAG platform for financial services. Per LinkedIn and Wand AI's blog, it was acquired by Wand AI, an agent-software company (see Flags).

## Data & coverage

Older listings describe scores for news and blog articles tied to equities, with a stated five years of history for backtesting (undated listing snippets, not re-verified). Markets Media (c. 2016-17) said the platform scanned about 20 million sites and 5 million articles a day (company claim). Current dataset coverage: unverified. See [sources](../../raw/sources/2026-12-11-accern-product-and-buyside.md).

## Delivery & access

Older listings describe a REST API with original article URLs. A Datarade profile (unclaimed, auto-generated, 2026-12-11) lists AWS Data Exchange, Snowflake, Google Cloud Analytics Hub and Azure Synapse integrations; this is not confirmed by a vendor source, so `available_via` is left empty. In 2024-10 Accern announced a move to Microsoft Azure and Azure Marketplace onboarding. Pricing is not published.

## AI readiness

The 2024-10-08 press release describes a no-code NLP model builder and a retrieval-augmented generation system. No MCP server or licence terms on LLM use found. Unverified.

## Traction

- Markets Media (c. 2016-17): "some of the largest hedge funds" use the data feed; no fund named.
- Datarade (2026-12-11, unclaimed listing): customers named Allianz, IBM, Jefferies.
- Funding per profile snippets: $37.8M to $42.3M, sources conflict (recorded, not scored). Investors named: Fusion Fund, Mighty Capital, Shasta Ventures, Tribe Capital.
- No recent buy-side adoption evidence found.

## Position

Early entrant in machine-learning news sentiment for quants, a space now served by larger newswires and NLP vendors (see [News & Sentiment Feeds](../categories/news-sentiment.md)). Since 2024 its messaging has shifted from signals to enterprise NLP tooling, and the 2025 acquisition by an agent company leaves the future of the sentiment data feed unclear.

## Flags

- Acquisition: LinkedIn lists "Accern (Acquired by Wand AI)", and a Wand AI blog post titled "Wand AI acquires Accern" appears in search, but the blog body could not be opened and no date or terms were retrieved. Seed sheet says 2025-02; Dealroom snippet says closed 2025-02. Treated as `acquired-pending` until a primary source (Wand release) is read.
- Founding year conflicts: 2013 (Markets Media) vs 2014 (LinkedIn).
- Whether the sentiment data product is still sold post-acquisition: unverified.
- Rating reflects thin current evidence of buy-side use.

## Sources

- [Acquisition and company profile](../../raw/sources/2026-12-11-accern-acquisition.md) (retrieved 2026-12-11)
- [Product, delivery and buy-side claims](../../raw/sources/2026-12-11-accern-product-and-buyside.md) (retrieved 2026-12-11)

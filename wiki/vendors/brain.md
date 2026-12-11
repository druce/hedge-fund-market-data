---
name: Brain
slug: brain
kind: vendor
aka: [Brain (Brain Sentiment Indicator)]
website: https://braincompany.co/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: nlp-sentiment-analytics
listed: true
status: independent
ownership_note: Ownership not stated on the company site (2026-12-11); seed sheet says independent
verify_after: null
founded: unverified
hq: Milan, Italy
funding: unverified
hf_traction: unverified
asset_classes: [equities, fx, commodities, crypto]
data_types: [sentiment, news, alternative-data]
delivery: [api]
history_depth: BSI from August 2016 on the QuantConnect US-equity dataset; ~5 years in trial
latency: [eod]
point_in_time: unverified
pricing_model: [unverified]
free_tier: 'trial: ~5 years history for a subset of BSI assets, or 30 days of daily reports on request (2026-12-11)'
redistribution: unverified
ai_use_terms: unverified
available_via: [bloomberg, snowflake-marketplace]
direct: 'true'
rating: 2
rating_note: Real NLP sentiment/signal dataset on many marketplaces; no named buy-side clients or scale evidence found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Provider of NLP-based news sentiment indicators and machine-learning stock signals, based in Milan, Italy. Its flagship is the Brain Sentiment Indicator (BSI), which scores the "mood" of financial news per asset using NLP and LLMs. Buyers are quant and systematic investment managers who want a ready-made sentiment or ranking factor.

## Data & coverage

- Brain Sentiment Indicator: over 10,000 global stocks, sectors, currencies, commodities and crypto, per the company site (2026-12-11). On QuantConnect the US-equity version covers 4,500 stocks, starts August 2016, daily, 7- and 30-day scores from -1 to +1.
- Other datasets: ML Stock Ranking (large US and European stocks, 2-21 day return horizons), Language Metrics on filings and earnings call transcripts (6,000+ US stocks), Wikipedia Page Views, Combined Sentiment, Risk On/Risk Off signals, crypto ML signals, thematic baskets.
- Point-in-time status is not stated in the sources read. Update frequency beyond "daily" is unverified.

## Delivery & access

Delivered through a customizable software platform; a Datarade listing (auto-generated, not managed by Brain) mentions S3 bucket and REST API. Brain's site lists distribution through [Bloomberg](bloomberg.md), [Snowflake Marketplace](snowflake-marketplace.md), AWS Data Exchange, Datarade, Crux Informatics, QuantConnect and Tiingo. Pricing is not published (contact for rates; license model per marketplace listing unverified). Trial offered (see frontmatter).

## AI readiness

Sentiment and topic scores are produced with NLP and LLMs, but no MCP server, SDK or licence terms on LLM/agent use, training or RAG were found. Unverified.

## Traction

No customers are named on the company site; the target is stated as investment management firms. QuantConnect hosts the dataset (a use case is highlighted on the site). No hedge-fund names found. Funding unverified.

## Position

A small specialist among sentiment vendors; useful as a cheap factor input if already on QuantConnect, Snowflake or Bloomberg. Compare with other NLP sentiment vendors in [News & Sentiment](../categories/news-sentiment.md). Buy direct for the broader dataset set or via a marketplace for convenience.

## Flags

- Per the seed sheet (2026-12-11): "Independent (Milan, Italy)". HQ confirmed by the company site; independence not sourced.
- Founding year (2016) appears only in a search summary, not an opened source: left `unverified`.
- Datarade lists FactSet Marketplace and Intrinio integrations; not confirmed on Brain's own site, so not in `available_via`.
- Whether Brain is available on Nasdaq Data Link: not found.

## Sources

- [Brain company homepage](../../raw/sources/2026-12-11-brain-homepage.md) (retrieved 2026-12-11)
- [QuantConnect BSI dataset and Datarade notes](../../raw/sources/2026-12-11-brain-quantconnect-bsi.md) (retrieved 2026-12-11)

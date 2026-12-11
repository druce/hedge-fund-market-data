---
name: Databricks Marketplace
slug: databricks-marketplace
kind: aggregator
aka: []
website: https://www.databricks.com/product/marketplace
company: null
parent_page: null
categories: [terminals-platforms]
subcategory: null
listed: false
status: independent
ownership_note: "Distribution channel operated by Databricks, Inc. (private); company facts not researched"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [fundamentals, estimates, filings, transcripts, commodity-prices, tick-order-book, alternative-data]
delivery: [cloud-share]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "false"
rating: 3
rating_note: Cloud-share channel with LSEG and S&P listings but no named buy-side buyers, no pricing, and a Databricks-account prerequisite.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Cloud data marketplace operated by Databricks, through which data providers distribute datasets, ML models, notebooks and applications to users on the Databricks platform, using Delta Sharing / OpenSharing. For a fund it is a delivery channel into an existing Databricks lakehouse, not a data source. Its salience to hedge funds depends on whether the fund already runs Databricks.

## Datasets available

Wiki vendors with sourced Databricks Marketplace availability (as of 2026-12-11):

| Wiki page | What is shown on Databricks | Evidence |
|---|---|---|
| [S&P Global Energy / Platts](sp-global-platts.md) | Platts market-data packages (crude, refined, gas and power, LNG, coal, metals, agriculture and more) | S&P page, listing named ([source](../../raw/sources/2026-12-11-sp-global-platts-databricks-ice-listings.md)) |
| [S&P Capital IQ Pro](sp-capital-iq-pro.md) (via [S&P Global](sp-global.md)) | Capital IQ Pro datasets (financials, estimates, filings, transcripts, transactions, sustainability) via Delta Sharing; release says viewable on the Databricks Marketplace, 2025-05-28 | [source](../../raw/sources/2026-12-11-databricks-marketplace-sp-global-listing.md) |
| [LSEG](lseg.md) | Lipper Fund Data & Analytics, Cross Asset Analytics, Quantitative Analytics Database, Tick History; Filings and Pricing & Reference Data planned | [source](../../raw/sources/2026-12-11-databricks-marketplace-lseg-listing.md) |
| [BMLL](bmll.md) | Databricks delivery added 2026-04 per trade press; marketplace listing page not opened | [BMLL page](bmll.md) |
| [SafeGraph](safegraph.md) | Databricks named among integrations; listing not confirmed | [SafeGraph page](safegraph.md) |

Providers named on the Databricks product page but without a wiki page of their own here, or not confirmed: FactSet and Moody's appear as "featured providers" ([product page](../../raw/sources/2026-12-11-databricks-marketplace-product-page.md)); see [FactSet](factset.md) and [Moody's](moodys.md), where specific datasets are unverified. Also listed there: Dun & Bradstreet, AccuWeather, Crunchbase, Epsilon.

## Data & coverage

No catalogue of its own: coverage is whatever providers list. Financial content visible in the sources spans fundamentals, estimates, filings, transcripts, fund data, tick history and energy price assessments. Listings can also carry models, notebooks, dashboards and apps, often with sample data and prebuilt notebooks for evaluation ([product page](../../raw/sources/2026-12-11-databricks-marketplace-product-page.md)). Provider count: unverified (the page gives only a "20,000 users" reach claim).

## Delivery & access

Data is shared in place via Delta Sharing (rebranded OpenSharing on the product page); S&P says licensed users can query live data "without the need for data ingestion". Consumers need Databricks; S&P documentation per a search snippet describes a Databricks-to-Databricks model requiring an account (unverified, snippet only). Pricing is set by each provider; the product page lists none, and trials are offered. Compare [Snowflake Marketplace](snowflake-marketplace.md). Buying the same data direct from the vendor or via [LSEG](lseg.md) or [S&P Global](sp-global.md) remains an option.

## AI readiness

Marketplace listings can include ML models and notebooks. LSEG's release ties its Databricks delivery to AI apps and agents (Agent Bricks) ([source](../../raw/sources/2026-12-11-databricks-marketplace-lseg-listing.md)). Licence terms for LLM use are set per provider and were not found: unverified.

## Traction

No named hedge fund or asset manager using the marketplace was found. The LSEG release names Databricks customers (Block, Comcast, Conde Nast, Rivian, Shell), none of them buy-side data buyers. Databricks claims more than 20,000 organizations on its platform (company claim, 2025-09-23).

## Position

A secondary channel for funds that already run Databricks: it removes ingestion work for providers that support it. For most funds it is less established than direct feeds or [Snowflake Marketplace](snowflake-marketplace.md); the large vendors treat it as one more distribution route, not a primary product. Rated 3: real channel with major named providers, but no buy-side adoption evidence found.

## Flags

- Per the seed sheet: unverified aggregator page, no further seed claims.
- [FactSet](factset.md): Databricks Marketplace listing remains unverified (conference session page only); the product page names FactSet as a featured provider, but no dataset list was found.
- Launch date, provider count and fees not found.
- BMLL and SafeGraph `available_via` entries rest on weaker evidence than the S&P and LSEG ones (see their pages). The `available_via` of LSEG and S&P Capital IQ Pro pages is not set to `databricks-marketplace` yet; main session to decide.
- Product page uses both "Delta Sharing" and "OpenSharing"; treated as the same standard here per the page's wording (not independently confirmed).

## Sources

- [Databricks Marketplace product page](../../raw/sources/2026-12-11-databricks-marketplace-product-page.md) (retrieved 2026-12-11)
- [LSEG listing and release](../../raw/sources/2026-12-11-databricks-marketplace-lseg-listing.md) (retrieved 2026-12-11)
- [S&P Global Capital IQ Pro release](../../raw/sources/2026-12-11-databricks-marketplace-sp-global-listing.md) (retrieved 2026-12-11)
- [S&P Global Energy datasets on Databricks](../../raw/sources/2026-12-11-sp-global-platts-databricks-ice-listings.md) (retrieved 2026-12-11)

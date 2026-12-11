---
name: Snowflake Marketplace
slug: snowflake-marketplace
kind: aggregator
aka: []
website: https://www.snowflake.com/en/product/features/marketplace/
company: null
parent_page: null
categories: [terminals-platforms]
subcategory: null
listed: false
status: unverified
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [fundamentals, estimates, ratings, entity-data, reference-data, corporate-actions, risk-factors, tick-order-book, commodity-prices, macro-economic, sentiment, alternative-data]
delivery: [cloud-share]
history_depth: "Set per listing; no catalogue-level depth"
latency: [unverified]
point_in_time: unverified
pricing_model: [free, usage]
free_tier: "Free and limited-trial (1-90 days) listing types exist; availability set per provider (Snowflake docs, 2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "false"
rating: 3
rating_note: Many financial providers listed, but no named buy-side buyers and a Snowflake-account prerequisite.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Cloud data marketplace operated by Snowflake, through which data providers list datasets, data services, Native Apps and SaaS that customers access inside their own Snowflake account. For a fund it is a delivery channel into an existing Snowflake warehouse, not a data source: the content is whatever each provider chooses to list. Its salience depends on whether the fund already runs Snowflake.

## Datasets available

Wiki vendors whose pages source a Snowflake Marketplace listing or Snowflake delivery (as of 2026-12-11). Strength of evidence varies and is stated per row; the evidence lives on the linked vendor page.

| Wiki page | What is shown | Evidence |
|---|---|---|
| [Axioma](axioma.md) | Equity model suite and global fixed income model, listed from 2025-10-21; Trading Horizon model announced 2026-01-07 | [release](../../raw/sources/2026-12-11-axioma-snowflake-trading-horizon.md) |
| [BMLL](bmll.md) | Order-book history across 120+ venues, 10 years, T+1, into Snowflake Native Tables (BMLL page; also a Snowflake investor in BMLL per company about page) | BMLL page; [BMLL page](bmll.md) |
| [CEIC Data](ceic-data.md) | Macro series; listing launched 2023-09-28, expanded per a 2026 release | [source](../../raw/sources/2026-12-11-ceic-data-snowflake.md) |
| [Daloopa](daloopa.md) | Fundamental and KPI data for 6,500+ public companies; listed 2026-11-18, purchasable against committed Snowflake spend | [release](../../raw/sources/2026-12-11-daloopa-snowflake-marketplace.md) |
| [Energy Aspects](energy-aspects.md) | Cargo Tracking datasets (crude, refined products, LNG), launched 2026-02-19 | [Energy Aspects page](energy-aspects.md) |
| [Exchange Data International](exchange-data-international.md) | 21 products added, per FinanceFeeds 2025-01-29 | [source](../../raw/sources/2026-12-11-exchange-data-international-partnerships.md) |
| [FactSet](factset.md) | 58 datasets on Snowflake as of 2020-05 (24 FactSet, 34 third-party via Open:FactSet Marketplace); current listing set unverified | [source](../../raw/sources/2026-12-11-factset-snowflake-and-rms-sale.md) |
| [Moody's ratings data](moodys-ratings-data.md) | Organization, instrument and US public finance ratings, zero-copy share, release of 2026-11-24 | [source](../../raw/sources/2026-12-11-moodys-ratings-data-connected-intelligence-pr.md) |
| [Moody's Orbis](moodys-orbis.md) | Entity datasets shared via Marketplace; not tied to named datasets | [source](../../raw/sources/2026-12-11-moodys-orbis-snowflake-partner-page.md) |
| [MSCI Barra](msci-barra.md) | Snowflake named as a distribution route in the Barra brochure | [source](../../raw/sources/2026-12-11-msci-barra-factor-models.md) |
| [OptionMetrics](optionmetrics.md) | IvyDB options data, for customers with their own Snowflake licence | [source](../../raw/sources/2026-12-11-optionmetrics-snowflake-wrds.md) |
| [RavenPack](ravenpack.md) | Knowledge graph (12M entity records) and analytics; since 2023-07-24 | [source](../../raw/sources/2026-12-11-ravenpack-snowflake-launch.md) |
| [S&P Global Platts](sp-global-platts.md) | 15,000+ daily price assessments, announced 2022-06-15 | [source](../../raw/sources/2026-12-11-sp-global-platts-snowflake-release.md) |
| [S&P Global Ratings data](sp-global-ratings-data.md) | RatingsXpress named among S&P datasets in a 2025-11-18 release | [S&P Global Ratings data page](sp-global-ratings-data.md) |
| [CRSP / WRDS](crsp-wrds.md) | Snowflake Marketplace named by Morningstar CRSP among delivery routes | [CRSP / WRDS page](crsp-wrds.md) |
| [S3 Partners](s3-partners.md) | Snowflake named among channels on the vendor site | [S3 Partners page](s3-partners.md) |
| [Brain](brain.md) | Snowflake Marketplace named among channels on the vendor site | [Brain page](brain.md) |
| [Argus Media](argus-media.md) | Snowflake-native access and AI-ready outlooks named on the Argus data services page | [Argus Media page](argus-media.md) |
| [ICIS](icis.md) | Data as a Service listed on Snowflake Marketplace per the vendor page; not independently opened | [source](../../raw/sources/2026-12-11-icis-daas.md) |
| [SafeGraph](safegraph.md) | Snowflake named as an integration; marketplace listing not confirmed | [SafeGraph page](safegraph.md) |
| [Visible Alpha](visible-alpha.md) | Snowflake named in S&P channel snippets; listing itself unconfirmed | [Visible Alpha page](visible-alpha.md) |

Snowflake delivery without a confirmed Marketplace listing (not tagged `available_via`): [Bloomberg PORT](bloomberg-port.md) (PORT Enterprise data into Snowflake via Data License Plus since 2024-12-04, to mutual clients), [ICE Data Services](ice-data-services.md) (Snowflake named as a delivery option), [Kpler](kpler.md) (Snowflake data share listed). The same providers often also appear on [Databricks Marketplace](databricks-marketplace.md).

## Data & coverage

No catalogue of its own: coverage is the union of provider listings. The sourced financial content above spans fundamentals and KPIs, macro, ratings, entity and reference data, corporate actions, risk models, order-book history, options, news analytics, commodity assessments and cargo data. Snowflake describes providers offering whole datasets, partial datasets as data services, Native Apps and SaaS ([search summary](../../raw/sources/2026-12-11-snowflake-marketplace-financial-services-search.md)). Listing count and provider count: unverified (not found). History depth and point-in-time behaviour are set per listing.

## Delivery & access

Live, read-only access inside the consumer's Snowflake account: "The data stays in place, with no ETL pipelines or copies" (for external open-client access); listings can be shared across regions and clouds, though paid listings are limited to specific regions ([listings docs](../../raw/sources/2026-12-11-snowflake-marketplace-listings-docs.md)). Listing types are free, limited trial (1 to 90 days) and paid. Paid listings are priced by the provider, either usage-based (per-query and/or monthly fee, billed in arrears) or flat-fee (1 to 36 months), with per-consumer offers and installments; billing runs through Snowflake, and Capacity commitments can be used ([pricing docs](../../raw/sources/2026-12-11-snowflake-marketplace-paid-listing-pricing.md)). Daloopa's release says eligible customers can buy using committed Snowflake spend. Fees Snowflake takes from providers: not found. Compare [Databricks Marketplace](databricks-marketplace.md). The same data is usually also sold direct or through [Bloomberg](bloomberg.md), [FactSet](factset.md), [LSEG](lseg.md) or [S&P Global](sp-global.md).

## AI readiness

Warehouse-resident data is queryable by whatever tools run on the fund's Snowflake account, and Moody's ties Snowflake delivery to MCP connectors for AI agents ([Moody's ratings data](moodys-ratings-data.md)); Argus markets "AI Ready Data" via Snowflake ([Argus Media](argus-media.md)). Licence terms for LLM use, training and RAG are set per provider and per listing; no marketplace-wide clause was found: unverified.

## Traction

No named hedge fund or asset manager buying through the Marketplace was found. Snowflake says Marketplace listings support quant research at asset managers and hedge funds (company claim, via search summary). A 2024-07-11 Snowflake webinar had speakers from Cybersyn, FactSet and Fidelity Investments; this is not evidence of a listing or purchase ([source](../../raw/sources/2026-12-11-snowflake-marketplace-financial-services-search.md)). Provider-side evidence is strong: over twenty wiki vendors cite a Snowflake route, several with dated launch releases.

## Position

The most widely carried cloud-warehouse channel among the vendors in this wiki, ahead of [Databricks Marketplace](databricks-marketplace.md) by count of sourced listings. It does not widen what is licensable: it moves delivery and billing into the fund's warehouse and, for committed-spend customers, onto an existing contract. Large vendors treat it as one more route beside direct feeds and terminal bundles. Useful if the fund's research stack already sits in Snowflake; irrelevant otherwise. Rated 3: real, widely used channel on the provider side, but no buy-side adoption evidence.

## Flags

- Per the seed sheet: aggregator page with no further seed claims.
- Company facts (Snowflake Inc. ownership, listing, founding, HQ) not sourced; `status` left `unverified`, `ownership_note` null.
- Snowflake's own marketplace and financial-services pages returned 403 to the fetcher; the positioning source is a search-result summary only.
- Listing count, provider count, Snowflake's take rate and a consolidated list of financial-data providers: not found.
- Several `available_via` tags rest on vendor-site channel lists rather than a listing page (CRSP / WRDS, S3 Partners, Brain, Argus Media, SafeGraph, Visible Alpha, ICIS, MSCI Barra, OptionMetrics); FactSet's evidence dates from 2020-05.
- CLAUDE.md open items name no Snowflake-specific claim; the "S3 on Bloomberg Data License (2025-09)" item is a Bloomberg route, not a Snowflake one.

## Sources

- [Snowflake listings documentation](../../raw/sources/2026-12-11-snowflake-marketplace-listings-docs.md) (retrieved 2026-12-11)
- [Snowflake paid listing pricing documentation](../../raw/sources/2026-12-11-snowflake-marketplace-paid-listing-pricing.md) (retrieved 2026-12-11)
- [Snowflake financial-services positioning (search summary)](../../raw/sources/2026-12-11-snowflake-marketplace-financial-services-search.md) (retrieved 2026-12-11)
- Vendor-level Snowflake sources are cited in the Datasets available table.

---
name: SafeGraph
slug: safegraph
kind: vendor
aka: []
website: https://www.safegraph.com/
company: null
parent_page: null
categories: [alternative-data]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: "2016 (per LinkedIn, imported source)"
hq: "Denver, Colorado (per LinkedIn, imported source)"
funding: "$61M total: $16M Series A (2018) and $45M Series B led by Sapphire Ventures (2021-03) at $370M valuation, per PRNewswire/FinSMEs"
hf_traction: "Indirect: 2020 Fortune article reports hedge funds among users (none named); HedgeCo.Net directory listing; FactSet logo on site (2026-12-11). No named fund."
asset_classes: [equities]
data_types: [alternative-data, reference-data]
delivery: [api, flat-files-sftp, cloud-share]
history_depth: "Spend from 2020-01 (US); Places history unverified"
latency: [periodic]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: "No free trial advertised; custom samples and a free-data sample section (2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace, databricks-marketplace]
direct: "true"
rating: 3
rating_note: "Established POI dataset, FactSet logo; hedge-fund use only indirect, no named funds; small plateaued firm."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Location-intelligence dataset vendor selling points-of-interest (POI) attributes, building footprints, structured addresses and, in the US, card-transaction data tied to POIs. SafeGraph says its core products are Places, Geometry, Address and Spend ([products](../../raw/sources/2026-12-11-safegraph-products-pricing.md)). It was known during 2020 for foot-traffic (Patterns) data; its current site does not list that product and states its Places, Geometry and Address datasets contain no visit counts, dwell times or movement patterns ([explainer](../../raw/sources/2026-12-11-safegraph-data-explainer.md)).

## Data & coverage

- **Places:** POI attributes (place type, operating status, brand, NAICS codes, opened/closed dates). Homepage claims 80M+ POIs, 15K+ brands, 195+ countries and territories (2026-12-11, company claim). The January 2026 release notes show about 75.5M POIs in SG Places after a net drop of 77,083, so the claim and the changelog differ.
- **Geometry:** building footprint polygons. **Address:** structured geocoded addresses.
- **Spend:** aggregated, de-identified card transactions matched to POIs, from consumer-permissioned accounts at thousands of US institutions via a data aggregator. US only, history from January 2020 (company page, 2026-12-11).
- Company-level equities mapping (POI to ticker) is not described in the cached sources; `unverified`.

## Delivery & access

- Places updated monthly, by the 7th of each month; Spend monthly, about two weeks after month end ([pricing](../../raw/sources/2026-12-11-safegraph-products-pricing.md)).
- Delivery by API, custom feeds, S3 bulk download, and cloud share. Listed integrations: Snowflake, AWS Marketplace, CARTO, Esri ArcGIS, Databricks. See [Snowflake Marketplace](snowflake-marketplace.md) and [Databricks Marketplace](databricks-marketplace.md); the cached sources name Snowflake and Databricks as integrations, not specifically a marketplace listing, so confirm before relying on it.
- Direct licensing: yes, via request-pricing form.
- Pricing: custom annual fee based on rows, columns and usage rights; no pay-per-use. No fixed tiers published. Custom samples available.

## AI readiness

Unverified. Usage rights are set per customer; the pricing page claims no "restrictive usage terms" but does not state them, and redistribution and AI/LLM use are not addressed. A SafeGraph page mentions POI data for AI trip planners; this is marketing, not a licence term.

## Traction

- Funding: $16M Series A (2018) and $45M Series B (2021-03) led by Sapphire Ventures at a $370M valuation; no newer priced round found. Recorded, not scored.
- Customers named on the site (2026-12-11): FactSet, Sysco, Mapbox, Esri, Billups, Clear Channel Europe, Avison Young, Spade. None is a hedge fund.
- Hedge-fund use: a 2020 Fortune article reports hedge funds among users of its foot-traffic data, naming none. Listed in HedgeCo.Net's service-provider directory. A Richmond Fed working paper (2026-03) uses SafeGraph foot-traffic data (search snippet only).
- Latka (low confidence) estimates about $5.4M revenue and 49 staff in 2025.

Sources: [company overview](../../raw/sources/2026-07-20-safegraph-company-overview.md), [traction](../../raw/sources/2026-07-28-safegraph-traction.md).

## Position

A POI reference layer more than a signal vendor: the site pitches investment research as one of several industries, and the finance-relevant Spend product is US-only and recent. Foot-traffic competitors for investors (for example Placer.ai, mentioned in a 2026 search result) are not assessed here. Rated 3: established, press-covered, with a FactSet logo, but no named buy-side customer and a small, plateaued team per low-confidence figures.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the sources (no acquirer found), status set to independent; not independently confirmed beyond absence of an acquisition notice.
- Patterns (foot-traffic) product: present in 2020 coverage, absent from the 2026 site, and the explainer says the core datasets contain no movement data. Whether it was discontinued or moved is unverified (the 2020 sources also say a spinoff, Veraset, existed).
- Dated controversies (per the imported Wikipedia extract): 2020 sale of device-level location data to US agencies, 2021 Google SDK action, 2022 abortion-clinic visit data report after which it said it would stop selling that data. Relevant to compliance diligence.
- Leadership: founder Auren Hoffman moved to Chairman and Jason Richman became CEO in 2024-10 (imported Wikipedia extract).
- Goldman Sachs / Federal Reserve as users appear only in a search snippet; unverified.
- Marketplace listing status on Snowflake and Databricks not confirmed as a listing; `available_via` reflects the site's integration list.

## Sources

- [products and pricing](../../raw/sources/2026-12-11-safegraph-products-pricing.md) (retrieved 2026-12-11)
- [data explainer](../../raw/sources/2026-12-11-safegraph-data-explainer.md) (retrieved 2026-12-11)
- [safegraph-company-overview](../../raw/sources/2026-07-20-safegraph-company-overview.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki, read)
- [safegraph-traction](../../raw/sources/2026-07-28-safegraph-traction.md) (retrieved 2026-07-28; imported 2026-12-11 from the sibling aisurvey wiki, read)

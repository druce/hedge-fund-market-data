---
name: Moody's Orbis
slug: moodys-orbis
kind: product
aka: [Moody's Orbis (Bureau van Dijk)]
website: https://www.moodys.com/web/en/us/capabilities/company-reference-data/orbis.html
company: Moody's
parent_page: moodys
categories: [reference-data]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Moody's Corporation (NYSE: MCO) completed its acquisition of Bureau van Dijk on 2017-08-10 (Moody's press release)."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset, private-markets]
data_types: [entity-data, reference-data, fundamentals, ratings, credit-intelligence, private-markets-data]
delivery: [web-app, api, flat-files-sftp, cloud-share]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: Category-standard private-company and ownership database (650M+ entities) at Moody's scale; no named hedge-fund users found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Global company and ownership database covering private and listed entities, sold by Moody's and originating from Bureau van Dijk (BvD). Moody's says it covers more than 650 million companies and entities, over 99% private, with ownership links for corporate hierarchies and beneficial owners (product page, as of 2026-12-11).

## Data & coverage

- Firmographics, standardized financials, corporate hierarchies, ownership and beneficial owners, M&A (Orbis M&A), modeled projected financials, probability-of-default measures and implied ratings, Bitsight cyber ratings (6M+ entities), PEP and sanctions screening modules; data from 145+ providers ([product page](../../raw/sources/2026-12-11-moodys-orbis-product-page.md)).
- Country count, history depth and point-in-time behaviour: unverified. Entity count differs between Moody's pages (650M+ vs 630M, [Snowflake page](../../raw/sources/2026-12-11-moodys-orbis-snowflake-partner-page.md)).

## Delivery & access

- Orbis web interface, APIs and connectors, bulk feed, cloud and real-time delivery, Microsoft Office add-ins; Databricks, SAP and Salesforce partner logos shown ([product page](../../raw/sources/2026-12-11-moodys-orbis-product-page.md)). The page does not map each option to a named product; latency is unverified.
- Moody's lists Orbis among its Snowflake offerings; entity datasets are shared via [Snowflake Marketplace](snowflake-marketplace.md) into the customer's account ([Snowflake page](../../raw/sources/2026-12-11-moodys-orbis-snowflake-partner-page.md)). The page does not tie Orbis to individual Marketplace datasets by name.
- Sold directly by Moody's (demo request); pricing not disclosed.

## AI readiness

Moody's says "agentic AI capabilities are embedded into our data ecosystem" and links an AI page; no Orbis-specific MCP, LLM or training-use terms found. Licence terms: unverified.

## Traction

No named hedge-fund or asset-manager customers found. The product page targets banking, buy-side, insurance, corporates and public sector, and lists compliance/KYC, credit, supplier risk and sales use cases. Buy-side use specifically is unverified.

## Position

Orbis is the BvD flagship and a widely used private-company and beneficial-ownership reference source, part of [Moody's](moodys.md) reference data in [Reference Data](../categories/reference-data.md). Its centre of gravity is compliance, credit and corporate use rather than front-office trading; for a fund it is mainly a private-company and ownership-mapping dataset.

## Flags

- Per the seed sheet (2026-12-11): "BvD acq. 2017" is now confirmed by the [Moody's completion release](../../raw/sources/2026-12-11-moodys-orbis-bvd-acquisition-pr.md) (2017-08-10); the release does not mention Orbis by name.
- Entity counts conflict across Moody's pages (650M+ vs 630M); not resolved.
- No named buy-side customers found; `hf_traction` unverified.

## Sources

- [Orbis product page](../../raw/sources/2026-12-11-moodys-orbis-product-page.md) (retrieved 2026-12-11)
- [Moody's completes BvD acquisition](../../raw/sources/2026-12-11-moodys-orbis-bvd-acquisition-pr.md) (retrieved 2026-12-11)
- [Moody's Snowflake partner page](../../raw/sources/2026-12-11-moodys-orbis-snowflake-partner-page.md) (retrieved 2026-12-11)

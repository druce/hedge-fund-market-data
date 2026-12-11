---
name: ICE Pricing & Reference Data
slug: ice-pricing-reference-data
kind: product
aka: [ICE Pricing & Reference Data (evaluated pricing)]
website: https://developer.ice.com/fixed-income-data-services/catalog/ice-continuous-evaluated-pricingtm-ceptm
company: Intercontinental Exchange (ICE)
parent_page: ice
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: subsidiary
ownership_note: 'Indirect, wholly owned subsidiary of Intercontinental Exchange, Inc. (NYSE: ICE) per Form ADV Part 2A dated 2026-05-18'
verify_after: null
founded: 1968 (per Form ADV; entity in business since)
hq: unverified
funding: unverified
hf_traction: 'ICE-wide: 37 of top global hedge funds subscribe to ICE data solutions (as of 2022-12); Form ADV lists hedge funds as client type'
asset_classes: [corporate-bonds, munis, govt-bonds, structured-credit, loans, rates]
data_types: [evaluated-pricing, prices-historical]
delivery: [api, streaming-feed, flat-files-sftp, cloud-share, terminal-desktop, excel-add-in]
history_depth: End-of-day evaluations from 1996, deeper on request (as of 2026-12-11)
latency: [intraday, eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: none found
redistribution: 'redistribution-licensed: resellers pay fees; terms negotiated'
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: ICE unit; 2.9M+ instruments, evaluated prices widely used; ICE-wide 37 of top hedge funds; hedge funds listed as clients.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Evaluated-pricing service for fixed income, giving end-of-day and intraday (Continuous Evaluated Pricing, CEP) bid, mean and ask evaluations for roughly 2.5-2.9 million instruments. It is the pricing arm of ICE's data business, used by asset managers, banks, fund administrators and hedge funds for valuation, risk and compliance. In the US it is provided through ICE Data Pricing & Reference Data, LLC, an SEC-registered investment adviser.

## Data & coverage

- Scale: ICE's brochure says "over 2.9 million financial instruments" across about 152 countries and 80 currencies; the developer catalog gives about 2.5 million for CEP and about 3 million for end-of-day evaluations. These are different dates and scopes, not reconciled ([brochure](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md), [catalog](../../raw/sources/2026-12-11-ice-pricing-reference-data-cep-catalog.md)).
- By asset class (brochure counts as of May 2023): 112,000+ US corporate and government bonds; about 1.4M US agency pass-through and structured securities; 200,000 money market securities; about 115,000 non-US corporate, sovereign and structured bonds; about 1M municipal bonds; leveraged loans on client request.
- Third-party valuations are redistributed for CLOs/CDOs (BofA Securities PriceServe), Canadian-dollar bonds (CanDeal) and auction rate securities (Pluris).
- Method: rules-based pricing application with evaluator oversight, fed by trades, bids, quotes, axes and market color, plus MSRB and FINRA trade reporting. Evaluations represent a good-faith view of an orderly institutional round-lot (typically 1MM+) transaction.
- CEP updates through the day; end-of-day evaluations are published daily with history from 1996 (deeper on request). Point-in-time handling is not stated: `unverified`.

## Delivery & access

- Channels listed by ICE: ICE Connect desktop, ICE Consolidated Feed (or FIX-based feed), snapshots at chosen times, ICE Data API (on-demand intraday), Excel add-in, files (sFTP, cloud, web download) and ICE Global Network.
- Sold direct by ICE. The same evaluations are part of the broader [ICE Data Services](ice-data-services.md) offering, which also bundles reference data, CDS pricing and listed-markets data; see the parent page [ICE](ice.md). No source found here showing resale through Bloomberg, FactSet or LSEG, so `available_via` is empty.
- Pricing: enterprise, negotiated. Per the Form ADV (2026-05-18), fees vary by service, delivery method, frequency and use case, with volume and multi-service discounts; resellers pay fees that may be a percentage of their customer revenue ([Form ADV](../../raw/sources/2026-12-11-ice-pricing-reference-data-form-adv.md)). No public price list or free tier found.

## AI readiness

API and files are available. No MCP server or LLM/agent licence clause was found in cached sources; `ai_use_terms` is `unverified`. ICE materials say use of the documentation is limited to authorised clients, and licences are negotiated per use case, so LLM/RAG use should be raised explicitly in contract.

## Traction

- ICE's brochure states that, across ICE's data solutions, 48 of the top 50 global asset managers, 45 of the top 50 banks and 37 of the top global hedge funds subscribe (as of 2022-12; company-claimed, ICE-wide, not specific to this product).
- Form ADV Part 2A (2026-05-18) lists hedge funds and private funds, fund administrators, banks, insurers and pension plans among its clients. Entity says it has been in business since 1968.

## Position

Standard alongside [Bloomberg BVAL](bloomberg-bval.md) and other evaluated-pricing sources for fixed income valuation, with unusually broad coverage of munis and agency MBS. Choose it directly when you need CEP intraday evaluations, long end-of-day history or ICE's regulatory support; compare with peers on the [Fixed Income Pricing](../categories/fixed-income-pricing.md) page. Relationship to `ice-data-services`: this page covers the evaluated-pricing product; ICE Data Services is the wider business unit that sells it.

## Flags

- Coverage totals differ by source and date (2.5M CEP, 2.9M brochure, about 3M end-of-day, about 2.7M in a search snippet not cached); the breakdown counts are dated May 2023.
- Client statistics are ICE-wide, from 2022, and company-claimed.
- Per the seed sheet (2026-12-11): "Product of ICE (NYSE: ICE)"; confirmed for the operating entity by the Form ADV.
- Seed sheet rating was 5; set to 4 because hedge-fund evidence is ICE-wide and company-claimed, not product-specific. Revisit if named funds are sourced.
- Rule 2a-5 and fair value leveling support exist (ICE developer catalog entries seen in search results) but were not cached; not relied on.
- The scaffolded ICE product URL returned 404 on 2026-12-11; `website` now points at the ICE developer catalog page for CEP (cached source). A main ice.com product page is unverified.

## Sources

- [CEP and end-of-day catalog entries](../../raw/sources/2026-12-11-ice-pricing-reference-data-cep-catalog.md) (retrieved 2026-12-11)
- [Evaluated pricing brochure and ICE Data Services fact sheet](../../raw/sources/2026-12-11-ice-pricing-reference-data-factsheet.md) (retrieved 2026-12-11)
- [Form ADV Part 2A](../../raw/sources/2026-12-11-ice-pricing-reference-data-form-adv.md) (retrieved 2026-12-11)

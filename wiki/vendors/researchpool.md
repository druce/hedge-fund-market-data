---
name: ResearchPool
slug: researchpool
kind: vendor
aka: []
website: https://www.researchpool.com
company: Castine LLC
parent_page: null
categories: [sell-side-research]
subcategory: null
listed: true
status: acquired
ownership_note: "Castine LLC agreed to acquire ResearchPool 2024-12 (close slated mid-Q1 2025); treated as completed by Castine release 2025-07-24. No explicit close announcement found."
verify_after: null
founded: unverified
hq: "Neuilly-sur-Seine, France (per WealthMosaic profile; Paris per press)"
funding: unverified
hf_traction: "Company claim 2024-12: 200+ brokers, millions of documents, 10,000+ former Markit Hub users; no named funds found"
asset_classes: [multi-asset]
data_types: [broker-research, research-search]
delivery: [web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 2
rating_note: Research-aggregation portal absorbed into Castine; no named buy-side customers found; scale claims are company-stated only.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Research-aggregation and research-management platform for investment managers, covering sell-side and independent research from brokers. ResearchPool is a France-based company (Neuilly-sur-Seine per a third-party profile) that Castine LLC agreed to acquire in December 2024. As of 2026-12-11 its website redirects to Castine's site, and its research-management system is sold as part of Castine's offering ([source](../../raw/sources/2026-12-11-researchpool-castine-rms-release.md)).

## Data & coverage

Per company claims at the 2024-12 acquisition announcement: over 200 brokers contribute research, the repository holds millions of documents, and hundreds of users connect daily ([source](../../raw/sources/2026-12-11-researchpool-castine-acquisition.md)). A third-party profile lists four modules: CMS (broker research, filings, presentations; replaced Markit Hub in 2021), CRM (contact database of 100K+ PMs, analysts and IR contacts), DMS (structured and unstructured data) and RMS (research repository for documents, notes and activities) ([source](../../raw/sources/2026-12-11-researchpool-product-profile.md)). In 2020 it added a buy-side tool for monitoring research interactions under MiFID II. Castine's 2025-07 RMS upgrade adds 100M+ financial-instrument data elements.

## Delivery & access

Cloud software (RMS) and Azure-based data services (DMS) per the third-party profile; the exact access model is `unverified`. Not listed on Bloomberg, FactSet, LSEG or other aggregator channels in any source found. Sold directly, now through Castine ([Castine](https://castinellc.com/) site, see source).

## AI readiness

No AI features described in sources. Castine states: "Your data and AI prompts are never shared. We never use your data to train our LLMs." This is a general Castine statement, not a licence term for ResearchPool content. Licence terms on LLM use of aggregated broker research: unverified.

## Traction

Company claims only: 200+ brokers, millions of documents, 10,000+ former Markit Hub users (2024-12). Castine claims 500+ asset managers and brokers across its products (2025-07). No named hedge-fund or asset-manager customers found. A third-party directory lists no clients.

## Position

Small, specialist workflow tool in the research-distribution and research-management niche, adjacent to [BlueMatrix](bluematrix.md) on the distribution side. Now a unit of Castine, whose core business is commission management and research payments; the product is likely to be folded into Castine RMS (inference from the 2025-07 release, not stated). See [Sell-Side Research](../categories/sell-side-research.md).

## Flags

- Per the seed sheet (2026-12-11): "Acq. by Castine (2024-12)". Confirmed as announced 2024-12; Castine's 2025-07-24 release speaks of the acquisition in the past tense, but no explicit closing announcement was found, so status `acquired` rests on that indirect evidence.
- Seed sheet places Markit Hub with IHS Markit; sources say Markit Hub (Bond Hub) was replaced by ResearchPool CMS in 2021 and its 10,000+ users joined ResearchPool. Original Business Wire page returned 403; text via a syndicated copy.
- Brand status: researchpool.com redirects to castinellc.com, product may be discontinued as a standalone brand. Unverified.
- Founding year, pricing and licence terms unverified.

## Sources

- [Castine acquisition release (syndicated)](../../raw/sources/2026-12-11-researchpool-castine-acquisition.md) (retrieved 2026-12-11)
- [Castine RMS release and site](../../raw/sources/2026-12-11-researchpool-castine-rms-release.md) (retrieved 2026-12-11)
- [Product profile and trade press](../../raw/sources/2026-12-11-researchpool-product-profile.md) (retrieved 2026-12-11)

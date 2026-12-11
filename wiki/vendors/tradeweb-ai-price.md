---
name: Tradeweb Ai-Price
slug: tradeweb-ai-price
kind: vendor
aka: []
website: https://www.tradeweb.com/newsroom/media-center/news-releases/tradeweb-enhances-ai-price-advancing-corporate-bond-pricing/
company: Tradeweb Markets Inc.
parent_page: null
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: public
ownership_note: "Product of Tradeweb Markets Inc. (Nasdaq: TW); Refinitiv/LSEG held an indirect majority interest per FY2024 10-K (controlled company); current stake not confirmed"
verify_after: null
founded: "1996 (Tradeweb; Ai-Price launched for munis 2022-04)"
hq: unverified
funding: public
hf_traction: unverified
asset_classes: [corporate-bonds, munis]
data_types: [evaluated-pricing]
delivery: [api, excel-add-in, cloud-share, web-app]
history_depth: "unverified; historical point-in-time data via API described as planned (2022 article)"
latency: [intraday]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Product of a listed electronic-markets operator; no named hedge-fund users of Ai-Price found, so hf_traction unverified caps at 3.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Machine-learning evaluated-pricing service for US corporate and municipal bonds, run by Tradeweb Markets. It produces model prices for bonds that trade rarely, using TRACE and Tradeweb's own trading data, and is used in pre-trade, execution and post-trade workflows. Buyers are institutional credit and muni traders and valuation teams.

## Data & coverage

- Corporates: US investment-grade and high-yield bonds. A 2026-09-22 upgrade added European institutional trading activity and revised models to improve intraday responsiveness for infrequently traded US bonds ([source](../../raw/sources/2026-12-11-tradeweb-ai-price-corporate-upgrade.md)). Bond counts and refresh interval are not disclosed in the sources cached; other Tradeweb pages reportedly cite 15,000-19,000 bonds and 30-second updates, which are not in a cached primary source: `unverified`.
- Munis: launched April 2022; Tradeweb says it prices 98% of the US muni market and aims for 100%. Bond count differs by source (about one million per the WatersTechnology sponsored article; about 880,000 per a search summary of Tradeweb material) ([source](../../raw/sources/2026-12-11-tradeweb-ai-price-munis-api.md)).
- Emerging-market bonds and other fixed income: "exploring", no timetable (2026-09-22). Treasuries: not covered by Ai-Price in any source found (Tradeweb sells separate FTSE US Treasury closing prices).
- History: the API was to add historical point-in-time data (2022 article); current status `unverified`.

## Delivery & access

Intraday pricing via API, plus an email CUSIP-lookup tool (2022). Tradeweb's data pages reportedly list API, Excel feeds, AWS, the Tradeweb platform/InSite portal, an LSEG data distribution partnership and third-party distributors as access routes; these are general Tradeweb data channels, and no source shows Ai-Price itself sold through [LSEG](lseg.md) or Bloomberg, so `available_via` is empty. Licensed directly from Tradeweb. Pricing and terms are not public: `unverified` (assumed enterprise).

## AI readiness

The product is itself ML-based and feeds AiEX (automated execution) and, per Finance Magnates, TARA, Tradeweb's generative AI research assistant. No MCP server, LLM licence terms, or redistribution terms found: `unverified`.

## Traction

No customers named in the sources cached. Tradeweb overall reports more than 3,000 clients in more than 85 countries (2026-09-22 release boilerplate). Tradeweb did not disclose accuracy measurements for the upgraded corporate model. Hedge-fund use of Ai-Price: `unverified`. Tradeweb is public (Nasdaq: TW).

## Position

A model-based price for illiquid bonds tied to Tradeweb's execution venue, competing with evaluated-pricing services such as [Bloomberg](bloomberg.md) BVAL and other [Fixed Income Pricing](../categories/fixed-income-pricing.md) vendors. Its inputs include Tradeweb's own trade flow, which an independent pricer does not have. Most relevant to buyers already trading credit or munis on Tradeweb; as a stand-alone valuation source its acceptance by auditors/administrators is `unverified`.

## Flags

- Per the seed sheet (2026-12-11): "Product of Tradeweb Markets (Nasdaq: TW)". Confirmed as to listing; ownership below.
- Ownership: FY2024 10-K says Refinitiv holds an indirect majority interest (LSEG control). A search summary put combined voting power at about 89.9% at 2024-12-31 (unconfirmed). An LSEG Schedule 13D amendment with a 2025-03-06 event date was not read; no 2026 stake sale found. Verify current stake before relying on "LSEG-controlled".
- Bond counts and update frequency conflict or are absent across Tradeweb pages (see Data & coverage).
- Tradeweb's own pages returned HTTP 403 to the fetcher; facts rest on Business Wire/trade-press copies and a sponsored article.

## Sources

- [Corporate upgrade, 2026-09-22](../../raw/sources/2026-12-11-tradeweb-ai-price-corporate-upgrade.md) (retrieved 2026-12-11)
- [Muni launch and API](../../raw/sources/2026-12-11-tradeweb-ai-price-munis-api.md) (retrieved 2026-12-11)
- [Tradeweb FY2024 10-K ownership](../../raw/sources/2026-12-11-tradeweb-ai-price-ownership.md) (retrieved 2026-12-11)

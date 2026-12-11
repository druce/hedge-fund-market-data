---
name: BMLL
slug: bmll
kind: vendor
aka: [BMLL (full order-book history)]
website: https://www.bmlltech.com
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: pe-owned
ownership_note: Nordic Capital agreed to acquire BMLL (announced 2025-10-27, alongside management and minority holder Optiver); BMLL and trade press describe it as acquired by 2026-04; no completion notice sourced
verify_after: null
founded: 2014
hq: unverified
funding: Series B $26M (2022-23; Nasdaq Ventures, FactSet, IQ Capital, Snowflake Ventures); Optiver-led $21M (2024-10); ~$36M seed and Series A, per company about page, 2026-12-11
hf_traction: Company says clients include hedge funds, no funds named (2026-12-11); named clients are banks, brokers and exchanges (Jefferies, Kepler Cheuvreux, Berenberg, Optiver); hired US hedge-fund sales director 2026-04
asset_classes: [equities, options, futures, funds-etfs]
data_types: [tick-order-book, prices-historical, trade-reporting]
delivery: [api, flat-files-sftp, cloud-share, python-sdk]
history_depth: 'Varies by venue: from 2015 (NYSE, Nasdaq) per company sample table; 10 years on Snowflake listing'
latency: [eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace, databricks-marketplace]
direct: 'true'
rating: 4
rating_note: Multi-year, 100+ clients, PE-acquired 2025; deep Level 3 history; no hedge fund customers named
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Historical Level 1, 2 and 3 order-book data and analytics provider for equities, ETFs, futures and US options, normalised across 100+ venues. Founded in 2014 in University of Cambridge machine-learning labs; owned as of 2026 by private equity firm Nordic Capital, with Optiver as a minority holder ([company pages](../../raw/sources/2026-12-11-bmll-homepage-products.md)). It sells three products: Data Lab (hosted research compute), Data Feed (delivery of the datasets) and Vantage.

## Data & coverage

- Level 1, 2 and 3 order-book history, Trades Plus, auction imbalance, market state and daily analytics; nanosecond timestamps (company homepage, 2026-12-11).
- Asset classes: equities, ETFs, futures, US equity options; the homepage also lists prediction markets.
- Venue count differs by page: "150+" and "140+" on the homepage, "120+" on the Snowflake page and Nordic Capital release, "100+" in the 2025-10 BMLL post and April 2026 trade press. Treat as 100+ and unreconciled.
- History varies by venue (sample: NYSE and Nasdaq from 2015, LSE 2017, HKEX 2018, Xetra 2019); the Snowflake listing states 10 years, updated T+1 daily ([source](../../raw/sources/2026-12-11-bmll-homepage-products.md)).
- `point_in_time` is not stated in any cached source.

## Delivery & access

REST API and Python SDK; cloud transfer to AWS, Azure and GCP; SFTP; Snowflake native sharing; Databricks (added April 2026); kdb+ via an INQDATA partnership (2024) ([trade press](../../raw/sources/2026-12-11-bmll-trade-press-2026.md)). Datasets are listed on the Snowflake Marketplace (three datasets from early 2024) and Databricks; see the [Snowflake Marketplace](snowflake-marketplace.md) and [Databricks Marketplace](databricks-marketplace.md) pages. Whether the Databricks route is the Databricks Marketplace specifically is stated only as "marketplace notebooks"; flagged below. Pricing is not published ("Talk to our team"); `enterprise` is inferred from that contact-sales posture only. Category: [Real-Time, Tick & Derivatives](../categories/realtime-tick-derivatives.md).

## AI readiness

No AI-use or redistribution terms found in cached sources; no MCP server found. BMLL positions standardised historical datasets for AI and strategy testing, and Data Lab offers CPU and GPU compute (company homepage; Finance Magnates 2026-04-21). Licence terms: Unverified.

## Traction

- Over 100 clients worldwide (BMLL post, 2025-10-27). Named: Optiver, Kepler Cheuvreux, Broadridge, Aquis Markets, SIX, Wamid; testimonials also Jefferies, Berenberg, Exegy.
- Client types listed include hedge funds and asset managers, but no fund is named. Hired a US senior sales director for hedge funds in 2026-04.
- Funding: $26M Series B (2022-23), Optiver-led $21M (2024-10), recorded, not scored ([source](../../raw/sources/2026-12-11-bmll-homepage-products.md)).

## Position

Independent-history order-book specialist, in the same space as exchange-direct and tick platforms such as [Databento](databento.md), with a focus on harmonised Level 3 depth and cloud-warehouse delivery. Differentiator per the company: one consistent format across venues. Customer base skews to banks, brokers and exchanges; buy-side adoption is claimed rather than evidenced.

## Flags

- Ownership: Nordic Capital's 2025-10-27 release says "agreement to acquire" with no closing conditions or date; BMLL's own about page and Finance Magnates (2026-04-21) say it was acquired in October 2025. No formal completion notice found; set to `pe-owned`, with the open close recorded in `ownership_note` ([deal source](../../raw/sources/2026-12-11-bmll-nordic-capital-deal.md)). Reported value about $250M is press-sourced, not disclosed by the parties.
- Venue counts inconsistent across BMLL pages (see Data & coverage).
- `available_via` databricks-marketplace is based on trade press describing marketplace notebooks; a Databricks Marketplace listing page was not opened.
- Seed sheet said "VC-backed; Nasdaq Ventures, FactSet, Optiver investors": superseded by the Nordic Capital deal; Nasdaq Ventures and FactSet are confirmed as Series B leads by search results only (not cached).
- HQ not stated in cached sources (UK-based per a press snippet, uncached).

## Sources

- [homepage-products](../../raw/sources/2026-12-11-bmll-homepage-products.md) (retrieved 2026-12-11)
- [nordic-capital-deal](../../raw/sources/2026-12-11-bmll-nordic-capital-deal.md) (retrieved 2026-12-11)
- [trade-press-2026](../../raw/sources/2026-12-11-bmll-trade-press-2026.md) (retrieved 2026-12-11)

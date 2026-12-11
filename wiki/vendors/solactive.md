---
name: Solactive
slug: solactive
kind: vendor
aka: []
website: https://www.solactive.com/
company: null
parent_page: null
categories: [index-constituents]
subcategory: null
listed: true
status: independent
ownership_note: "Shareholders not stated on pages read (2026-12-11); status set to independent on that basis, unverified"
verify_after: null
founded: "2007 (company site)"
hq: "Frankfurt am Main, Germany"
funding: unverified
hf_traction: "unverified (named clients are asset managers, investment banks and ETF issuers per company site, 2026-12-11; no hedge-fund names found)"
asset_classes: [multi-asset]
data_types: [index-data]
delivery: [flat-files-sftp]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Established index provider since 2007; ETF-linked scale ($26B tracking in 2021) but no named hedge-fund users found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Index provider that designs, calculates and licenses benchmark, thematic, ESG and customized indices, mainly as the underlying for ETFs and structured products. Founded 2007 and headquartered in Frankfurt am Main; its site names asset managers, investment banks and ETF providers as clients ([about](../../raw/sources/2026-12-11-solactive-about.md)).

## Data & coverage

- Index families on the homepage (2026-12-11): Global Benchmark Series, Classic Benchmarks, Thematics, ESG and Customized Indices. Number of indices is not stated on the pages read.
- Asset-class coverage, history depth and point-in-time handling: unverified. `asset_classes: multi-asset` reflects only that the 2016 launch covered US equity and euro investment-grade corporate benchmarks ([delivery and scale](../../raw/sources/2026-12-11-solactive-delivery-etf-aum.md)).
- Index data licensing, tickers on Bloomberg and Refinitiv and delivery are listed as Index Finder topics, but the page body could not be retrieved.

## Delivery & access

A Solactive FAQ excerpt (via search result, body not fetched) lists file delivery through Solactive's FTP, through the client's FTP, or by email. Exchange-based indices may require the client to hold its own exchange licence. Licensed direct; no aggregator channel sourced (a Bloomberg/Refinitiv ticker mention is not evidence of resale). Pricing model, free tier and latency: unverified. Compare [Index Constituent Licensing](../categories/index-constituents.md) peers.

## AI readiness

Unverified. No API, MCP server or AI/LLM licence terms found.

## Traction

- Scale: an etf.com analysis citing CFRA data put Solactive 13th among index providers with $26B of ETF assets at 2021-04-07; ETFs tracking its indices were 42% of Global X's assets then. Figures are 2021 and the source text is garbled; no later provider-wide figure found.
- Clients are described as asset managers, investment banks and ETF providers (company site). No hedge funds named.
- Strategic investment in UK proxy-voting firm Minerva Analytics (date not captured).

## Position

Mid-sized, ETF-centric index specialist: relevant to a hedge fund mainly as the benchmark behind thematic ETFs it trades or as a custom-index builder, rather than as a data feed. Larger peers (S&P Dow Jones, MSCI, FTSE Russell) carry more buy-side benchmark use. Buy direct for its own indices or custom builds.

## Flags

- Per the seed sheet (2026-12-11): "Independent (ownership unverified)". Searches found no shareholder information; still unverified.
- Seed-sheet open item on Deutsche Boerse buying General Atlantic's ISS STOXX stake does not involve Solactive; no Solactive link found.
- ETF AUM figure is from 2021; refresh before relying on it.

## Sources

- [Solactive about and homepage](../../raw/sources/2026-12-11-solactive-about.md) (retrieved 2026-12-11)
- [Delivery excerpt, ETF scale, 2016 launch](../../raw/sources/2026-12-11-solactive-delivery-etf-aum.md) (retrieved 2026-12-11)

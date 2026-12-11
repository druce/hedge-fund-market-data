---
name: AlgoSeek
slug: algoseek
kind: vendor
aka: []
website: https://www.algoseek.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: independent
ownership_note: Self-described bootstrapped, employee-owned, self-funded (company site, 2026-12-11)
verify_after: null
founded: 2015
hq: New York
funding: bootstrapped
hf_traction: Company claims 280+ clients incl. quant trading firms, banks, prop shops and two US regulators; no named funds found (algoseek.com/about, 2026-12-11)
asset_classes: [equities, options, futures]
data_types: [tick-order-book, prices-historical, prices-realtime, reference-data, corporate-actions, options-analytics]
delivery: [api, streaming-feed, flat-files-sftp, cloud-share, web-app]
history_depth: Equity TAQ and security master since 2007; options and futures since 2015; '20+ years of tick data' per company
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: Sandbox with up to a year of history, no credit card (2026-12-11)
redistribution: 'non-display: internal research/trading use; display or resale needs separate redistribution license'
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Established since 2015 historical/real-time US tick vendor; named clients scarce, mostly company-claimed counts.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Historical and real-time US tick-data vendor covering equities (SIP/TAQ), equity options (OPRA), futures and options on futures, plus reference data. It was spun off in 2015 from a quantitative hedge fund's in-house ticker plant and sells mainly to quant trading firms, banks, fintechs, regulators and academics.

## Data & coverage

- Equities: full SIP feed, TAQ, bars with up to 90 fields; OTC equity data. Options: OPRA, Greeks/IV. Futures: CME, CBOT, NYMEX, COMEX, CFE; options on futures.
- Reference: security master, adjustment factors, index components, corporate event history, IPO data.
- Depth: equity TAQ and security master from 2007; options and futures from 2015; the company says "20+ years of tick data". Point-in-time status is not stated: `unverified`.

## Delivery & access

Sold direct. Delivery: real-time multicast or TCP feeds (Mercury), co-location at Equinix NY2/NY4 and CH1, cloud delivery on AWS, Google or Azure, REST API (JSON/CSV) and bulk download. Pricing (list, effective 2026-01-01): historical packages $2,500 to $5,000 per month, individual datasets $1,500 to $2,000, real-time equities trades and quotes $2,500, with exchange fees on streaming. Historical is a 12-month lease or perpetual purchase; asset-class packages carry a 2-year term. A free sandbox holds up to a year of data. No aggregator listing was found in the cached sources. See [pricing](../../raw/sources/2026-12-11-algoseek-pricing.md).

Licence: internal research or trading use; display or resale needs a separate redistribution licence. Customers keep derived work (signals, statistical outputs) after the licence ends but must delete the raw data.

## AI readiness

REST API, SQL/Jupyter sandbox and bulk files are offered; no MCP server or explicit LLM/AI-use licence clause was found. The derived-work clause covers statistical outputs, but whether model training or RAG on raw data is allowed is `unverified`.

## Traction

Company claims, 2026-12-11: 280+ current clients across four continents, two US regulators, and "$350B+ in live-trading AUM" powered by its data; the homepage separately cites 1,855+ institutional subscribers (the two counts are not reconciled). 2022: custom OPRA and equity feeds for an unnamed bulge-bracket bank; 2024: real-time infrastructure for a US regulator. No named hedge funds found. Funding: bootstrapped, employee-owned and profitable per the company.

## Position

Specialist US-only tick and bar vendor with transparent published pricing, closer to [Databento](databento.md) in use case but smaller in visible press and without a published buy-side customer list. Useful for quant research needing long US equity, options and futures history; global coverage is not offered.

## Flags

- Per the seed sheet (2026-12-11): "Independent (ownership unverified)". Company site now states bootstrapped and employee-owned (self-description only, no independent source).
- Customer counts (280+ vs 1,855+) are company claims and inconsistent.
- No hedge-fund customers named; rating held at 3 on that basis.

## Sources

- [homepage](../../raw/sources/2026-12-11-algoseek-homepage.md) (retrieved 2026-12-11)
- [about](../../raw/sources/2026-12-11-algoseek-about.md) (retrieved 2026-12-11)
- [pricing](../../raw/sources/2026-12-11-algoseek-pricing.md) (retrieved 2026-12-11)

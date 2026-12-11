---
name: Inex One
slug: inex-one
kind: vendor
aka: []
website: https://inex.one/
company: AB Leverache
parent_page: null
categories: [expert-networks]
subcategory: call-brokering-networks
listed: true
status: independent
ownership_note: Legal name AB Leverache, Stockholm, per structured data on the vendor site (2026-12-11); owner not stated
verify_after: null
founded: 2018
hq: Stockholm, Sweden
funding: EUR 2.7M, one round 2021-09 (J12 Ventures), per tech.eu database; not a company disclosure
hf_traction: Logos on its hedge-fund page include Monarch Alternative Partners, Bishop Rock, PFH Capital (company page, 2026-12-11); scope of work unstated
asset_classes: [equities, private-markets]
data_types: [expert-calls, transcripts, ai-research]
delivery: [web-app, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [usage, enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Small Stockholm expert-network aggregator; MCP and pay-per-call, only logo-level fund names, scale claims unaudited.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Expert-network aggregator and marketplace that lets a buyer brief 25+ expert networks and 20+ survey firms at once, compare experts side by side and book calls under one contract. Per the vendor (2026-12-11) it was founded in 2018 and is based in Stockholm; it launched as a one-sided aggregator and became a two-sided platform in 2019 after the largest networks declined to take part ([history](../../raw/sources/2026-12-11-inex-one-history-funding.md), [homepage](../../raw/sources/2026-12-11-inex-one-homepage.md)).

## Data & coverage

- Experts are supplied by third-party networks rather than a proprietary panel; the company claims 3.5M+ experts in its database, 50,000+ calls and surveys and 10,000+ professional users (company claims, unaudited).
- Products: expert calls, B2B surveys (quotes compared across survey firms), compliance workflow, a per-client transcript library, white-label aggregator platform, longer breakout engagements.
- Every call is transcribed and summarized; outside interviews can be imported and transcribed. The library is private to each client; there is no public transcript library ([hedge-fund page](../../raw/sources/2026-12-11-inex-one-hedge-funds.md)).
- Sector and geographic coverage, history depth, point-in-time: unverified.

## Delivery & access

- Web platform plus an MCP server for Claude, ChatGPT, Copilot and other remote-MCP assistants (2026-12-11). No standalone API is described.
- Pricing per the homepage: pay-as-you-go at USD 500 per project plus the cost of each call, no prepayments; firmwide plan with custom pricing (unlimited users, SSO, firm-wide library, account manager). Billed in USD, EUR or GBP, one invoice across networks.

## AI readiness

- MCP access and AI summaries are included in the pay-as-you-go plan; "Chat with your transcripts" queries a client's own library (vendor, 2026-12-11).
- Licence terms for using transcripts to train or feed models: unverified.

## Traction

- Its hedge-fund page shows logos for PFH Capital, DNB, Nordea, Bishop Rock, Banco Santander, Monarch Alternative Partners and HTSC, without describing the work done. Testimonials come mostly from PE/VC and investment firms (DN Capital, Impilo, Adepto Partners, SilverTree Equity, Capmont).
- Homepage logos are mostly consulting and corporate (Deloitte, Accenture, Zalando).
- Company claims: DNB cut expert-network costs by more than 40%; 4.8 on G2. Not independently verified.

## Position

A small intermediary in [Expert Networks](../categories/expert-networks.md): it sits above networks such as [AlphaSights](alphasights.md) and [Arbolus](arbolus.md) rather than competing as a primary supplier, and sells on pay-per-use pricing and consolidated billing. Its own materials skew toward consulting, PE and corporates; fit for large hedge funds with established network relationships is unevidenced.

## Flags

- Per the seed sheet (2026-12-11): "Independent (private)". Consistent with the sources (no parent found); owner and cap table not stated.
- Funding: tech.eu lists EUR 2.7M from J12 Ventures (2021-09); other aggregators cite about USD 3M with different investor names. Unverified; funding is not scored.
- A web-search summary says the company states it is not the right choice for most hedge funds because it has no public transcript library; not confirmed on the fetched page.
- A search result claimed a Financial Times fastest-growing ranking for 2025; not verified.

## Sources

- [Homepage](../../raw/sources/2026-12-11-inex-one-homepage.md) (retrieved 2026-12-11)
- [Hedge funds and asset managers page](../../raw/sources/2026-12-11-inex-one-hedge-funds.md) (retrieved 2026-12-11)
- [History and funding](../../raw/sources/2026-12-11-inex-one-history-funding.md) (retrieved 2026-12-11)

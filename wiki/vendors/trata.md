---
name: Trata
slug: trata
kind: vendor
aka: []
website: https://www.trata.com
company: null
parent_page: null
categories: [research-qa]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: "2025 (per Seedtable aggregator; YC W25 batch)"
hq: New York, NY
funding: "$500K seed (Y Combinator), per Tracxn, 2025-03; aggregator-sourced"
hf_traction: "Company claim 2026-12-11: 250+ contributing funds, >$500B AUM, no named customers; YC says it works with compliance at multi-billion-dollar funds (2026-07)"
asset_classes: [equities]
data_types: [transcripts, independent-research]
delivery: [unverified]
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
rating_note: YC W25 seed-stage; self-claimed 250+ funds and no named customers or independent press
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Anonymous buy-side research platform that publishes transcripts of voice conversations between hedge fund analysts and PMs on listed stocks. Per YC it began as an LLM-led interview desk ("an expert network where the hedge funds are the experts"); contributors get access to the library in exchange for sharing views. Founders: Eric Cho (CEO, ex long/short fund analyst), Will Gao, Alexander Chen; YC Winter 2025, New York ([homepage](../../raw/sources/2026-12-11-trata-site-recheck.md), [YC profile](../../raw/sources/2026-07-20-trata-yc-profile.md)).

## Data & coverage

Transcript library; company claims 4,000+ tickers, 250+ contributing funds and >$500B contributor AUM as of 2026-12-11 (July 2026 cache: 2,000+ tickers, 125+ funds, >$175B), all self-reported. Participants can review and redact transcripts, and compliance review precedes publication. History depth and point-in-time handling: unverified.

## Delivery & access

Web library; a voice interface called "Hudson" is announced. No API, feed or developer documentation is referenced on the site (2026-12-11). Not seen on any aggregator.

## AI readiness

No MCP, API or AI-use licence terms stated. Terms say content is for personal use, no resale or reproduction, copyright retained by Trata. LLM/RAG use of the transcripts therefore unverified and likely restricted.

## Traction

No named customers. Claims of contributing funds and AUM are company figures, echoed by YC (an investor) in a December 2025 post ([traction](../../raw/sources/2026-07-28-trata-traction.md)). Mentioned by Matt Levine and a Graham & Doddsville newsletter per the company; no independent press found. Funding: $500K seed, YC only, per Tracxn.

## Position

A newer, hedge-fund-sourced alternative to call-brokering expert networks and expert-transcript libraries, rather than a Q&A copilot; it sits in `research-qa` by seed placement. Early stage; pricing undisclosed (YC launch page cites an example of about $6K/yr).

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the sources (YC-backed seed company); no acquirer found.
- Contradiction: coverage and contributor figures differ between the 2026-07-20 cache (125+ funds, 2,000+ tickers) and 2026-12-11 (250+, 4,000+); likely growth, but all self-reported.
- Category fit: may belong with expert-transcript libraries in `expert-networks`; curator to decide.
- Anonymous, compliance-reviewed content: regulatory/MNPI diligence is the buyer's to assess.

## Sources

- [trata-site-recheck](../../raw/sources/2026-12-11-trata-site-recheck.md) (retrieved 2026-12-11)
- [trata-homepage](../../raw/sources/2026-07-20-trata-homepage.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [trata-yc-profile](../../raw/sources/2026-07-20-trata-yc-profile.md) (retrieved 2026-07-20; imported)
- [trata-traction](../../raw/sources/2026-07-28-trata-traction.md) (retrieved 2026-07-28; imported)

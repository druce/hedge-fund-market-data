---
name: Canary Data
slug: canary-data
kind: vendor
aka: []
website: https://canarydata.ai/
company: null
parent_page: null
categories: [agent-platforms]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: "New York (per Hedgeweek, 2026-06-01)"
funding: "Series B led by Tiger Global with Arena Holdings (2026-06); total reported ~$42M, unreconciled"
hf_traction: "Named customers Tiger Global and Flight Deck Capital per WSJ via Ted Merz interview, 2026-06"
asset_classes: [equities]
data_types: [filings, transcripts, news, insider-transactions, ai-research]
delivery: [web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Two named hedge-fund customers (Tiger, Flight Deck) and Series B, but young, ~$42M raised, no scale or buy-side breadth documented
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI investment-research platform for fundamental equity analysts, founded by Joe O'Donnell, a former hedge-fund short seller who ran Tiger Global's short portfolio for eight years. It automates disclosure and filing review, flags accounting and fraud risk, and generates long/short ideas and memos through an agent and a "Superanalyst" debate tool ([Hedgeweek](../../raw/sources/2026-07-20-canary-data-hedgeweek.md), 2026-06-01; [traction](../../raw/sources/2026-07-28-canary-data-traction.md)).

## Data & coverage

Site lists 40+ capabilities (as of 2026-07-20): proprietary, accounting, web and company-document data; disclosure analysis and risk/quality scores; earnings-call analysis, news monitoring; tracking of clinical trials, hiring, drug formularies and activism ([homepage](../../raw/sources/2026-07-20-canary-data-homepage.md)). Specific datasets, history depth and point-in-time handling are `unverified`; the 2026-12-11 recheck names only 13F filings in a company study ([recheck](../../raw/sources/2026-12-11-canary-data-homepage-recheck.md)).

## Delivery & access

Web app with login and "Contact Us" as of 2026-12-11. No API or MCP server is mentioned ([recheck](../../raw/sources/2026-12-11-canary-data-homepage-recheck.md)). Hedgeweek says subscription pricing varies by usage and functionality; WSJ (via Ted Merz) reports annual prices from mid-five to mid-six figures.

## AI readiness

The product is itself an AI layer (agent, screening, memo generation) on its own data. The site shows Anthropic and Perplexity as partners but does not name underlying models or state data-use or AI licence terms; `ai_use_terms` is `unverified`.

## Traction

- Customers named by the WSJ, via Ted Merz (2026-06): Tiger Global and Flight Deck Capital, both hedge funds ([traction](../../raw/sources/2026-07-28-canary-data-traction.md)).
- Hedgeweek: "a number of hedge funds and specialist investment managers" as clients.
- Site claims unnamed customers with "many trillions" in AUM, and a 3.4% per year outperformance study with no methodology (company claims, 2026-12-11).

## Position

Young, venture-backed analyst-workflow agent platform aimed at fundamental long/short funds; sold direct only. Peers in the category are other agent and AI-analyst platforms. Rated 3: real buy-side proof but small scale and short operating history.

## Flags

- Funding is unreconciled: secondary sources say $30M from Felicis and Khosla (total ~$42M); other coverage says Series B led by Tiger Global with Arena Holdings; Caplight and Pulse.bot give no amount ([funding](../../raw/sources/2026-07-20-canary-data-funding.md)). No primary release found. Not scored.
- Founding year not stated in any source.
- Seed sheet "Independent" is consistent with sources; no acquisition reported.

## Sources

- [canary-data-funding](../../raw/sources/2026-07-20-canary-data-funding.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [canary-data-hedgeweek](../../raw/sources/2026-07-20-canary-data-hedgeweek.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [canary-data-homepage](../../raw/sources/2026-07-20-canary-data-homepage.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [canary-data-traction](../../raw/sources/2026-07-28-canary-data-traction.md) (retrieved 2026-07-28; imported 2026-12-11 from the sibling aisurvey wiki)
- [homepage recheck](../../raw/sources/2026-12-11-canary-data-homepage-recheck.md) (retrieved 2026-12-11)

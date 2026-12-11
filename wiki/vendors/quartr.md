---
name: Quartr
slug: quartr
kind: vendor
aka: []
website: https://quartr.com
company: null
parent_page: null
categories: [transcripts-research-search]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2020
hq: "Stockholm (hubs also in New York and Dublin)"
funding: "Tens of millions across several rounds; latest $18M (2026-07), led by Altos Ventures; aggregator totals disagree"
hf_traction: "Named asset-manager/institutional clients Janus Henderson, GAM Investments, Pictet, Nordea, AP3, Stifel per company use-case page, 2026-07; hedge funds unnamed (company claim)"
asset_classes: [equities]
data_types: [transcripts, audio-events, filings, ai-research]
delivery: [api, mcp-server, web-app]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [per-seat, enterprise]
free_tier: "Free mobile app (per homepage, 2026-07-20); no free tier listed for Pro or API"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "Multi-year, 800+ clients claimed, named asset managers (Janus Henderson, GAM, Pictet); hedge funds unnamed, so not 5."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Platform and API for first-party investor-relations material (earnings-call audio and transcripts, slides, filings) from listed companies, sold as Quartr Pro (research app), Quartr API and Quartr MCP. It began in 2020 as a free mobile app for retail investors and moved toward institutional clients ([about](../../raw/sources/2026-07-20-quartr-about.md)). Buyers are asset managers, hedge funds, brokers and AI/fintech builders.

## Data & coverage

- Live and archived audio, live and backlog transcripts, filings and reports (10-K/10-Q, 8-K and local equivalents), slides, AI event summaries ([api-mcp](../../raw/sources/2026-12-11-quartr-api-mcp.md), 2026-12-11).
- Coverage claims differ by page and date: 18,000+ companies, 65+ markets, 50m+ documents (API page, 2026-12-11); 15,000+ and 14,250+ companies elsewhere in 2026-07 captures. Company claims.
- Quartr brings its own collected content (company-published IR material), not the customer's subscriptions. History depth and point-in-time handling: unverified.

## Delivery & access

- Sold direct: Quartr Pro (web/mobile), Quartr API (production credentials and portal, enterprise SLAs), Quartr MCP. No aggregator channel sourced.
- API returns raw source PDFs or parsed markdown with tables and figures, with consistent company/event IDs. Live transcripts described as "near-zero latency" (vendor wording).
- Pricing is not published: Pro offers multi-seat and enterprise deals, API enterprise and bundle options; contact sales. A free mobile app exists ([api-mcp](../../raw/sources/2026-12-11-quartr-api-mcp.md); [homepage](../../raw/sources/2026-07-20-quartr-homepage.md)).

## AI readiness

- MCP server with read-only tools, usable from Claude, ChatGPT/Codex, Perplexity Pro and other MCP clients; included in a Pro subscription (2026-12-11).
- API marketed as "structured for AI"; markdown parsed output.
- Licence terms for LLM use, training and RAG: unverified (FAQ answer and terms not retrievable). Redistribution terms: unverified.

## Traction

- Named customers on the site: Stifel, Yahoo Finance, Montanaro, Perplexity, Janus Henderson, Wood Mackenzie, DNB Carnegie, Rogo ([homepage](../../raw/sources/2026-07-20-quartr-homepage.md), [traction](../../raw/sources/2026-07-28-quartr-traction.md)). Hedge-fund use-case page adds Pictet, Nordea, GAM, AP3, BCG, Triton and ABG, with a GAM testimonial ([traction-pass2](../../raw/sources/2026-07-28-quartr-traction-pass2.md)).
- Company claims 800+ financial institutions and technology companies, ~120% net revenue retention and triple-digit growth; "some of the largest hedge funds" are unnamed ([funding](../../raw/sources/2026-12-11-quartr-funding.md), 2026-07/08).
- Funding (recorded, not scored): $18M announced 2026-07 led by Altos Ventures with SEB; earlier $10M (2025) and $6M (2024-10) per trade press. Over 140 staff ([about](../../raw/sources/2026-07-20-quartr-about.md)).

## Position

An IR-content specialist competing on first-party sourcing and live-event coverage with transcript and research-search platforms (see [Transcripts, Research & Search](../categories/transcripts-research-search.md)). It is narrower than aggregators that bundle broker research and expert calls, but exposes API and MCP access directly. Buy direct; no reseller channel is sourced.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the sources read; no acquirer or parent found.
- Contradiction: the press release text says $18M, the earlier capture and the URL slug say $15M; the announcement date is given as 2026-07-27 (page) vs 2026-07-24 (capture). Page text used.
- Coverage figures vary across pages and dates (14,250 / 15,000 / 18,000+ companies).
- Cumulative funding totals disagree across aggregators ($23M-$40M); not reconciled.
- No hedge fund is named as a customer; usage claims are the company's.

## Sources

- [quartr-about](../../raw/sources/2026-07-20-quartr-about.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [quartr-homepage](../../raw/sources/2026-07-20-quartr-homepage.md) (retrieved 2026-07-20; imported)
- [quartr-traction-pass2](../../raw/sources/2026-07-28-quartr-traction-pass2.md) (retrieved 2026-07-28; imported)
- [quartr-traction](../../raw/sources/2026-07-28-quartr-traction.md) (retrieved 2026-07-28; imported)
- [quartr-funding](../../raw/sources/2026-12-11-quartr-funding.md) (retrieved 2026-12-11)
- [quartr-api-mcp](../../raw/sources/2026-12-11-quartr-api-mcp.md) (retrieved 2026-12-11)

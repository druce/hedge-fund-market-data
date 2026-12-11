---
name: Guidepoint
slug: guidepoint
kind: vendor
aka: []
website: https://www.guidepoint.com/
company: null
parent_page: null
categories: [expert-networks]
subcategory: call-brokering-networks
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2003
hq: New York, NY, US
funding: unverified
hf_traction: 'Company claim only (hedge-fund page, 2026-12-11): serves hedge-fund teams; no named funds or counts found'
asset_classes: [multi-asset]
data_types: [expert-calls, transcripts, alternative-data]
delivery: [web-app, api, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: 'restricted: MCP requires an active Insights subscription; queries/outputs not used to train Guidepoint or third-party models (company page, 2026-12-11); transcript reuse terms unverified'
available_via: []
direct: 'true'
rating: 4
rating_note: Top-tier expert network (2003, 2,000+ staff, 5,000+ clients claimed); no named funds or pricing sourced; adoption inferred from scale.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---


## What it is

Expert network that connects investors, consultants and corporates with vetted industry experts for paid calls, surveys and a library of call transcripts, with an AI layer (AskGp, MCP connectors) on top. Hedge funds and other institutional investors are one of its stated client segments. It was founded in 2003 and is headquartered in New York.

## Data & coverage

- Expert network: company claims 1.75M+ to 2M+ advisors across 300+ industries (the company's own pages give both figures, 2026-12-11).
- Transcript library: "more than 150,000 compliance-reviewed transcripts", with "more than 5,000 new expert interviews" added monthly (company press release, 2026-11-19). The about page says 150,000+.
- Other products: surveys, Healthcare Intelligence (qSight data), and Guidepoint Tracker, an alternative-data product the company says launched in 2007.
- History depth, point-in-time handling and update cadence beyond the above: unverified.

## Delivery & access

Sold direct through the Guidepoint360 web platform (Network, Library, AskGp), with API, mobile app and MCP access listed on the company site. Pricing is unverified; the MCP page mentions "Insights subscription" and "PayGo" contract types, so at least a subscription and a pay-as-you-go model exist. No aggregator channel found.

## AI readiness

- MCP connector for ChatGPT, Claude, Gemini and Perplexity, plus any MCP-compatible tool; searches the library, schedules experts, returns survey data. Requires an active Guidepoint Insights subscription (not PayGo-only), enabled in about 24 to 48 hours.
- Stated terms: client queries and outputs are "not used to train or fine-tune Guidepoint models or third-party foundation models." Rights to reuse transcripts in client RAG beyond the connector are unverified (Data Sharing Addendum not retrieved).
- Partnership with [Rogo](rogo.md) announced 2026-11-19 puts the library inside Rogo for Guidepoint clients.

## Traction

Company claims 5,000+ client organizations and 2,000+ employees (2026-12-11). Its hedge-fund page names no funds and gives no count; search snippets showed conflicting marketing claims ("5 of the largest" vs "9 of the top 10") that could not be confirmed in a fetched source and are not used. A third-party ranking of Guidepoint as the second-largest expert network was seen only in a search summary and is unverified. Funding: unverified; no investment round found.

## Position

One of the largest call-brokering networks, in the same tier as [AlphaSights](alphasights.md). Its differentiator in this wiki's frame is the AI distribution: a vendor-run MCP server and a Rogo integration, so call transcripts can feed an analyst's AI workflow without a separate data license. Buy direct; no aggregator route found.

## Flags

- Per the seed sheet (2026-12-11): "Independent (private); ownership unverified". Company pages do not state ownership; the status `independent` rests on no ownership event being found, not on a source. Owner/investors unverified.
- Hedge-fund client counts conflict across marketing claims; none sourced.
- Expert counts differ on the company's own pages (1.75M+ vs 2M+).
- Pricing and redistribution terms unverified.

## Sources

- [Company and hedge-fund pages](../../raw/sources/2026-12-11-guidepoint-company.md) (retrieved 2026-12-11)
- [Guidepoint MCP page](../../raw/sources/2026-12-11-guidepoint-mcp.md) (retrieved 2026-12-11)
- [Rogo partnership press release](../../raw/sources/2026-12-11-guidepoint-rogo-partnership.md) (retrieved 2026-12-11)

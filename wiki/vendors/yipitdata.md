---
name: YipitData
slug: yipitdata
kind: vendor
aka: []
website: https://www.yipitdata.com/
company: null
parent_page: null
categories: [alternative-data]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2013
hq: "New York, NY"
funding: "Series E up to $475M led by Carlyle, 2021-12-06"
hf_traction: "Company claim: 400+ investment funds and corporations (2021-12-06); 650+ customers (2026-07-20). No named fund found."
asset_classes: [equities]
data_types: [alternative-data, kpis, estimates]
delivery: [web-app, mcp-server]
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
rating_note: "Scaled alt-data vendor (650+ customers claimed, Carlyle-backed); named fund adoption unsourced, so held at 4."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Alternative-data and market-intelligence provider that sells transaction-based consumer and B2B spend analytics, research reports and Key Metrics to investors and corporations. Founded 2013 in New York per its About page ([about](../../raw/sources/2026-07-20-yipitdata-about-founding.md)).

## Data & coverage

- Homepage claims (2026-12-11): a 14M+ consumer panel, $1.8T+ annual B2B software and AI spend, 500,000+ companies, 40+ always-on sources including transaction data, consumer receipts and cloud spend ([homepage](../../raw/sources/2026-12-11-yipitdata-homepage-current.md), [earlier fetch](../../raw/sources/2026-07-20-yipitdata-homepage-product.md)). These are company claims.
- Investor verticals: Consumer (1M+ brands) and AI & Software (250K+ companies). Outputs include market share, revenue estimates for public and private companies, SKU-level data incl. private label, and Key Metrics (QTD Y/Y growth, KPI history).
- Point-in-time treatment and history depth are not stated in any cached source.

## Delivery & access

- Research reports and Key Metrics via the YipitData portal and an MCP server ([MCP](../../raw/sources/2026-12-11-yipitdata-mcp.md)). Other delivery channels (API, files, cloud share) are not stated in cached sources.
- Pricing is not published; the site offers "Book a demo".

## AI readiness

- "Insight Agent" answers plain-language questions with cited sources and panel sizes (homepage).
- Research & Metrics MCP: v1.0 launched 2026-06-22; v1.2 on 2026-07-10. Search/fetch reports as Markdown, query Key Metrics time series, publishing calendar. Works with Claude Code, Claude Cowork, Codex and ChatGPT Enterprise; access is entitlement-gated per customer account ([MCP](../../raw/sources/2026-12-11-yipitdata-mcp.md)).
- Licence terms for LLM training/RAG on the underlying data: unverified.

## Traction

- Company claims: 650+ customers across investors, brands and retailers (About page, 2026-07-20); "over 400 investment funds and corporations" at the 2021-12-06 Series E ([funding](../../raw/sources/2026-07-20-yipitdata-funding-and-legal.md)).
- Named customers on the homepage are corporates (Walmart, Fiskars, Worthington, GreatStar, Mayzon); no named hedge fund found.
- Business Insider (2025-01, via search snippet only) describes Yipit and rival M Science as alt-data providers "ubiquitous across hedge funds", in coverage of their trade-secret litigation (SDNY 1:25-cv-00621, filed 2025-01-21).
- Funding (recorded, not scored): Series E of up to $475M led by Carlyle, announced 2021-12-06, valuation above $1B.

## Position

One of the larger independent alt-data vendors, selling to both public-equity investors and corporates. Competes with M Science, Consumer Edge and card-panel vendors. Its 2026 MCP launch puts it among the alt-data vendors with an agent-ready channel. Rated 4 on scale and sustained press; hedge-fund adoption rests on company claims and one secondary report.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Carlyle led a 2021 Series E; whether Carlyle holds control is unsourced, so status stays independent per the seed.
- Business Insider litigation details are from a search snippet; a reported settlement is unverified.
- Founding history as the Yipit deals site (circa 2009-2010) is secondary-source only.
- Delivery beyond portal/MCP, history depth, point-in-time and licence terms are unverified.

## Sources

- [yipitdata-about-founding](../../raw/sources/2026-07-20-yipitdata-about-founding.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [yipitdata-funding-and-legal](../../raw/sources/2026-07-20-yipitdata-funding-and-legal.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [yipitdata-homepage-product](../../raw/sources/2026-07-20-yipitdata-homepage-product.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [homepage current](../../raw/sources/2026-12-11-yipitdata-homepage-current.md) (retrieved 2026-12-11)
- [MCP](../../raw/sources/2026-12-11-yipitdata-mcp.md) (retrieved 2026-12-11)

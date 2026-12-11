---
name: FactSet
slug: factset
kind: parent
aka: []
website: https://www.factset.com/
company: null
parent_page: null
categories: [terminals-platforms]
subcategory: null
listed: true
status: public
ownership_note: "Public: NYSE and NASDAQ, ticker FDS; S&P 500 member since 2021-12 (FY2025 10-K)"
verify_after: null
founded: 1978
hq: "Norwalk, Connecticut, US"
funding: "public company; listed since 1996-06"
hf_traction: "Hedge funds listed among client types and Institutional Buyside firm type in FY2025 10-K (as of 2025-08-31); individual funds not named"
asset_classes: [multi-asset]
data_types: [prices-realtime, fundamentals, estimates, ownership-holdings, reference-data]
delivery: [terminal-desktop, api, cloud-share, mcp-server, excel-add-in]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 5
rating_note: S&P 500 listed, $2.32B FY2025 revenue, ~9,000 clients, hedge funds named in client base; named Bloomberg/LSEG/S&P competitor
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Multi-asset financial data and analytics platform, sold as a desktop/mobile workstation, portfolio analytics, and enterprise data feeds and APIs. FactSet describes itself as a "global financial digital platform and enterprise solutions provider"; it was founded in 1978 and is headquartered in Norwalk, Connecticut ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). Its stated largest competitors are Bloomberg, S&P Global Market Intelligence and LSEG Data & Analytics. As of 2025-08-31 it had about 9,000 clients and over 237,000 users, including hedge funds.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [FactSet Portfolio Analytics & Risk](factset-portfolio-analytics-risk.md) | [Risk & Factor Models](../categories/risk-factor-models.md) | Portfolio analytics, performance and risk workflows; FactSet also describes middle-office managed services around them ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). Product detail on its own page. | unverified |
| [FactSet CallStreet](factset-callstreet.md) | [Transcripts & Research Search](../categories/transcripts-research-search.md) | Unverified at parent level; see product page. | unverified |
| [FactSet StreetAccount](factset-streetaccount.md) | [News & Sentiment Feeds](../categories/news-sentiment.md) | Unverified at parent level; see product page. | unverified |
| Workstation (desktop, mobile, web) | [Terminals & Platforms](../categories/terminals-platforms.md) | Configurable desktop and mobile platform, plus a web-based workstation for wealth clients; Microsoft Office tools ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). | n/a (the platform itself) |
| Enterprise data feeds and APIs | [Terminals & Platforms](../categories/terminals-platforms.md) | "comprehensive data feeds" and APIs; curated datasets and turnkey APIs for partners ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). | yes (FactSet-direct) |
| CUSIP Global Services (CGS) | [Reference Data](../categories/reference-data.md) | Exclusive issuer of CUSIP and CINS identifiers; US ISIN numbering agency and substitute agency for more than 30 other countries ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). No separate wiki page. | unverified |
| MCP server (AI-ready data) | [Terminals & Platforms](../categories/terminals-platforms.md) | Nine datasets via MCP from 2025-12-16: fundamentals, consensus estimates, ownership, M&A, pricing, people, events, supply chain, geographic revenue exposure ([release mirror](../../raw/sources/2026-12-11-factset-mcp-ai-ready-data.md)). | yes |

Third-party content: FactSet states that "many third-party content providers" supply information included in its products, and that its data inventory spans "industry, proprietary and third-party data" ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). In 2020-05, 34 of 58 datasets on Snowflake were third-party, delivered via the Open:FactSet Marketplace ([source](../../raw/sources/2026-12-11-factset-snowflake-and-rms-sale.md)). A bond-pricing example: MarketAxess CP+ is available in the FactSet Workstation per a 2025-09-09 trade-press report (see [MarketAxess CP+ source](../../raw/sources/2026-12-11-marketaxess-cp-factset-distribution.md)). A full list of redistributed providers: unverified.

FactSet also sold its RMS Partners research-management business to BlueMatrix (announced 2025-09-16) and became BlueMatrix's preferred data provider ([source](../../raw/sources/2026-12-11-factset-snowflake-and-rms-sale.md)); see [BlueMatrix](bluematrix.md).

## Data & coverage

Per the FY2025 10-K, FactSet describes "multi-asset class data and solutions", citing granular industry data, real-time market data, fund data and sustainable finance as areas of expansion. The MCP release names fundamentals, consensus estimates, ownership, global M&A, pricing, people profiles, events, supply chain and geographic revenue exposure. Point-in-time status, history depth and asset-class-level coverage counts: unverified (not stated in cached sources). The 2020 Snowflake listing mentioned point-in-time consensus estimates among 24 proprietary feeds.

## Delivery & access

- Desktop and mobile workstation, web workstation (wealth), Microsoft Office tools, data feeds, cloud-based solutions and APIs ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)).
- Cloud: datasets on Snowflake since 2020-05 (58 datasets at launch; current listing not verified), see [Snowflake Marketplace](snowflake-marketplace.md). A Databricks Marketplace / Delta Sharing offering is referenced by a conference session page only (unverified).
- MCP server generally available from 2025-12-16 ([release mirror](../../raw/sources/2026-12-11-factset-mcp-ai-ready-data.md)).
- Pricing: revenue is from subscriptions; ASV counts clients at $10,000 and above. List prices unverified.

## AI readiness

FactSet announced a production MCP server on 2025-12-16 with nine datasets, after a beta it said involved 45 firms. A Portfolio Analytics MCP was reported (search summary only, not opened) as a limited release on 2026-06-26. The 10-K says AI is "embedded across" its offerings. Licence terms for LLM use, training or RAG: not stated in cached sources, `ai_use_terms: unverified`. The release says nothing on pricing or terms.

## Traction

- As of 2025-08-31: 8,996 clients (ASV of $10,000 and above) and 237,324 users; fiscal 2025 revenue $2,321.7 million; Organic ASV $2,370.9 million, up 5.7%; ASV retention above 95%, client retention 91% ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)).
- Buy-side clients are about 82% of Organic ASV and "primarily include institutional asset managers, wealth managers, asset owners, partners, hedge funds and corporate clients". Individual hedge funds are not named in the cached sources.

## Position

Lists Bloomberg, S&P Global Market Intelligence and LSEG as its largest competitors, and BlackRock Aladdin, MSCI and Morningstar among others. It sells workstation seats and also licenses data feeds, APIs and cloud datasets, so it can be both an aggregator and a direct source, and it distributes third-party content alongside its own. It owns CUSIP issuance globally via CGS. Compared with Bloomberg, scale and buy-side adoption are documented here only through FactSet's own filing.

## Flags

- Seed-sheet note "Public (NYSE: FDS)" confirmed by the FY2025 10-K (NYSE and NASDAQ, "FDS").
- FactSet fiscal 2026 results (including a reported organic ASV of about $2.56B at year end) were seen only in a search summary of a secondary article and are not cached; figures here are fiscal 2025.
- 2026-06-26 Portfolio Analytics MCP: search summary only; the primary release was not openable (403/timeouts).
- Databricks Marketplace listing: unverified (session page snippet only). Snowflake listing is a 2020 snapshot.
- RMS Partners sale to BlueMatrix: announced 2025-09-16 per the BlueMatrix blog; no completion date given on that page. The seed register's "FactSet RMS 2025-09" note on BlueMatrix is consistent, but close is unconfirmed.
- Product pages for CallStreet, StreetAccount and Portfolio Analytics & Risk are unresearched stubs at the time of writing; their bundle cells here are placeholders.

## Sources

- [FactSet FY2025 Form 10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md) (retrieved 2026-12-11)
- [MCP server / AI-ready data](../../raw/sources/2026-12-11-factset-mcp-ai-ready-data.md) (retrieved 2026-12-11)
- [Snowflake listing and RMS sale](../../raw/sources/2026-12-11-factset-snowflake-and-rms-sale.md) (retrieved 2026-12-11)
- [MarketAxess CP+ in FactSet Workstation](../../raw/sources/2026-12-11-marketaxess-cp-factset-distribution.md) (existing source, retrieved 2026-12-11)

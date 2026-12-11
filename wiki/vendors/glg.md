---
name: GLG
slug: glg
kind: vendor
aka: [GLG (Gerson Lehrman Group), Gerson Lehrman Group]
website: https://glg.com/
company: null
parent_page: null
categories: [expert-networks]
subcategory: call-brokering-networks
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 1998
hq: New York, NY, USA
funding: SFW Capital Partners acquired a 43% interest 2015-12-17 (S-1, 2021); Silver Lake, Bessemer also listed as backers (Wikipedia); IPO filed 2021-10, withdrawn 2022-03
hf_traction: 'Client mix per S-1 (2021-06-30): 2,700+ subscription clients incl. 500 public equity investment firms and 800 PE funds; no named funds; filing gives no hedge-fund revenue share'
asset_classes: [multi-asset]
data_types: [expert-calls, transcripts]
delivery: [web-app, flat-files-sftp, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: 'permitted: via GLG MCP connector (OAuth, per-user entitlement); GLG states it does not use client data to train AI models; external-LLM licence for feed transcripts unverified'
available_via: [bloomberg, factset]
direct: 'true'
rating: 5
rating_note: 'One of the largest expert networks: $589M 2020 revenue, 2,700+ clients per S-1; transcripts on Bloomberg and FactSet; no named funds.'
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Expert network that connects investors, consultants and corporates with vetted industry experts for paid calls and meetings, and sells a library of attributed expert-call transcripts.

Founded 1998 in New York by Mark Gerson and Thomas Lehrman; began as a publisher of guidebooks for institutional investors and moved to expert-network subscriptions in 1999 ([Wikipedia](../../raw/sources/2026-12-11-glg-wikipedia.md)). Privately held; CEO Gemma Postlethwaite since July 2023 per Wikipedia. The brand site moved from glginsights.com to glg.com (301 redirect, 2026-12-11).

## Data & coverage

- Expert calls and meetings drawn from a network of about 1,000,000 profiled members in 160+ countries (S-1, 2021-06-30; the company no longer states a count on its homepage) ([S-1 extract](../../raw/sources/2026-12-11-glg-s1-2021.md)).
- Expert Content Library: attributed, compliance-reviewed transcripts. The feed page states 25,000+ transcripts and 450+ added monthly (2026-12-11); archive start date not stated. Earlier counts: nearly 20,000 (Bloomberg release, 2023-07-12), 15,000+ (FactSet release, 2023-09-14).
- Other lines named: Research, Events, Advisory & Placements, and GLG Frontier (expert judgment for AI labs) ([site and feed](../../raw/sources/2026-12-11-glg-content-feed-mcp.md)). The 2021 S-1 named GLG Direct, GLG Research and GLG Syndicated Insights as product suites.
- Revenue: $572.2M (2019), $589.1M (2020), 90% recurring; Wikipedia gives $650M for 2021 (secondary).

## Delivery & access

- myGLG web platform for calls and library access.
- Expert Content Feed: SFTP push of PDFs and JSON metadata to a client folder, set up in about two weeks; a 60-day trial with up to 100 downloads is offered. Pricing and licence terms are not published. "An API access option is currently in development" (feed page, 2026-12-11), although another GLG page mentions API connections: conflicting, treat API as not generally available.
- Third-party channels, per GLG/partner releases ([distribution press](../../raw/sources/2026-12-11-glg-distribution-press.md)): [Bloomberg](bloomberg.md) Terminal Document Search (2023-07-12; DS <GO>); [FactSet](factset.md) Workstation Document Search (2023-09-14); [Rogo](rogo.md) integration with a client's own call history (2026-11-12).
- Pricing model: subscription per the S-1 (recurring revenue, "subscription Clients"); rates not found.

## AI readiness

- GLG MCP connector announced 2026-07-22 and listed as live in Claude's connector directory; queries a client's call transcripts and summaries plus the Expert Content Library, OAuth per user, only content the user is entitled to. A ChatGPT route is described inconsistently (roadmap vs. available).
- Stated terms: "GLG does not use client data to train or improve any AI or foundational model"; compliance tooling for review, redaction, holds, download controls and retention. Whether delivered feed transcripts may be loaded into a fund's own LLM or RAG system is not stated on the pages read: unverified.
- myGLG AI tools (Ask, Match, Gather incl. AI-moderated calls, Synthesize) are vendor descriptions.

## Traction

- S-1 (as of 2021-06-30): 2,700+ subscription clients, 60,000+ client users, including "500 public equity investment firms" and "800 global private equity funds". No named hedge funds and no hedge-fund revenue share found.
- Distribution by Bloomberg, FactSet and Rogo is evidence of standing with buy-side workflows; the homepage carries an unnamed hedge-fund-analyst testimonial.

## Position

Alongside [AlphaSights](alphasights.md), [Guidepoint](guidepoint.md) and [Third Bridge](third-bridge.md), one of the large call-brokering networks. Distinct in having filed an S-1 with audited scale and in selling transcripts through the two main terminal platforms. Rated 5 on documented scale and category-defining position despite no named fund customers.

## Flags

- Per the seed sheet (2026-12-11): "Independent (private)". Consistent with the S-1 and Wikipedia (privately held; SFW held 43% in 2015). Current ownership not re-confirmed after the withdrawn 2022 IPO.
- Scale figures date from 2020-2021; no current revenue or client count found.
- Only the first ~25% of the S-1 text was read; the principal-stockholder table and any hedge-fund revenue share were not reviewed.
- Transcript counts differ across 2023 and 2026 sources (different dates and definitions).
- Press releases dated 2026-07-22 and 2026-11-12 are company releases, read via wire reposts.

## Sources

- [SEC S-1 extract, 2021](../../raw/sources/2026-12-11-glg-s1-2021.md) (retrieved 2026-12-11)
- [Wikipedia summary](../../raw/sources/2026-12-11-glg-wikipedia.md) (retrieved 2026-12-11)
- [Feed, MCP and site pages](../../raw/sources/2026-12-11-glg-content-feed-mcp.md) (retrieved 2026-12-11)
- [Distribution and MCP press releases](../../raw/sources/2026-12-11-glg-distribution-press.md) (retrieved 2026-12-11)

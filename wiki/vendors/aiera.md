---
name: Aiera
slug: aiera
kind: vendor
aka: []
website: https://aiera.com/
company: "BlueMatrix"
parent_page: bluematrix
categories: [transcripts-research-search]
subcategory: null
listed: true
status: acquired
ownership_note: "Acquired by BlueMatrix (Thoma Bravo majority-owned); close announced 2026-11-12, terms undisclosed"
verify_after: null
founded: 2018
hq: New York
funding: "Series A ~$7M (2020); extension $17.5M (2023-06); Series B $25M (2025-06-09); investors incl. Fin Capital, Flybridge, HSBC Ventures, Franklin Templeton, Macquarie, Citi (per cached sources)"
hf_traction: "No named hedge fund customers; 2025-06 company claim of Buy-Side Advisory Council of a dozen long-only and hedge-fund firms (unnamed); HSBC Ventures page claims hedge funds among users"
asset_classes: [equities]
data_types: [transcripts, audio-events, broker-research, expert-calls, filings, news, ai-research]
delivery: [api, mcp-server, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: Established event-transcript/AI research platform, 15k+ equities; now BlueMatrix-owned; no named funds
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI-enabled platform for permissioned access to broker research, expert insights, live-event transcripts, filings and news. Founded in 2018 by Ken Sena (CEO, formerly Wells Fargo Securities and Evercore ISI internet research) and Bryan Healey (CTO), it is headquartered in New York. BlueMatrix completed its acquisition of Aiera on 2026-11-12, financial terms undisclosed; Aiera is now part of the [BlueMatrix](bluematrix.md) group (Thoma Bravo majority-owned).

## Data & coverage

Company claims (homepage, 2026-12-11): 15,000+ global equities monitored including 100+ macro and regulatory entities; 50,000+ tracked events with documents and filings; human-reviewed transcripts claimed at 99.9% accuracy, with real-time AI transcripts; real-time and historical content. Content types: broker research, expert insights (including Third Bridge content), event transcripts, SEC filings, documents, news. Aiera says it was built with a consortium of banks and research firms (Bank of America, Barclays, Bernstein, Citi, Deutsche Bank, Evercore, HSBC, Jefferies, Macquarie, Third Bridge, UBS per the 2026-07-20 homepage capture). History depth and point-in-time: unverified.

## Delivery & access

Enterprise APIs, MCP connectors (including a Core Data MCP) with connector libraries for Anthropic, OpenAI and Microsoft Azure, embeddable custom components, and desktop and mobile apps. Pricing is not published; enterprise pricing by demo request (2026-12-11). Sold directly; no aggregator listing found in cached sources. Latency labels beyond "real-time" marketing wording are `unverified`.

## AI readiness

Built for LLM use: MCP server and connector libraries, language-model enrichment services (contextual retrieval, ontology-driven discovery). The company describes entitlement-based access controls, transparent sourcing, audit trails and attribution. Specific licence terms for LLM use, training or RAG are not on the homepage; Terms of Service not read: unverified. Microsoft joined as a strategic technology partner providing Azure infrastructure (2025-06 funding release).

## Traction

No named hedge fund or asset manager customers found. HSBC Ventures' investment page claims adoption among asset managers, hedge funds and research organizations, unnamed. The 2025-06-09 Series B release (company) cites ten large research firms joining the board and a Buy-Side Advisory Council of a dozen long-only and hedge-fund firms, names not disclosed. Funding: Series A ~$7M (2020), $17.5M extension (2023-06), $25M Series B (2025-06-09); funding is recorded, not scored.

## Position

An AI-native transcripts and research-delivery layer, competing with transcript and research-search tools in this category. With BlueMatrix it pairs an AI distribution product with sell-side research publishing, so its sell-side backing is a distinguishing feature and its buy-side adoption is claimed rather than evidenced. Rated 3: real product, credible backing and press, scale not established, no named funds.

## Flags

- Seed sheet said "Acq. by BlueMatrix (2026-11-12, terms undisclosed)": now sourced to the Thoma Bravo close release (cached for the BlueMatrix page), which also gives the 2026-10-08 announcement. One aggregator (privsource) lists 2026-10-09 as completion; the primary release date of 2026-11-12 is used.
- Ownership note set from the BlueMatrix deal source; parent_page set to BlueMatrix.
- Backer lists differ across sources: the close release names Fin Capital and Flybridge as lead investors and "ten global research providers"; the homepage capture lists a bank consortium. Not contradictory but not reconciled.
- Latency, history depth, point-in-time, redistribution and AI-use licence terms: unverified.

## Sources

- [Homepage, current](../../raw/sources/2026-12-11-aiera-homepage-current.md) (retrieved 2026-12-11)
- [BlueMatrix completes Aiera acquisition](../../raw/sources/2026-12-11-bluematrix-aiera-acquisition.md) (retrieved 2026-12-11)
- [aiera-founders](../../raw/sources/2026-07-20-aiera-founders.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [aiera-funding](../../raw/sources/2026-07-20-aiera-funding.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [aiera-homepage](../../raw/sources/2026-07-20-aiera-homepage.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)

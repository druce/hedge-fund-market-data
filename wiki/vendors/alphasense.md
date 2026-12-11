---
name: AlphaSense
slug: alphasense
kind: parent
aka: []
website: https://www.alpha-sense.com/
company: null
parent_page: null
categories: [transcripts-research-search]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2011
hq: "New York City"
funding: "$350M round at $7.5B valuation, announced 2026-06 (total well over $1B)"
hf_traction: "Company claim (2026-06): 75% of top hedge funds, 80% of top asset managers; investors include D. E. Shaw Ventures and Viking Global per funding release"
asset_classes: [equities]
data_types: [filings, transcripts, broker-research, expert-calls, news, research-search, ai-research]
delivery: [web-app, api, mcp-server, excel-add-in]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: "restricted: MCP/Agent API only for Enterprise Suite clients; per-user OAuth; models must be zero-data-retention"
available_via: []
direct: "true"
rating: 5
rating_note: Category-defining research search; $600M+ ARR (company claim) and 75% of top hedge funds claimed; funds named only as investors.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI-enabled market-intelligence and research-search platform that combines broker research, filings, transcripts, expert-call transcripts and a client's own documents behind one search and agent interface. As of 2026-12-11 the vendor lists the AlphaSense Platform, SuperAnalyst (an AI agent), SuperAnalyst MCP, Excel and PowerPoint add-ins, connectors, Tegus expert content and "Financial Data" ([homepage](../../raw/sources/2026-12-11-alphasense-homepage.md)). It was founded in 2011 by Jack Kokko and Raj Neervannan and is headquartered in New York ([funding](../../raw/sources/2026-07-20-alphasense-funding.md)).

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Tegus](tegus.md) | [Expert Networks & Expert-Call Transcripts](../categories/expert-networks.md) | Expert-call transcript library; AlphaSense completed its $930M acquisition 2024-07-08, and the library was cited at 100,000+ transcripts then ([Tegus deal](../../raw/sources/2026-07-20-alphasense-tegus-acquisition.md)). Sold in-platform as "Tegus Expert Insights" and Expert Call Services ([homepage](../../raw/sources/2026-12-11-alphasense-homepage.md)). | unverified (tegus.com says its content is now part of AlphaSense) |
| [BamSEC](bamsec.md) | [SEC Filings, Ownership & Regulatory Data](../categories/sec-filings-ownership.md) | Self-serve filings search; came with the Tegus deal ([Tegus deal](../../raw/sources/2026-07-20-alphasense-tegus-acquisition.md)). | unverified |
| [Canalyst](canalyst.md) | [Fundamentals & Estimates](../categories/fundamentals-estimates.md) | Financial models; the Tegus site says Canalyst models are now part of AlphaSense. The AlphaSense homepage does not mention Canalyst. | unverified |
| [Stream by AlphaSense](stream-by-alphasense.md) | [Expert Networks & Expert-Call Transcripts](../categories/expert-networks.md) | Expert-interview transcripts; see the product page for the 2021 acquisition. | unverified |
| Carousel (no page) | n/a | AI assistant for building Excel financial models; acquisition announced 2025-10-07, terms undisclosed ([Carousel](../../raw/sources/2026-07-20-alphasense-carousel-acquisition.md)). | unverified |
| SuperAnalyst / MCP / Agent API (no page) | [Transcripts, Research Search](../categories/transcripts-research-search.md) | AI agent and API layer over the content library; Enterprise Suite clients only ([API and MCP](../../raw/sources/2026-12-11-alphasense-api-mcp.md)). | n/a |

Third-party content bundled: the vendor says its library includes "research from hundreds of brokers", filings, earnings calls and news ([API and MCP](../../raw/sources/2026-12-11-alphasense-api-mcp.md)). Which brokers and which news providers are not named in cached sources: unverified.

## Data & coverage

- Company claim (2026-12-11): "500+ million premium financial and business documents", spanning broker research, filings, expert transcripts, financial data and a firm's internal content ([homepage](../../raw/sources/2026-12-11-alphasense-homepage.md)).
- Tegus content at acquisition (2024-07): 100,000+ expert transcripts, 4,000+ public companies of financial coverage, 50+ sectors of comps ([Tegus deal](../../raw/sources/2026-07-20-alphasense-tegus-acquisition.md)).
- Point-in-time, history depth and latency: unverified.

## Delivery & access

- Web platform plus Excel and PowerPoint add-ins and connectors ([homepage](../../raw/sources/2026-12-11-alphasense-homepage.md)).
- Developer portal lists a SuperAnalyst API, an Agent API (GenSearch, ThinkLonger, DeepResearch, MCP tools), and Search, Companies and brokers, Watchlists and trends, Ingestion and User APIs ([API and MCP](../../raw/sources/2026-12-11-alphasense-api-mcp.md)).
- Pricing: no prices published; a Pricing page is linked and a free start is offered (not fetched). Modelled as enterprise on the basis of the Enterprise Suite requirement for agent/MCP access.
- Redistribution terms: unverified.

## AI readiness

- SuperAnalyst MCP exposes the content library to assistants and custom agents. Access requires an Enterprise Suite account; each user signs in by individual OAuth so results follow that user's entitlements; connected AI models must have zero data retention and personal or consumer AI accounts are not permitted (company page, 2026-12-11; [API and MCP](../../raw/sources/2026-12-11-alphasense-api-mcp.md)).
- The vendor claims "sentence-level citations and no hallucinations"; that is a marketing claim, not tested here.
- Carousel adds AI-assisted Excel modelling ([Carousel](../../raw/sources/2026-07-20-alphasense-carousel-acquisition.md)).

## Traction

- Company claims (June 2026): over $600M ARR in Q1 2026, up from $500M in October 2025; 80% of top asset managers and 75% of top hedge funds as clients ([funding](../../raw/sources/2026-07-20-alphasense-funding.md)). No named hedge-fund customers; D. E. Shaw Ventures, Viking Global and Goldman Sachs Alternatives appear as investors.
- Homepage claims 8,000+ enterprise customers (2026-12-11), mostly corporate logos.

## Position

The reference point in research search: it sells the content (broker research, transcripts, expert calls) and the AI layer together, which makes it an aggregator for research content rather than for market data. Rated 5 on scale (company-claimed ARR above $600M) plus claimed near-universal buy-side use; the claims are the vendor's own. Funding ($350M at $7.5B, 2026-06, led by Vitruvian, Accenture Ventures and J.P. Morgan Asset Management) is recorded and not scored.

## Flags

- Seed sheet said "Independent"; consistent with the funding release (private, venture and growth investors), no controlling owner found.
- ARR and top-fund penetration are company claims.
- Tegus-to-AlphaSense relationship for Canalyst and BamSEC rests on the 2024 release and the Tegus site; check the product pages.
- No CLAUDE.md open item names AlphaSense directly; the Aiera and BlueMatrix item is not relevant here.
- Tracxn count of 4 acquisitions (Carousel source) not verified; Stream (2021), Tegus (2024), Carousel (2025) are sourced elsewhere.

## Sources

- [alphasense-homepage](../../raw/sources/2026-12-11-alphasense-homepage.md) (retrieved 2026-12-11)
- [alphasense-api-mcp](../../raw/sources/2026-12-11-alphasense-api-mcp.md) (retrieved 2026-12-11)
- [alphasense-carousel-acquisition](../../raw/sources/2026-07-20-alphasense-carousel-acquisition.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki)
- [alphasense-funding](../../raw/sources/2026-07-20-alphasense-funding.md) (retrieved 2026-07-20; imported)
- [alphasense-tegus-acquisition](../../raw/sources/2026-07-20-alphasense-tegus-acquisition.md) (retrieved 2026-07-20; imported)

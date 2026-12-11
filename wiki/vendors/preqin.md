---
name: Preqin
slug: preqin
kind: vendor
aka: []
website: https://www.preqin.com/
company: BlackRock
parent_page: null
categories: [due-diligence-data-room, terminals-platforms]
subcategory: null
listed: true
status: acquired
ownership_note: Acquired by BlackRock; close announced 2025-03-03 (cash, about US$3.2bn / GBP 2.5bn per BlackRock filings as reported); continues as standalone product and is being integrated into Aladdin/eFront
verify_after: null
founded: 2003
hq: London
funding: unverified
hf_traction: No named hedge-fund clients found (2026-07-28, 2026-12-11); company claims 200,000+ users across fund managers, investors, consultants, banks, per preqin.com 2026-07-20
asset_classes: [private-markets]
data_types: [private-markets-data, entity-data]
delivery: [web-app, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: Free account, Free Benchmarks and Preqin Profiles per preqin.com, 2026-12-11
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 4
rating_note: Category-standard private-markets dataset, BlackRock-owned; 200k+ claimed users, but hedge-fund use not named
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Private-markets data and research platform covering private equity, venture capital, private credit, real estate, infrastructure, secondaries, natural resources and hedge funds, owned by BlackRock since March 2025. Preqin was founded in 2003 as Private Equity Intelligence and is headquartered in London ([Wikipedia summary](../../raw/sources/2026-07-20-preqin-blackrock-acquisition.md)). Products as of 2026-12-11: Preqin Pro (platform), Private Markets Research, Term Intelligence (LPA terms), Benchmarks and Indices, Company Intelligence, Transaction Intelligence, Sustainability, Enterprise Data Solutions and Preqin MCP ([source](../../raw/sources/2026-12-11-preqin-products-mcp.md)).

## Data & coverage

- Entity data on investors, fund managers, funds, fund performance, fund terms, service providers, assets and portfolio companies; deals and exits; ESG data; research reports (per preqin.com, 2026-12-11).
- Stated scale on the MCP page (as of 2026-09): 250,000+ funds, 39,500+ investors monitored, 854,000+ deals and exits, 73,000+ funds with performance data (company claim).
- May 2026: Aladdin added private-credit coverage across closed-end funds, BDCs and semi-liquid vehicles within Preqin Pro ([source](../../raw/sources/2026-07-28-preqin-traction.md)).
- Point-in-time treatment, history depth and update latency: unverified.

## Delivery & access

- Web platform (Preqin Pro) and subscription research.
- Enterprise Data Solutions for "flexible" delivery into internal applications and workflows; specific formats (API, files, cloud share) are not named on the public page, so they are recorded as unverified.
- Preqin benchmarks are available inside BlackRock Aladdin; Preqin data was integrated into Aladdin's eFront platform in February 2026 ([source](../../raw/sources/2026-07-28-preqin-traction.md)). BlackRock said at close that Preqin stays available standalone ([source](../../raw/sources/2026-12-11-preqin-blackrock-close.md)).
- Not found in this pass: Snowflake or other marketplace listing, Excel add-in.

## AI readiness

- Preqin MCP: private-markets data for AI workflows, covering firms, funds, investors, deals and assets; listed on the ChatGPT Marketplace and ChatGPT for Financial Services; access "operates within existing entitlement and permission frameworks" ([source](../../raw/sources/2026-12-11-preqin-products-mcp.md)). Pricing is by demo request.
- Third-party AI platforms carry Preqin data: Hebbia (announced 2026-01-19), and RavenPack/Bigdata.com and iConnections per search results (not opened).
- Licence terms for AI use of bulk data (training, redistribution to LLMs): unverified; the public pages link only to general Terms & Conditions.

## Traction

- Company claims 200,000+ professionals across fund managers, institutional investors, consultants, banks, placement agents and others ([source](../../raw/sources/2026-07-20-preqin-product-customers.md)).
- Two searches (2026-07-28, 2026-12-11) found no named hedge-fund customers; client pages describe users only in aggregate ([source](../../raw/sources/2026-07-28-preqin-traction.md)). Core users appear to be LPs, GPs and allocators rather than trading desks.
- BlackRock continued investment after close: Aladdin Preqin Benchmarks and Indices expansion (2026-07) and private-credit expansion (2026-05).

## Position

A category-standard source for private-markets fund, investor and performance data, now inside BlackRock. For a hedge fund the relevance is mainly allocator and investor research, private-credit and private-markets exposure, and capital-raising intelligence, not trading data. Competitors named in the imported summary: PitchBook, Capital IQ, Crunchbase, Tracxn. A buyer should weigh the vendor-neutrality question that comes with a data provider owned by a large asset manager (analysis, not sourced).

## Flags

- Ownership: BlackRock completed the acquisition on 2025-03-03 per BlackRock's press release. Price is not on the release; about US$3.2bn / GBP 2.5bn comes from filing coverage in search results (not opened). The seed sheet's "closed 2025-03" is confirmed. The seed's "announced 2024-07-01" and the imported Wikipedia summary agree; the announcement itself was not re-fetched.
- The imported AI-integration source relies on search snippets and is directional only; the MCP page is the primary source for AI access.
- hf_traction unverified: no named hedge-fund clients found.
- Transaction Intelligence repository size differs between sources: $5.4tn (cached 2026-07-20) vs $14.2tn (2026-12-11). Latest figure is the current page.
- Category: moved from terminals-platforms to due-diligence-data-room by the curator, 2026-12-11 (private-markets data platform; that category's definition covers private-markets platforms); terminals-platforms kept as secondary.

## Sources

- [products and MCP](../../raw/sources/2026-12-11-preqin-products-mcp.md) (retrieved 2026-12-11)
- [BlackRock close](../../raw/sources/2026-12-11-preqin-blackrock-close.md) (retrieved 2026-12-11)
- [preqin-ai-integration](../../raw/sources/2026-07-20-preqin-ai-integration.md) (retrieved 2026-07-20; imported 2026-12-11 from the sibling aisurvey wiki; search snippets only)
- [preqin-blackrock-acquisition](../../raw/sources/2026-07-20-preqin-blackrock-acquisition.md) (retrieved 2026-07-20; imported; Wikipedia summary)
- [preqin-product-customers](../../raw/sources/2026-07-20-preqin-product-customers.md) (retrieved 2026-07-20; imported)
- [preqin-traction](../../raw/sources/2026-07-28-preqin-traction.md) (retrieved 2026-07-28; imported)

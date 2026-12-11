---
name: S&P Capital IQ Pro
slug: sp-capital-iq-pro
kind: product
aka: [S&P Capital IQ Pro (incl. Compustat / Xpressfeed)]
website: https://www.spglobal.com/market-intelligence/en/solutions/products/sp-capital-iq-pro
company: S&P Global
parent_page: sp-global
categories: [terminals-platforms]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of S&P Global Market Intelligence, a division of S&P Global (NYSE: SPGI), per S&P Global press releases 2025-07-15 and 2026-10-06."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "No named hedge-fund customers found. S&P Global names hedge fund managers among target users of its Claude/MCP integration (press release, 2025-07-15); not a customer count."
asset_classes: [multi-asset]
data_types: [fundamentals, transcripts, news, macro-economic, ratings, credit-intelligence, private-markets-data, ai-research]
delivery: [terminal-desktop, excel-add-in, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 4
rating_note: S&P Global product with a multi-year buy-side desktop franchise; hedge-fund use only implied by vendor, no named funds found
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Desktop research platform and data front end from S&P Global Market Intelligence, combining company financials, estimates, transcripts, news, credit, ratings and macro content with Excel and AI tooling.

As of 2026-10-06, S&P describes Capital IQ Pro as covering company, market, credit and economic data, plus documents, news and research, with a ChatIQ conversational AI layer ([release](../../raw/sources/2026-12-11-sp-capital-iq-pro-chatiq-release.md)). The 2023 desktop rebuild integrated IHS Markit data, ChartIQ charting and Kensho ([WatersTechnology](../../raw/sources/2026-12-11-sp-capital-iq-pro-waterstechnology-desktop.md)). Part of the [S&P Global](sp-global.md) bundle; primary category [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md).

## Data & coverage

Per the 2026-10-06 release: content expanded across banking, energy, insurance, macroeconomics, private companies, sustainability, news and alerts; Markit Global Sector Curves and a Rate Profile page (fixed income); RatingsDirect corporate and sector profiles and Credit Memo Builder (credit); With Intelligence private-markets benchmarking; point-in-time trading comparables. Per the 2025-07-15 release, Capital IQ Financials, earnings call transcripts, financial statement line items and security identifiers are accessible through the Kensho API ([release](../../raw/sources/2026-12-11-sp-capital-iq-pro-claude-mcp-release.md)). Coverage counts, history depth, and whether the full database is point-in-time: unverified.

## Delivery & access

- Desktop platform with Excel formulas ("refreshable Capital IQ Pro formulas") and a PowerPoint assistant (ChatIQ Presentations, in Labs as of 2026-10-06).
- Press release wording: "via S&P Global's Capital IQ Pro platform and flexible data feed delivery options" (2025-07-15). Search results suggest Xpressfeed and Snowflake feeds for related S&P datasets, but these are snippet-level leads only ([findings](../../raw/sources/2026-12-11-sp-capital-iq-pro-search-delivery-findings.md)); `available_via` left empty.
- Pricing, seat model and free tier: unverified.

## AI readiness

ChatIQ (natural-language Q&A, screening, charting; Excel modeling assistant; Portfolio Insights in beta as of 2026-10-06). Kensho built an MCP server for its LLM-ready API exposing Capital IQ Financials and transcripts to Claude and other LLMs (2025-07-15). Licence terms for LLM use, training and RAG: unverified; neither release states them.

## Traction

S&P Global's July 2025 release names hedge fund managers, private equity analysts and investment banking analysts as target users but no customers. No named hedge-fund client found. Customer counts: unverified.

## Position

The S&P Global counterpart to FactSet and Bloomberg for fundamentals and credit-linked workflows, strongest on company financials, credit and the IHS Markit/Kensho integrations per the vendor's own descriptions. Comparative market share is unverified.

## Flags

- Per the seed sheet (2026-12-11): "Product of S&P Global (NYSE: SPGI)". Confirmed by S&P press releases (2025-07-15, 2026-10-06).
- Register label includes Compustat / Xpressfeed. Those are separate products; no primary source opened, so their coverage and point-in-time status are not asserted here. Search leads of 2026-12-09/10 (With Intelligence data added to Xpressfeed and Snowflake) are unconfirmed.
- Rating 4, not 5: category-scale vendor, but hedge-fund use rests on vendor wording only; torn, so lower tier.

## Sources

- [ChatIQ / Capital IQ Pro update release](../../raw/sources/2026-12-11-sp-capital-iq-pro-chatiq-release.md) (retrieved 2026-12-11)
- [S&P Global and Anthropic release](../../raw/sources/2026-12-11-sp-capital-iq-pro-claude-mcp-release.md) (retrieved 2026-12-11)
- [WatersTechnology on desktop rebuild](../../raw/sources/2026-12-11-sp-capital-iq-pro-waterstechnology-desktop.md) (retrieved 2026-12-11)
- [Delivery search findings (leads)](../../raw/sources/2026-12-11-sp-capital-iq-pro-search-delivery-findings.md) (retrieved 2026-12-11)

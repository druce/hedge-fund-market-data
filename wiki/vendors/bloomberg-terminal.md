---
name: Bloomberg Terminal
slug: bloomberg-terminal
kind: product
aka: [Bloomberg Terminal / Data License / B-PIPE]
website: https://www.bloomberg.com/professional/
company: Bloomberg L.P.
parent_page: bloomberg
categories: [terminals-platforms]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of Bloomberg L.P. (private); see the parent page for ownership estimates."
verify_after: null
founded: 1981
hq: "New York, NY"
funding: bootstrapped
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [news, broker-research, ai-research]
delivery: [terminal-desktop, excel-add-in, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [per-seat, enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 5
rating_note: Category-defining terminal, 300k+ users (secondary est.); hedge-fund use implied by Bloomberg HF pitch, no named funds.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Desktop financial workstation combining market data, news, research, analytics, messaging and execution for investment professionals. Bloomberg describes coverage of "markets, industries, companies & securities across all asset classes", with proprietary and third-party research, portfolio and risk analytics, Instant Bloomberg (IB) messaging and "integrated execution & order management solutions" ([product and AI pages](../../raw/sources/2026-12-11-bloomberg-terminal-product-ai.md)). It is the anchor product of [Bloomberg](bloomberg.md); the register label also names Data License and B-PIPE, which are enterprise channels described on the parent page.

## Data & coverage

Multi-asset per Bloomberg's own description. Data types named in the Terminal sources: market data and analytics (no field-level detail), news ("more than 30,000 sources" for AI summaries), transcripts and sell-side research. Per-field coverage, history depth and point-in-time scope for Terminal users: unverified. The enterprise catalog labels financials and estimates "point-in-time" ([catalog](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md)), but that is a Data License product, not shown for the Terminal. Latency tiers: unverified (no cached source states them for the Terminal).

## Delivery & access

- **Desktop:** the Terminal itself, plus the Bloomberg Professional mobile app.
- **Excel and code:** BQL via Excel and BQuant (Desktop and Enterprise), per the ASKB launch coverage ([launch](../../raw/sources/2026-12-11-bloomberg-terminal-askb-launch.md)). Credential requirements for the Power BI connector are on the parent page.
- **APIs:** Bloomberg's API library says Terminal users use the Desktop API; the Linux and macOS ARM libraries work only with Server API and B-PIPE ([hedge funds and API](../../raw/sources/2026-12-11-bloomberg-terminal-hedge-funds-api.md)). Whether Server API or B-PIPE need a Terminal: unverified.
- **Enterprise AI:** an "Enterprise MCP" connects a firm's AI applications to Bloomberg data.
- **Channels:** Bloomberg sells the Terminal itself; `available_via` is empty (no source shows resale through another aggregator). Data License and B-PIPE (see [Bloomberg](bloomberg.md)) are separate contracts.
- **Price:** about USD 31,980 per terminal in 2025 and a 6.5% increase from 2025-01-01, per trade summaries cited on the parent page (secondary); `pricing_model` per-seat from that; enterprise per the feed contracts.

## AI readiness

ASKB, a conversational AI interface for the Terminal, was released in beta on 2026-02-23 (agents working in parallel, source attribution, saved Workflows, BQL code generation, support for users' own documents). Bloomberg's AI page also lists AI earnings takeaways, news summaries, a BQuant Assistant and an Enterprise MCP interface ([AI page](../../raw/sources/2026-12-11-bloomberg-terminal-product-ai.md)). No cached source states licence terms for LLM/agent use of Terminal data, redistribution limits, or whether client data trains models: `redistribution` and `ai_use_terms` stay unverified. Terminal data use is understood to be governed by the Terminal Subscription Agreement (secondary; not read).

## Traction

Scale evidence is on the parent page (300,000+ Terminal users, revenue estimates of $13-15B; third-party, users not firms). Bloomberg has a hedge-fund solutions page positioning the Terminal for the buy side, but it names no clients and gives no statistics. The ASKB launch named no buy-side customers. No published list of hedge funds using the Terminal was found. `hf_traction` stays unverified.

## Position

The reference terminal against which [FactSet](factset.md), [LSEG Workspace](lseg-workspace.md) and [S&P Capital IQ Pro](sp-capital-iq-pro.md) are compared; see [Terminals & Platforms](../categories/terminals-platforms.md). Sold only by Bloomberg. It is also the entitlement anchor for several adjacent routes (Desktop API, BQL/Excel, PORT). Rated 5 as a near-universal category standard in the front office by scale and market position; the rating is not backed by a named hedge-fund customer in the cached sources.

## Flags

- Ownership (`company`, `parent_page`) matches the [parent page](bloomberg.md), which cites Semafor and Wikipedia; Bloomberg is private and files nothing.
- bloomberg.com pages returned HTTP 403 earlier in the pilot; this page uses professional.bloomberg.com pages that opened, and search summaries are labelled as such.
- Per the seed sheet (2026-12-11): "Independent (private; Bloomberg L.P.)". Consistent with the parent source, but the Terminal itself is a product of the company; status set to `subsidiary` for the product page.
- Data type list and latency limited to what the Bloomberg pages state; the Terminal Subscription Agreement was not obtained.
- ASKB general availability is known only from a search summary; no GA date sourced.
- Open items check: CLAUDE.md names Bloomberg only for ownership notes (cited on the parent page) and the S3 Partners item (confirmed via S3's release, see parent). Nothing else for this product.

## Sources

- [Terminal product and AI pages](../../raw/sources/2026-12-11-bloomberg-terminal-product-ai.md) (retrieved 2026-12-11)
- [ASKB launch coverage](../../raw/sources/2026-12-11-bloomberg-terminal-askb-launch.md) (retrieved 2026-12-11)
- [Hedge-fund page and API library](../../raw/sources/2026-12-11-bloomberg-terminal-hedge-funds-api.md) (retrieved 2026-12-11)
- [Enterprise catalog (parent source)](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md) (retrieved 2026-12-11)

---
name: Market Data Terminals & Enterprise Data Platforms
slug: terminals-platforms
cluster: prices-trading
csv_label: Market Data Terminals & Enterprise Data Platforms
vendor_count: 12
last_verified: 2026-12-11
---

## Definition

Desktop terminals and enterprise data platforms that bundle prices, fundamentals, news and analytics across asset classes — the aggregators.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Bloomberg Terminal](../vendors/bloomberg-terminal.md) | Desktop financial workstation combining market data, news, research, analytics, messaging and execution for… | subsidiary | true | — | 5 |
| [FactSet](../vendors/factset.md) | Multi-asset financial data and analytics platform, sold as a desktop/mobile workstation, portfolio analytics,… | public | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 5 |
| [ICE Data Services](../vendors/ice-data-services.md) | Enterprise market-data, evaluated-pricing, indices and reference-data business of Intercontinental Exchange,… | subsidiary | unverified | — | 5 |
| [LSEG Workspace](../vendors/lseg-workspace.md) | Desktop, web and mobile financial-data terminal from LSEG that replaced the Refinitiv Eikon product | subsidiary | true | — | 5 |
| [Morningstar Direct](../vendors/morningstar-direct.md) | Fund, ETF and manager research and analytics platform from Morningstar, used by asset managers and allocators… | subsidiary | true | — | 4 |
| [Nasdaq Data Link](../vendors/nasdaq-data-link.md) | Data marketplace and delivery platform from Nasdaq for financial, economic and alternative datasets, built on… | subsidiary | true | — | 4 |
| [Preqin](../vendors/preqin.md) | Private-markets data and research platform covering private equity, venture capital, private credit, real… | acquired | true | — | 4 |
| [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md) | Desktop research platform and data front end from S&P Global Market Intelligence, combining company… | subsidiary | unverified | — | 4 |
| [Koyfin](../vendors/koyfin.md) | Browser-based investment research and charting platform for equities, ETFs and macro data, sold by tiered… | independent | unverified | — | 3 |
| [OpenBB](../vendors/openbb.md) | Open-source financial data-integration layer plus a commercial analyst workspace and AI agents, aimed at… | independent | true | — | 3 |
| [YCharts](../vendors/ycharts.md) | Cloud investment research, charting and client-proposal platform aimed at RIAs, wealth managers,… | pe-owned | true | — | 3 |
| [TIKR](../vendors/tikr.md) | Browser-based stock research platform (TIKR Terminal) for screening, financials, estimates, transcripts and… | independent | unverified | — | 2 |

## Aggregator vs direct

As of 2026-12-11, this category holds the aggregators themselves, so the usual question is reversed. Which of these can you buy direct, and which of their content also reaches you through another channel?

- **Sold direct by the house, with no resale channel sourced.** [Bloomberg Terminal](../vendors/bloomberg-terminal.md) is sold only by Bloomberg. Its `available_via` is empty, and Data License and B-PIPE are separate contracts described on [Bloomberg](../vendors/bloomberg.md). [LSEG Workspace](../vendors/lseg-workspace.md) and [Morningstar Direct](../vendors/morningstar-direct.md) are also sold direct, and neither page shows them sold through another aggregator. [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md) is the same: `available_via` is empty. Search leads suggest Xpressfeed and Snowflake feeds for related S&P datasets, but those are unconfirmed.
- **Direct plus a cloud marketplace.** [FactSet](../vendors/factset.md) sells seats, feeds and APIs, and its datasets have been on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) since 2020-05. That listing is a 2020 snapshot, and a Databricks listing is unverified. [OpenBB](../vendors/openbb.md) is on Snowflake Marketplace as an application, not a dataset, so its `available_via` is empty. [ICE Data Services](../vendors/ice-data-services.md) lists Snowflake as a delivery route, but its marketplace listing was not confirmed.
- **Aggregators in their own right.** [Nasdaq Data Link](../vendors/nasdaq-data-link.md) resells and hosts third-party datasets under one API, priced per dataset. Marketplace listings are unverified. [Preqin](../vendors/preqin.md) is sold direct, and its benchmarks and data also reach users through BlackRock Aladdin and eFront. It also reaches users through AI platforms such as Hebbia (announced 2026-01-19).
- **Low-cost browser tools.** [Koyfin](../vendors/koyfin.md), [YCharts](../vendors/ycharts.md) and [TIKR](../vendors/tikr.md) are web applications sold direct. No API or aggregator channel is documented for any of them; the YCharts API is a search-snippet lead only. TIKR shows [S&P Global](../vendors/sp-global.md) Capital IQ data on its homepage, with no licence seen.
- **Neither route shown.** The pages do not say whether Server API or B-PIPE need a Terminal seat (Bloomberg Terminal), or whether Datastream is a Workspace component (LSEG Workspace).

## How to evaluate

1. **Seat versus feed.** Decide whether you need a workstation or data delivered into your own systems. Bloomberg's Desktop API is the route for Terminal users, while the Linux and macOS ARM libraries work only with Server API and B-PIPE ([Bloomberg Terminal](../vendors/bloomberg-terminal.md)). FactSet also sells feeds, APIs and cloud datasets ([FactSet](../vendors/factset.md)). The low-cost web tools document no API or bulk export ([Koyfin](../vendors/koyfin.md), [TIKR](../vendors/tikr.md)).
2. **Fit to your asset classes.** A multi-asset terminal and a specialist platform are not substitutes. [Preqin](../vendors/preqin.md) is private-markets data and mainly allocator and investor research for a hedge fund. [Morningstar Direct](../vendors/morningstar-direct.md) is strongest for funds, ETFs and manager due diligence. [ICE Data Services](../vendors/ice-data-services.md) is enterprise feeds and evaluated pricing rather than a terminal.
3. **Price transparency and cost model.** Published prices are rare. Bloomberg is about USD 31,980 per terminal in 2025 (secondary). Koyfin lists $0, $39 and $79 per month, and TIKR $0 to $119.95. [Nasdaq Data Link](../vendors/nasdaq-data-link.md) prices per dataset, so cost depends on what you buy. Pricing is unverified for [LSEG Workspace](../vendors/lseg-workspace.md), [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md), Morningstar Direct and [YCharts](../vendors/ycharts.md).
4. **AI access and licence terms.** Several vendors offer an MCP server or AI assistant: ASKB and Enterprise MCP at Bloomberg Terminal, the FactSet MCP (generally available 2025-12-16), the LSEG MCP server, the Preqin MCP, and the ChatIQ and Kensho MCP at S&P Capital IQ Pro. Access generally follows existing entitlements. Contract terms on LLM use, training and RAG are unverified on nearly every page. Only [OpenBB](../vendors/openbb.md) states `ai_use_terms` as permitted, and that covers its own Copilot and agents, not third-party data. Ask for these terms in writing.
5. **Evidence of hedge-fund use.** Rating 5 here rests on scale, not named funds. Ask for buy-side references. FactSet lists hedge funds among client types without naming any ([FactSet](../vendors/factset.md)). ICE's 37-of-top-hedge-funds figure is a 2022 company claim ([ICE Data Services](../vendors/ice-data-services.md)). The OpenBB named clients include a long-only manager.

## Adjacent categories

- [Developer Market-Data APIs](developer-apis.md)
- [Real-Time, Tick & Derivatives Data](realtime-tick-derivatives.md)

## Flags

- **Open ownership change:** [OpenBB](../vendors/openbb.md) announced on 2026-10-01 that its assets move to the non-profit OpenBQ and the Workspace code to FINOS. This is an unconfirmed company notice, with `verify_after` 2027-03-11. Its pricing page now redirects to the homepage, so the 2026-07-20 tiers may be stale.
- **Pending or unconfirmed deals:** FactSet's sale of RMS Partners to BlueMatrix was announced 2025-09-16, and its close is unconfirmed ([FactSet](../vendors/factset.md)). [Nasdaq Data Link](../vendors/nasdaq-data-link.md) rests on trade press for the 2018 Quandl acquisition, because Nasdaq's own release was not fetchable. The undisclosed price (above $100M) is unverified. [Preqin](../vendors/preqin.md): BlackRock's close on 2025-03-03 is sourced, but the price (about US$3.2bn) comes from search results only.
- **Ratings-evidence gaps:** [Bloomberg Terminal](../vendors/bloomberg-terminal.md), [LSEG Workspace](../vendors/lseg-workspace.md), [Morningstar Direct](../vendors/morningstar-direct.md), [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md), [Koyfin](../vendors/koyfin.md), [YCharts](../vendors/ycharts.md) and [TIKR](../vendors/tikr.md) have `hf_traction` unverified or no named hedge-fund client. The ratings rest on scale. The ICE, Nasdaq Data Link (Quandl, 2018) and Preqin traction figures are company claims, some dated.
- **Conflicting figures:** TIKR user counts conflict within its own pages (500,000 vs "thousands"), and its funding is unverified. Koyfin funding differs by source ($6M+ vs $3M). Preqin's Transaction Intelligence repository size is $5.4tn in the 2026-07-20 cache and $14.2tn on 2026-12-11. The LSEG 350,000+ Workspace-user claim is a search-summary figure and unverified.
- **AI-use terms:** `ai_use_terms` is unverified for 11 of 12 vendors, with the OpenBB exception noted above. `redistribution` is unverified for all 12.
- **Possible mis-categorisation:** [Nasdaq Data Link](../vendors/nasdaq-data-link.md) is a dataset marketplace, and its page asks the curator to confirm the category. [Developer Market-Data APIs](developer-apis.md) may fit better. [ICE Data Services](../vendors/ice-data-services.md) sells feeds and evaluated pricing rather than a terminal, and its page flags the category fit. [Fixed Income Pricing](fixed-income-pricing.md) or [Real-Time, Tick & Derivatives Data](realtime-tick-derivatives.md) are candidates. [Preqin](../vendors/preqin.md) is private-markets data, not a terminal.
- **Direct status unverified:** `direct` is unverified for ICE Data Services, S&P Capital IQ Pro, Koyfin and TIKR.
- **Open sourcing items:** The S&P Capital IQ Pro label also names Compustat / Xpressfeed, which are unresearched on that page. The Datastream and Tick History components of LSEG Workspace are partly unsourced.
- **Size:** 12 vendors, under the guideline of fewer than 20 per category. No subcategories are defined.

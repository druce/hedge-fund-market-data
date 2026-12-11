---
name: Due Diligence & Data-Room Agents
slug: due-diligence-data-room
cluster: ai-research-tools
csv_label: Due Diligence & Data-Room Agents
vendor_count: 11
last_verified: 2026-12-11
---

## Definition

AI over deal data rooms and diligence documents, plus the data-room and private-markets platforms they sit on.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Preqin](../vendors/preqin.md) | Private-markets data and research platform covering private equity, venture capital, private credit, real… | acquired | true | — | 4 |
| [Anduin](../vendors/anduin.md) | Investor-onboarding and fund-subscription platform for private-markets fund managers, with a marketing data… | independent | true | — | 3 |
| [Ansarada](../vendors/ansarada.md) | Virtual data room and deal-management platform for M&A, capital raising and procurement, sold as software… | acquired | unverified | — | 3 |
| [Datasite](../vendors/datasite.md) | Virtual data room and deal-workflow platform for M&A, owned by CapVest Partners, that since 2025 also owns… | pe-owned | true | — | 3 |
| [MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md) | Private-markets data, benchmarking and portfolio-analytics line of MSCI, formerly Burgiss, covering… | acquired | true | — | 3 |
| [PitchBook](../vendors/pitchbook.md) | Private-capital-markets data and research platform covering venture capital, private equity and M&A, with… | subsidiary | unverified | — | 3 |
| [Toltiq](../vendors/toltiq.md) | AI platform for private-markets due diligence that reads virtual-data-room (VDR) documents and produces… | independent | unverified | — | 3 |
| [Carta](../vendors/carta.md) | Private-markets software and fund-administration platform (cap tables, fund admin, valuations) that sits… | independent | true | — | 2 |
| [Finpilot](../vendors/finpilot.md) | AI platform for institutional investment offices that links an allocator's documents and systems, answers… | independent | true | — | 2 |
| [Keye](../vendors/keye.md) | AI due-diligence platform that turns raw deal files (data-room material) into structured analyses and… | independent | true | — | 2 |
| [Rivanna](../vendors/rivanna.md) | AI platform for private-equity and M&A due diligence that reviews data-room documents, with chat, matrix and… | acquired-pending | unverified | — | 2 |

## Aggregator vs direct

As of 2026-12-11, no vendor page in this category lists an aggregator or marketplace channel (`available_via` is empty on all eight). Nothing here is bundled through [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md), [S&P Global](../vendors/sp-global.md), [AlphaSense](../vendors/alphasense.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) or [Databricks Marketplace](../vendors/databricks-marketplace.md) in the sourced material. These are software products, not data feeds, so the question is mostly "which can I buy direct, and for whom".

- **Sold direct, web application, pricing unverified:** [Datasite](../vendors/datasite.md), [Anduin](../vendors/anduin.md), [Keye](../vendors/keye.md), [Finpilot](../vendors/finpilot.md) (demo-led, no published price) and [ToltIQ](../vendors/toltiq.md) (pricing not published). [Keye](../vendors/keye.md) lists a subscription model. [Finpilot](../vendors/finpilot.md) lists an enterprise model. [Anduin](../vendors/anduin.md) says it has no aggregator channel. The `direct` flag is `true` for Datasite, Anduin, Keye and Finpilot, and `unverified` for ToltIQ.
- **Ownership and direct sale are unclear:** [Ansarada](../vendors/ansarada.md) now sits inside [Datasite](../vendors/datasite.md) (scheme implemented 2024-09-06). Its `direct` flag is `unverified`. [Rivanna](../vendors/rivanna.md) says on its own homepage that it was acquired by [Rogo](../vendors/rogo.md). It is `acquired-pending`, and whether it continues as a standalone product is unverified.
- **Not a data-room product:** [Carta](../vendors/carta.md) (fund administration) and [Anduin](../vendors/anduin.md) (investor onboarding) are private-markets workflow software. [Carta](../vendors/carta.md) delivery formats are unverified.
- **Integration route:** the only multi-channel path the pages show is the [Datasite](../vendors/datasite.md) MCP server, announced 2026-04-28 per a cached summary. Datasite says it lets Claude, ChatGPT, Microsoft Copilot and BlueFlame AI query live data-room content. The Claude connector reportedly needs the BlueFlame AI module, and the MCP product page returned 404 on 2026-12-11.

## How to evaluate

1. **Fit to the workflow.** Decide whether you need a data room to host documents ([Datasite](../vendors/datasite.md), [Ansarada](../vendors/ansarada.md)), an AI layer to read documents ([ToltIQ](../vendors/toltiq.md), [Keye](../vendors/keye.md), [Rivanna](../vendors/rivanna.md)), or fund-side onboarding and administration ([Anduin](../vendors/anduin.md), [Carta](../vendors/carta.md)). [Finpilot](../vendors/finpilot.md) targets allocators' own documents and systems.
2. **Buy-side evidence.** Customers are mostly PE, M&A or allocators. [ToltIQ](../vendors/toltiq.md) names H.I.G. Capital (2026-03-04) and [Anduin](../vendors/anduin.md) names Blackstone and KKR. [Finpilot](../vendors/finpilot.md) names allocators. No page names a hedge-fund customer, so ask each vendor for one in your strategy.
3. **Data handling and AI terms.** Every page has `ai_use_terms` unverified. [Finpilot](../vendors/finpilot.md) and [Keye](../vendors/keye.md) claim no training on customer data. [Carta](../vendors/carta.md) says it does not train generative models on customer data. [Rivanna](../vendors/rivanna.md) says private data is never used for training. [ToltIQ](../vendors/toltiq.md) does not state model or retention terms. These are company claims, so get them into the contract, along with SOC 2 and ISO reports ([Datasite](../vendors/datasite.md) and [ToltIQ](../vendors/toltiq.md) claim certifications).
4. **Integration and agent access.** Check for an API or MCP route. [Datasite](../vendors/datasite.md) has an announced MCP server. [Keye](../vendors/keye.md) shows no API or data-room integration on its site, and [ToltIQ](../vendors/toltiq.md) documents no API or SDK.
5. **Vendor stability.** Check ownership and continuity. [Rivanna](../vendors/rivanna.md) is `acquired-pending`, and [Ansarada](../vendors/ansarada.md) was absorbed by [Datasite](../vendors/datasite.md). [Keye](../vendors/keye.md) and [Finpilot](../vendors/finpilot.md) are seed or Series A startups, and [Datasite](../vendors/datasite.md) is PE-owned.

## Adjacent categories

- [Research / Q&A / Chat-Over-Docs](research-qa.md)
- [Investment-Management Agent Platforms](agent-platforms.md)

## Flags

- **Pending deal:** [Rivanna](../vendors/rivanna.md) is `acquired-pending` (`verify_after` 2027-03-11). The Rogo acquisition rests on Rivanna's own homepage and LinkedIn tagline. No Rogo release or trade press was found, and the announcement post returned 404. Do not state it as settled; the [Rogo](../vendors/rogo.md) page should carry the matching note.
- **Datasite deal status:** [Datasite](../vendors/datasite.md) SourceScrub close is unconfirmed (release says "announced its acquisition" under a "to Acquire" headline, 2025-08-08). The Grata price ("over $200 million") is unverified. The CapVest close date conflicts: the seed sheet says 2021, secondary evidence says 2020-12-23. A discovery lead that Datasite bought Hudson Labs appears incorrect. The MCP details come from search summaries and need a primary source.
- **Ansarada:** the seed sheet's completion date (2024-08-28) differs from the ASX implementation date (2024-09-06). The "brand retained" claim is unsourced, and Aware Super funding was never reconfirmed.
- **Ratings evidence:** no vendor has `hf_traction` evidence. Anduin lists hedge funds as an asset type served, a company claim only. The 3 ratings for [Anduin](../vendors/anduin.md), [Ansarada](../vendors/ansarada.md), [Datasite](../vendors/datasite.md) and [ToltIQ](../vendors/toltiq.md) rest on scale and PE or M&A customers. Under the rating rules, `hf_traction: unverified` caps ratings at 3, and the 2s ([Carta](../vendors/carta.md), [Finpilot](../vendors/finpilot.md), [Keye](../vendors/keye.md), [Rivanna](../vendors/rivanna.md)) follow from undocumented scale or traction.
- **AI-use terms** are unverified on all eight pages. Training and retention statements are company claims (see how_to_evaluate).
- **Company-claim figures:** [Datasite](../vendors/datasite.md) deal and user counts differ between snapshots (55k+ deals a year, 2m+ users, against 626,000 dealmakers and 16,000+ transactions) and are not reconciled. [Keye](../vendors/keye.md) and [Rivanna](../vendors/rivanna.md) usage figures are company claims, and [Rivanna](../vendors/rivanna.md) revenue is a third-party estimate. [Anduin](../vendors/anduin.md) founding year conflicts (2014 vs 2018) and its funding is only in secondary summaries. [Carta](../vendors/carta.md) and [Finpilot](../vendors/finpilot.md) funding totals are also secondary, and Wikipedia's Carta-Avantia acquisition was not confirmed.
- **Source gaps:** the carta.com, Anduin and Business Wire (ToltIQ Series A) pages returned 403, so some claims rest on search summaries.
- **Possible mis-categorisation:** [Carta](../vendors/carta.md) (fund admin, cap tables) and [Anduin](../vendors/anduin.md) (investor onboarding) are private-markets workflow software, not diligence tools. Both pages say they sit at or outside the edge of scope and were kept under the no-filtering decision. [Finpilot](../vendors/finpilot.md) is an allocator-facing AI layer and could fit [Investment-Management Agent Platforms](agent-platforms.md) or [Research / Q&A / Chat-Over-Docs](research-qa.md) better. No better category is stated on the other pages.
- **Size:** 8 vendors, under the 20-per-category guideline, and no subcategories are defined.
- **Moved (curator, 2026-12-11):** [Preqin](../vendors/preqin.md) moved here from [Market Data Terminals & Enterprise Data Platforms](terminals-platforms.md); the prose sections above predate the move and do not yet discuss it.

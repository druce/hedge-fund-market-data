---
name: Private Markets Data
slug: private-markets-data
cluster: fundamentals-filings
csv_label: Private Markets Data
vendor_count: 3
last_verified: 2026-12-11
---

## Definition

Private-company, deal, fund and investor data — PE, VC and private-credit fundraising, fund performance and benchmarks, LP/GP intelligence, and private-company financials.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Preqin](../vendors/preqin.md) | Private-markets data and research platform covering private equity, venture capital, private credit, real… | acquired | true | — | 4 |
| [MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md) | Private-markets data, benchmarking and portfolio-analytics line of MSCI, formerly Burgiss, covering… | acquired | true | — | 3 |
| [PitchBook](../vendors/pitchbook.md) | Private-capital-markets data and research platform covering venture capital, private equity and M&A, with… | subsidiary | unverified | — | 3 |

## Aggregator vs direct

As of 2026-12-11 none of the three pages lists an aggregator or marketplace channel (`available_via` is empty on all three). Each is sold by its owner, and each owner is a larger financial-data or asset-management group.

- **[Preqin](../vendors/preqin.md)** (BlackRock): sold direct as Preqin Pro, research and Enterprise Data Solutions. BlackRock said at close that Preqin stays available standalone. Its benchmarks also sit inside BlackRock Aladdin, and its data was integrated into eFront in February 2026. `direct` is `true`.
- **[PitchBook](../vendors/pitchbook.md)** ([Morningstar](../vendors/morningstar.md)): Morningstar's FY2025 10-K says PitchBook is priced mainly per licensed user, with direct data products priced by volume and specification. Web platform, API, bulk feed and Office add-ins are listed on vendor pages seen only via search summary. `direct` is `unverified`.
- **[MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md)** ([MSCI](../vendors/msci.md), formerly Burgiss): the Private i platform plus a Private i Data API and Analytics API, priced by contacting sales. `direct` is `true`.

None of the pages shows this data reaching a buyer through [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md), [S&P Global](../vendors/sp-global.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) or [Databricks Marketplace](../vendors/databricks-marketplace.md). That is a gap in the sources, not proof that no such route exists.

## How to evaluate

1. **Which question you are answering.** [PitchBook](../vendors/pitchbook.md) leans towards private companies, deals and M&A. [Preqin](../vendors/preqin.md) and [MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md) lean towards funds, investors, fund terms and performance benchmarks. Overlap is real, so map your use case (capital raising, allocator research, private-credit exposure, comps) before you compare prices.
2. **Data provenance.** MSCI describes its benchmark data as 100% LP-sourced. Collection methods for the other two are unverified on the pages. Ask how performance data is gathered and whether it is survivorship-adjusted.
3. **Hedge-fund relevance.** No page names a hedge-fund customer; all three have `hf_traction` unverified. Their core users are LPs, GPs, advisers and corporates. For a hedge fund the value is mainly allocator and investor research, private-credit and private-markets exposure, and capital-raising intelligence, not trading data.
4. **AI access and terms.** [Preqin](../vendors/preqin.md) has an MCP server listed on the ChatGPT Marketplace, gated by existing entitlements. [PitchBook](../vendors/pitchbook.md) describes a Data MCP and LLM connectors (search summary only); the premium connector needs a PitchBook licence plus an enterprise licence with the AI partner. The [MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md) page names no MCP; an MSCI Private Assets MCP is noted on the [MSCI](../vendors/msci.md) page. `ai_use_terms` is unverified on all three, so get training and RAG rights in writing.
5. **Owner neutrality.** All three sit inside bigger groups. Preqin is owned by an asset manager (BlackRock), which raises a vendor-neutrality question for some buyers (analysis, not sourced).

## Adjacent categories

- [Due Diligence & Data-Room Agents](due-diligence-data-room.md): data rooms and AI diligence tools that work on the documents this data sits beside.
- [Fundamentals & Estimates](fundamentals-estimates.md): the public-company counterpart.
- [Market Data Terminals & Enterprise Data Platforms](terminals-platforms.md): Preqin keeps it as a secondary category.
- [Research / Q&A / Chat-Over-Docs](research-qa.md): includes [Vantager](../vendors/vantager.md), MSCI's AI tool for private markets.

## Flags

- **Created by the curator 2026-12-11.** All three rows moved here from [Due Diligence & Data-Room Agents](due-diligence-data-room.md), where each page had flagged the fit as loose.
- **Ratings evidence:** no page has hedge-fund traction evidence. [Preqin](../vendors/preqin.md) is rated 4 on category-standard scale (claimed 200,000+ users, BlackRock-owned); [PitchBook](../vendors/pitchbook.md) and [MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md) are rated 3 despite large owners, because no buy-side use beyond LPs and GPs is shown.
- **Conflicting figures:** MSCI's Private i pages give USD 16.4T vs 17.3T and 27,700 vs 30,100 funds. Preqin's Transaction Intelligence repository is $5.4tn in the 2026-07-20 cache and $14.2tn on 2026-12-11.
- **Source gaps:** pitchbook.com returns 403, so PitchBook delivery and MCP details rest on search summaries. MSCI's Burgiss price (USD 697M) appears only in a search summary; Preqin's ~US$3.2bn price comes from filing coverage in search results.
- **Not here:** [Carta](../vendors/carta.md) and [Anduin](../vendors/anduin.md) are private-markets workflow software and stay in due diligence. With Intelligence and MSCI Real Capital Analytics were considered and not added (see out-of-scope.md).
- **Size:** 3 vendors; no subcategories.

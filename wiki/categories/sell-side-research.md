---
name: Sell-Side Research Aggregation & Research Management
slug: sell-side-research
cluster: research-content
csv_label: Sell-Side Research Aggregation & Research Management
vendor_count: 10
last_verified: 2026-12-11
---

## Definition

Distribution and aggregation of broker research, independent research marketplaces, and research-management (RMS) tools.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [BlueMatrix](../vendors/bluematrix.md) | Publishing and distribution platform for sell-side investment research, used by brokers and research… | pe-owned | true | — | 4 |
| [Bipsync](../vendors/bipsync.md) | Research management software (RMS) and knowledge platform for institutional investment teams, used to store… | independent | true | — | 3 |
| [Smartkarma](../vendors/smartkarma.md) | Independent investment-research marketplace and platform, based in Singapore, that publishes third-party… | independent | unverified | — | 3 |
| [Substantive Research](../vendors/substantive-research.md) | Benchmarking and analytics service for what buy-side firms pay for investment research and market data, plus… | subsidiary | true | — | 3 |
| [Dotadda](../vendors/dotadda.md) | Cloud research-management system (RMS) overlay for investment teams that stores, tags, searches and shares… | independent | true | — | 2 |
| [Integrity Research Associates](../vendors/integrity-research-associates.md) | Advisory and research-selection service that evaluates and recommends independent research and data providers… | independent | true | — | 2 |
| [ONEaccess](../vendors/oneaccess.md) | Research-management and corporate-access platform that lets buy-side firms track, value and budget their use… | subsidiary | unverified | — | 2 |
| [ResearchPool](../vendors/researchpool.md) | Research-aggregation and research-management platform for investment managers, covering sell-side and… | acquired | true | — | 2 |
| [RSRCHXchange](../vendors/rsrchxchange.md) | Marketplace and aggregator for institutional research, launched in 2015 as a cloud-based hub where research… | acquired | true | — | 2 |
| [Street Contxt](../vendors/street-contxt.md) | Email deliverability, list-management and engagement-analytics software for capital-markets research and… | acquired | true | — | 2 |

## Aggregator vs direct

As of 2026-12-11, none of the ten vendors in this category shows a listing on Bloomberg, FactSet, LSEG, S&P, Snowflake Marketplace, Databricks Marketplace, WRDS or Nasdaq Data Link. Every page has `available_via: []`. The pages show direct licensing and a few integration links, and little else.

- **Direct licence or demo-only subscription.** Eight vendors are marked `direct: true`: [BlueMatrix](../vendors/bluematrix.md), [Bipsync](../vendors/bipsync.md), [Substantive Research](../vendors/substantive-research.md), [Dotadda](../vendors/dotadda.md), [Integrity Research Associates](../vendors/integrity-research-associates.md), [ResearchPool](../vendors/researchpool.md), [RSRCHXchange](../vendors/rsrchxchange.md) and [Street Contxt](../vendors/street-contxt.md). Pricing is unpublished or unverified on all of them. [Smartkarma](../vendors/smartkarma.md) and [ONEaccess](../vendors/oneaccess.md) have `direct` unverified. Smartkarma is a web subscription with no aggregator distribution found. ONEaccess sits inside S&P Global through [Visible Alpha](../vendors/visible-alpha.md), but whether it is still sold under its own name is unverified.
- **Broker research mostly reaches a buyer through broker entitlements, not a vendor licence.** [BlueMatrix](../vendors/bluematrix.md) is a publishing and distribution platform. Its named clients are sell-side, and the buy-side typically receives research through its brokers' entitlements. Its Live API serves entitled research programmatically. It is not listed through any aggregator in the cached sources.
- **Integration is not distribution.** [AlphaSense](../vendors/alphasense.md) does not sell [Bipsync](../vendors/bipsync.md). It offers a connector that pulls a firm's Bipsync records into AlphaSense search. Euronext said clients can still use Substantive's own dashboard, and that clients of Commcise, a Euronext subsidiary, can see Substantive's benchmarks inside the Commcise application ([Substantive Research](../vendors/substantive-research.md)).
- **Ownership chains, not channels.** [Street Contxt](../vendors/street-contxt.md) is part of [BlueMatrix](../vendors/bluematrix.md) since 2025-01. [ResearchPool](../vendors/researchpool.md) is sold through Castine. [RSRCHXchange](../vendors/rsrchxchange.md) sits under Liquidnet and TP ICAP, and its current operation is unverified.

The category covers research workflow, publishing and procurement tools more than licensable datasets. Hedge-fund data buyers will mostly use these as complements to the research feeds in [Transcripts & Research Search](transcripts-research-search.md).

## How to evaluate

1. **Which side of the research pipe the product serves.** Publishing and distribution ([BlueMatrix](../vendors/bluematrix.md)), research management for storing and querying what you already license ([Bipsync](../vendors/bipsync.md), [Dotadda](../vendors/dotadda.md)), independent research content ([Smartkarma](../vendors/smartkarma.md)), or procurement and spend benchmarking ([Substantive Research](../vendors/substantive-research.md), [Integrity Research Associates](../vendors/integrity-research-associates.md)). These are different purchases, so match the product to the problem before comparing vendors.
2. **Hedge-fund evidence, not just customer counts.** Customer figures on these pages are mostly company claims. [Bipsync](../vendors/bipsync.md) names endowment logos but no hedge funds. [Substantive Research](../vendors/substantive-research.md) claims 100+ clients including hedge funds, with no names. [BlueMatrix](../vendors/bluematrix.md) names sell-side clients only. Ask for named buy-side references and check them yourself.
3. **Delivery and integration.** Check for an API and for connectors into your research stack. [Bipsync](../vendors/bipsync.md) lists an open API, Microsoft 365 add-ins, MCP support and an AlphaSense connector. [BlueMatrix](../vendors/bluematrix.md) offers the Live API. [Smartkarma](../vendors/smartkarma.md), [Dotadda](../vendors/dotadda.md) and [Integrity Research Associates](../vendors/integrity-research-associates.md) document web-app access only.
4. **AI and data-use terms.** `ai_use_terms` is unverified on all ten pages. Get the contract language for LLM use of research content and of your own notes. [Bipsync](../vendors/bipsync.md) says Toro needs no training on client data, and [BlueMatrix](../vendors/bluematrix.md) describes governed AI distribution with declared rights. Both are vendor statements, not licence terms.
5. **Product continuity and ownership.** Confirm the product is still sold under its name and who owns it. Check [ONEaccess](../vendors/oneaccess.md) (brand status unverified), [ResearchPool](../vendors/researchpool.md) (researchpool.com redirects to Castine) and [RSRCHXchange](../vendors/rsrchxchange.md) (no recent evidence of operation) before you plan a purchase around them.

## Adjacent categories

- [Transcripts & Research Search](transcripts-research-search.md)
- [Expert Networks & Expert-Call Transcripts](expert-networks.md)

## Flags

- **Pending or unconfirmed deals (as of 2026-12-11):**
  - [BlueMatrix](../vendors/bluematrix.md) acquired Street Context effective 2025-01-22 and Aiera on 2026-11-12. The RMS Partners (FactSet) release says "announced the acquisition" and gives no close, so that close is unconfirmed.
  - [ResearchPool](../vendors/researchpool.md): Castine agreed to buy it in 2024-12. No explicit close announcement was found, and `acquired` rests on a 2025-07-24 release written in the past tense.
  - [RSRCHXchange](../vendors/rsrchxchange.md): the Liquidnet deal's own close is not separately stated.
  - [Smartkarma](../vendors/smartkarma.md): a reported Helixtap acquisition has no primary source and is not asserted.
  - [Integrity Research Associates](../vendors/integrity-research-associates.md): a UBS minority stake appears in unopened search summaries only. Unverified.
- **Conflicting figures:**
  - [Smartkarma](../vendors/smartkarma.md): funding totals conflict ($21M vs $18.2M).
  - [Bipsync](../vendors/bipsync.md): two vendor-stated customer claims differ (15 of the top 20 vs 75% of the top 20 US endowments).
  - [Street Contxt](../vendors/street-contxt.md): country counts differ (21 in 2025-01 vs 40+ now).
  - [Integrity Research Associates](../vendors/integrity-research-associates.md): the site says founded 2003; a search summary says 2000.
- **Rating-evidence gaps:** no page names a hedge-fund customer.
  - [BlueMatrix](../vendors/bluematrix.md) (rated 4) rests on company claims, with sell-side named clients only.
  - [Bipsync](../vendors/bipsync.md), [Smartkarma](../vendors/smartkarma.md) and [Substantive Research](../vendors/substantive-research.md) are rated 3 with no named funds.
  - [Smartkarma](../vendors/smartkarma.md)'s traction figure dates from 2017.
  - [ONEaccess](../vendors/oneaccess.md)'s evidence dates from 2017-2018.
  - [Dotadda](../vendors/dotadda.md) and [Street Contxt](../vendors/street-contxt.md) have `hf_traction` unverified.
- **AI-use terms are unverified for all ten vendors.** Vendor statements on data handling exist for [Bipsync](../vendors/bipsync.md) and [ResearchPool](../vendors/researchpool.md) (the Castine statement is not a licence term for ResearchPool content). None is a contract term.
- **Stale or unverified product status:** [ONEaccess](../vendors/oneaccess.md) (brand status after the Visible Alpha / S&P Global chain), [ResearchPool](../vendors/researchpool.md) and [RSRCHXchange](../vendors/rsrchxchange.md) may no longer be sold as standalone brands. `website` for ONEaccess points to a Visible Alpha page and for RSRCHXchange to Liquidnet.
- **Possible mis-categorisation (all borderline):**
  - [Integrity Research Associates](../vendors/integrity-research-associates.md) is an advisory firm, not an aggregator.
  - [Substantive Research](../vendors/substantive-research.md) is a spend-benchmarking service.
  - [Street Contxt](../vendors/street-contxt.md) is email-analytics software.
  - No better-fitting category exists in the current taxonomy. These stay here by the seed-sheet rule that every row gets a page.
  - [Bipsync](../vendors/bipsync.md) and [Dotadda](../vendors/dotadda.md) are workflow tools, not data. [AlphaSense](../vendors/alphasense.md)-style connectors link them to [Transcripts & Research Search](transcripts-research-search.md).
- **Parent mapping:** Euronext has no parent page, so `company` and `parent_page` are null on [Substantive Research](../vendors/substantive-research.md). [ONEaccess](../vendors/oneaccess.md) chains to [S&P Global](../vendors/sp-global.md) via [Visible Alpha](../vendors/visible-alpha.md).
- **Category size:** 10 vendors, under the 20-vendor guideline. No split is needed.

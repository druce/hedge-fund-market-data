---
name: Transcripts & Research Search
slug: transcripts-research-search
cluster: research-content
csv_label: Transcripts & Research Search
vendor_count: 7
last_verified: 2026-12-11
---

## Definition

Earnings-call and event transcripts, live audio, and search platforms across filings, transcripts and broker research.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [AlphaSense](../vendors/alphasense.md) | AI-enabled market-intelligence and research-search platform that combines broker research, filings,… | independent | true | — | 5 |
| [LSEG StreetEvents](../vendors/lseg-streetevents.md) | Corporate event transcripts and summaries dataset from LSEG, covering earnings calls, M&A calls, sales calls,… | subsidiary | true | [LSEG](../vendors/lseg.md) | 4 |
| [Quartr](../vendors/quartr.md) | Platform and API for first-party investor-relations material (earnings-call audio and transcripts, slides,… | independent | true | — | 4 |
| [Aiera](../vendors/aiera.md) | AI-enabled platform for permissioned access to broker research, expert insights, live-event transcripts,… | acquired | unverified | — | 3 |
| [FactSet CallStreet](../vendors/factset-callstreet.md) | Corporate events and earnings-call transcript content sold by FactSet under the CallStreet name, delivered… | subsidiary | unverified | — | 3 |
| [Serafis](../vendors/serafis.md) | Podcast and interview transcript index for investors, structured into a company and theme knowledge graph | independent | unverified | — | 2 |
| [Transcripts Platform Aeronaut](../vendors/transcripts-platform-aeronaut.md) | Web-based library of earnings-call transcripts, AI-generated call summaries and earnings presentations, run… | independent | true | — | 2 |

## Aggregator vs direct

As of 2026-12-11, every vendor in this category lists `direct: true` or `unverified`; none is sourced as available only through a third party.

- **Direct and sourced.** [AlphaSense](../vendors/alphasense.md) sells the platform, API and MCP itself and lists no `available_via`. [Quartr](../vendors/quartr.md) sells Pro, API and MCP direct, and no reseller channel is sourced. [LSEG StreetEvents](../vendors/lseg-streetevents.md) is sold by LSEG itself. [Transcripts Platform Aeronaut](../vendors/transcripts-platform-aeronaut.md) is a web app sold direct, with no API or feed mentioned.
- **Bundled through a house platform.** [LSEG StreetEvents](../vendors/lseg-streetevents.md) is also available in [LSEG Workspace](../vendors/lseg-workspace.md) products and is part of the [LSEG](../vendors/lseg.md) bundle. [FactSet CallStreet](../vendors/factset-callstreet.md) is also reachable through the FactSet platform ([FactSet](../vendors/factset.md)). Whether CallStreet is sold standalone is unverified. Its near-real-time Transcripts API is listed under FactSet's own Documents Distributor catalog.
- **Marketplaces.** [LSEG StreetEvents](../vendors/lseg-streetevents.md) lists a Snowflake delivery route, but no Snowflake Marketplace listing was checked. [Serafis](../vendors/serafis.md) offers Snowflake or BigQuery delivery of its knowledge-graph tables, but it is not on any aggregator in the sources read. No page in this category shows a Databricks Marketplace, WRDS or Nasdaq Data Link route.
- **Neither shown.** [Aiera](../vendors/aiera.md) is sold directly per its page (enterprise APIs, MCP, apps), but its `direct` flag is unverified. It is now owned by BlueMatrix, and the page found no aggregator listing. [Serafis](../vendors/serafis.md) and [FactSet CallStreet](../vendors/factset-callstreet.md) also carry `direct: unverified`.

## How to evaluate

1. **Content type and sourcing.** These products sell different things. [Quartr](../vendors/quartr.md) is first-party IR material (audio, transcripts, slides). [LSEG StreetEvents](../vendors/lseg-streetevents.md) and [FactSet CallStreet](../vendors/factset-callstreet.md) are corporate event transcripts. [AlphaSense](../vendors/alphasense.md) bundles broker research, filings, transcripts and expert calls. [Serafis](../vendors/serafis.md) indexes podcasts and interviews. Ask where the text comes from. [Transcripts Platform Aeronaut](../vendors/transcripts-platform-aeronaut.md) does not disclose provenance or licensing.
2. **Coverage and history, tested on your own universe.** Vendor counts conflict: Quartr 14,250 / 15,000 / 18,000+ companies, Serafis 100K+ vs 2M+ transcripts, StreetEvents 10,200+ companies vs 10,000 legal entities. [LSEG StreetEvents](../vendors/lseg-streetevents.md) states history from 2001. History depth is unverified on every other page here.
3. **Delivery and latency.** Check whether you can get an API or feed, not only a web app. [FactSet CallStreet](../vendors/factset-callstreet.md) offers a near-real-time XML feed. [Quartr](../vendors/quartr.md) markets live transcripts with "near-zero latency" (vendor wording). [LSEG StreetEvents](../vendors/lseg-streetevents.md) lists API, SFTP, cloud and Snowflake routes, but whether Data Library API access to transcripts exists is unclear. Latency is unverified on the other pages.
4. **AI and MCP access terms.** [AlphaSense](../vendors/alphasense.md) restricts MCP and Agent API to Enterprise Suite clients, with per-user OAuth and zero-data-retention models. [Quartr](../vendors/quartr.md) includes its read-only MCP in a Pro subscription. [LSEG StreetEvents](../vendors/lseg-streetevents.md) transcripts are only a planned dataset on LSEG's MCP server. Licence terms for LLM use, training and RAG are unverified for every other vendor, so make them a contract point.
5. **Buy-side evidence and pricing.** No page publishes prices. Check customer claims: [Quartr](../vendors/quartr.md) names asset managers but no hedge fund, [Serafis](../vendors/serafis.md) has one named hedge-fund user, and [AlphaSense](../vendors/alphasense.md) penetration figures are company claims.

## Adjacent categories

- [Sell-Side Research Aggregation & Research Management](sell-side-research.md)
- [Expert Networks & Expert-Call Transcripts](expert-networks.md)

## Flags

- **Pending or recent deal.** [Aiera](../vendors/aiera.md) was acquired by BlueMatrix (Thoma Bravo majority-owned), with the close announced 2026-11-12 and terms undisclosed. One aggregator lists 2026-10-09 as completion, and the primary release date is used.
- **Ownership not sourced.** The [FactSet CallStreet](../vendors/factset-callstreet.md) page has no primary source that FactSet owns CallStreet. A CB Insights summary (not opened) mentions a 2004 acquisition. [LSEG StreetEvents](../vendors/lseg-streetevents.md) lineage from Refinitiv is not sourced, and the "StreetEvents" brand appears only in search snippets, because LSEG's pages say Transcripts and Briefs.
- **Conflicting figures, unreconciled.** Quartr: funding $18M vs $15M, announcement date 2026-07-27 vs 2026-07-24, coverage counts, and cumulative funding of $23M-$40M. Serafis: funding ($500K seed vs $0 external) and transcript counts. StreetEvents: coverage counts.
- **Ratings evidence gaps.** [AlphaSense](../vendors/alphasense.md) (5) rests on company-claimed ARR and top-fund penetration; funds appear only as investors. [LSEG StreetEvents](../vendors/lseg-streetevents.md) (4) has `hf_traction: unverified` and no named buy-side customers, so its rating rests on scale and history. [Quartr](../vendors/quartr.md) (4) names no hedge fund. [Aiera](../vendors/aiera.md) has no named funds. Serafis and Aeronaut (2) are thinly sourced.
- **AI-use terms** are unverified for every vendor except [AlphaSense](../vendors/alphasense.md), which has stated MCP terms. Redistribution terms are unverified for all seven.
- **`direct` flag unverified** for [Aiera](../vendors/aiera.md), [FactSet CallStreet](../vendors/factset-callstreet.md) and [Serafis](../vendors/serafis.md).
- **Possible mis-categorisation.** [AlphaSense](../vendors/alphasense.md) is `kind: parent` and bundles broker research, expert calls and AI research. Its page lists only this category, and `research-qa` is a possible secondary category (a suggestion; not stated on the page). [Serafis](../vendors/serafis.md) covers podcasts rather than earnings calls and is a niche fit here. No page proposes a move.
- **Size.** Seven vendors, within the under-20 guideline. The taxonomy defines no subcategories for this category.

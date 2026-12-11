---
name: Expert Networks & Expert-Call Transcripts
slug: expert-networks
cluster: research-content
csv_label: Expert Networks & Expert-Call Transcripts
vendor_count: 18
last_verified: 2026-12-11
---

## Definition

Brokered calls with industry experts and libraries of expert-call transcripts.

## Landscape

### Call-brokering networks

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [GLG](../vendors/glg.md) | Expert network that connects investors, consultants and corporates with vetted industry experts for paid… | independent | true | [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md) | 5 |
| [AlphaSights](../vendors/alphasights.md) | Expert network that recruits industry experts for paid calls, surveys and custom research for investors,… | independent | unverified | — | 4 |
| [Coleman Research](../vendors/coleman-research.md) | Call-brokering expert network that connects clients with industry experts for paid one-on-one consultations,… | subsidiary | true | — | 4 |
| [Guidepoint](../vendors/guidepoint.md) | Expert network that connects investors, consultants and corporates with vetted industry experts for paid… | independent | true | — | 4 |
| [Third Bridge](../vendors/third-bridge.md) | Expert network that connects investors, consultants and corporates with vetted experts for paid calls and… | independent | true | — | 4 |
| [Arbolus](../vendors/arbolus.md) | Expert network and customer-insight platform for investors, offering expert calls, async multi-expert video… | independent | true | [S&P Global](../vendors/sp-global.md) | 3 |
| [Atheneum](../vendors/atheneum.md) | Expert network and primary-research provider that arranges paid calls and surveys with industry experts for… | pe-owned | true | — | 3 |
| [Capvision](../vendors/capvision.md) | Expert network that brokers calls between investors and industry experts, with a focus on China | independent | unverified | — | 3 |
| [Dialectica](../vendors/dialectica.md) | Expert network that brokers calls with industry experts and also sells B2B surveys, strategic reports… | independent | true | — | 3 |
| [Qualitate](../vendors/qualitate.md) | AI-native primary-research platform that runs expert interviews with an "AI Moderator" and delivers… | independent | true | — | 3 |
| [Inex One](../vendors/inex-one.md) | Expert-network aggregator and marketplace that lets a buyer brief 25+ expert networks and 20+ survey firms at… | independent | true | — | 2 |
| [NewtonX](../vendors/newtonx.md) | B2B research and expert network that recruits verified professionals for surveys, interviews and expert… | independent | true | — | 2 |
| [Office Hours](../vendors/office-hours.md) | Expert-network marketplace that books paid consultation calls between experts (mainly tech and life sciences)… | independent | unverified | — | 2 |
| [proSapient](../vendors/prosapient.md) | Expert network that connects investors, consultancies and corporates with industry experts for paid calls,… | independent | unverified | — | 2 |
| [Synquery](../vendors/synquery.md) | AI-led expert-network service that sources experts, schedules and conducts interviews with an AI interviewer,… | independent | unverified | — | 2 |
| [Techspert](../vendors/techspert.md) | Healthcare and life-sciences expert network and primary-research platform: expert calls, surveys and advisory… | independent | true | — | 2 |

### Expert-transcript libraries

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Tegus](../vendors/tegus.md) | Library of investor-led expert-call transcripts, with expert-call services and Canalyst models, now sold as… | acquired | true | — | 4 |
| [Stream by AlphaSense](../vendors/stream-by-alphasense.md) | Library of recorded and transcribed investor-led expert-call interviews, owned by AlphaSense | acquired | true | — | 3 |

### Unassigned

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|

## Aggregator vs direct

As of 2026-12-11, every vendor in this category sells direct except where noted below. The pages show no vendor that is only available through an aggregator.

- **Direct is the default.** Calls, projects and libraries are sold on each vendor's own platform: [GLG](../vendors/glg.md) (myGLG), [Guidepoint](../vendors/guidepoint.md) (Guidepoint360), [Third Bridge](../vendors/third-bridge.md), [Coleman Research](../vendors/coleman-research.md), [Atheneum](../vendors/atheneum.md) and the smaller networks. Pricing is unpublished or unverified on almost every page. Only [Inex One](../vendors/inex-one.md) publishes rates (USD 500 per project plus the cost of each call, per its homepage).
- **Terminal channels carry transcripts, not call brokering.** [GLG](../vendors/glg.md) transcripts are searchable in [Bloomberg](../vendors/bloomberg.md) Terminal Document Search (2023-07-12) and [FactSet](../vendors/factset.md) Workstation Document Search (2023-09-14), per GLG and partner releases. [GLG](../vendors/glg.md) also sells an SFTP Expert Content Feed direct. The only other terminal claim is a directory's Bloomberg listing for [Third Bridge](../vendors/third-bridge.md). It is secondary and unconfirmed, so that page leaves `available_via` empty.
- **[S&P Global](../vendors/sp-global.md) route.** [Arbolus](../vendors/arbolus.md) says its research appears inside S&P Capital IQ Pro. This is vendor-stated only, with no S&P source.
- **Libraries bundled by their owner.** [Tegus](../vendors/tegus.md) and [Stream by AlphaSense](../vendors/stream-by-alphasense.md) are reached through the [AlphaSense](../vendors/alphasense.md) platform. [Tegus](../vendors/tegus.md) also sells Expert Call Services, and the pages do not confirm standalone access to Stream or API access to Tegus transcripts. [Rogo](../vendors/rogo.md) is a further AI-workflow channel: [GLG](../vendors/glg.md) (2026-11-12) and [Guidepoint](../vendors/guidepoint.md) (2026-11-19) announced integrations. [Third Bridge](../vendors/third-bridge.md) distribution to Rogo and others is directory-sourced only.
- **No route found.** No Snowflake Marketplace, Databricks Marketplace, WRDS or Nasdaq Data Link listing is sourced for any vendor here. [AlphaSights](../vendors/alphasights.md), [Capvision](../vendors/capvision.md), [Office Hours](../vendors/office-hours.md), [proSapient](../vendors/prosapient.md) and [Synquery](../vendors/synquery.md) carry `direct: unverified`, and no aggregator channel was found for them. [Inex One](../vendors/inex-one.md) is itself a marketplace layered over other networks rather than a licensed dataset.

## How to evaluate

1. **Product shape: calls, library, or both.** Brokered calls are project work. A transcript library is a recurring subscription. [Third Bridge](../vendors/third-bridge.md) sells its library as a sizeable standalone product, with per-seat pricing per a directory (secondary). [Tegus](../vendors/tegus.md) and [Stream by AlphaSense](../vendors/stream-by-alphasense.md) are libraries inside AlphaSense. [GLG](../vendors/glg.md) sells both calls and a feed. Library size claims are company-stated and shift over time (Tegus: 100,000+ in 2024-07 vs 300,000+ in 2026-12).
2. **Delivery into your stack.** Only some vendors document anything beyond a web app. [GLG](../vendors/glg.md) offers an SFTP feed (an API is described as in development, with conflicting statements). [Guidepoint](../vendors/guidepoint.md), [Arbolus](../vendors/arbolus.md) and [Qualitate](../vendors/qualitate.md) list API and MCP access. [Third Bridge](../vendors/third-bridge.md) and [Inex One](../vendors/inex-one.md) list an MCP server. Most smaller vendors show web-app delivery only or `unverified`.
3. **AI-use and reuse terms.** Check whether delivered transcripts may go into your own LLM or RAG system. Vendors state non-training: [GLG](../vendors/glg.md), [Guidepoint](../vendors/guidepoint.md) (MCP requires an active Insights subscription) and [Techspert](../vendors/techspert.md). None of these pages confirms rights to reuse transcripts in a client pipeline. [Arbolus](../vendors/arbolus.md) says its data is offered for AI and model training, with licence terms unverified. Treat this as a contract point.
4. **Buy-side fit, not scale alone.** No page names a hedge-fund client of the large networks. [Qualitate](../vendors/qualitate.md) names Squarepoint Capital and Alger on its homepage, and [Inex One](../vendors/inex-one.md) shows fund logos with unstated scope. [Atheneum](../vendors/atheneum.md), [Dialectica](../vendors/dialectica.md), [NewtonX](../vendors/newtonx.md) and [Techspert](../vendors/techspert.md) skew to consulting, PE or pharma. Ask for references among public-equity funds.
5. **Compliance and jurisdiction.** Ask about MNPI controls, call monitoring and retention. [GLG](../vendors/glg.md) lists review, redaction, holds and retention tooling. [Office Hours](../vendors/office-hours.md) lists MNPI attestations and optional call monitoring. For China-sector calls, read the [Capvision](../vendors/capvision.md) page on the 2023 state-security action. For healthcare, [Techspert](../vendors/techspert.md) is a specialist alternative.

## Adjacent categories

- [Transcripts & Research Search](transcripts-research-search.md)
- [Sell-Side Research Aggregation & Research Management](sell-side-research.md)

## Flags

- **Ratings evidence (2026-12-11):** No page names a hedge-fund customer for the top-rated networks. [GLG](../vendors/glg.md) is rated 5 on its S-1 scale (2021 filing; 2,700+ clients including 500 public-equity firms, no named funds). [AlphaSights](../vendors/alphasights.md), [Coleman Research](../vendors/coleman-research.md), [Guidepoint](../vendors/guidepoint.md), [Tegus](../vendors/tegus.md) and [Third Bridge](../vendors/third-bridge.md) are rated 4 on scale and company claims. Scale figures for [GLG](../vendors/glg.md) date from 2020-2021.
- **Pricing and terms:** Pricing is unverified on nearly every page. `redistribution` is unverified everywhere, and `history_depth` and `latency` are unverified throughout.
- **AI-use terms unverified or partial:** Stated non-training terms exist for [GLG](../vendors/glg.md), [Guidepoint](../vendors/guidepoint.md) and [Techspert](../vendors/techspert.md), but transcript-reuse terms are unverified for [GLG](../vendors/glg.md) and [Guidepoint](../vendors/guidepoint.md). `ai_use_terms` is plain `unverified` for the other vendors, including [Arbolus](../vendors/arbolus.md), [Qualitate](../vendors/qualitate.md) and [Tegus](../vendors/tegus.md).
- **Ownership not primary-sourced:** [Guidepoint](../vendors/guidepoint.md) and [AlphaSights](../vendors/alphasights.md) are `independent` by absence of evidence. For [AlphaSights](../vendors/alphasights.md), a reported 2024-09-18 USD 400M round at USD 4.2B (Carlyle lead) appears only in a third-party tracker. [Atheneum](../vendors/atheneum.md) is `pe-owned` on a 2021 Guidepost growth round, with current control unverified. [Third Bridge](../vendors/third-bridge.md) is set to `independent`, with Astorg's current holding unverified.
- **Distribution claims not confirmed by the channel:** [Arbolus](../vendors/arbolus.md) on S&P Capital IQ Pro (vendor-stated) and [Third Bridge](../vendors/third-bridge.md) on Bloomberg (directory only).
- **Conflicting figures:** [Coleman Research](../vendors/coleman-research.md) deal value (about $102M vs $103.35M, closed 2021-11-01). [Guidepoint](../vendors/guidepoint.md) hedge-fund client claims and expert counts. [Qualitate](../vendors/qualitate.md) customer count (100+ vs 200+). Headcounts for [Third Bridge](../vendors/third-bridge.md) and [Dialectica](../vendors/dialectica.md). HQ for several vendors.
- **Name confusion and litigation:** [AlphaSights](../vendors/alphasights.md) is not [AlphaSense](../vendors/alphasense.md). AlphaSights Ltd v. AlphaSense Inc (trademark, SDNY, filed 2025-01) is reported on the AlphaSights page.
- **Possible duplicate row:** [Stream by AlphaSense](../vendors/stream-by-alphasense.md) may be folded into Tegus Expert Insights, since AlphaSense's 2026-12-11 pages do not mention Stream. The page itself suggests reconsidering whether the row should stay separate.
- **Compliance overhang:** [Capvision](../vendors/capvision.md) (2023 Chinese state-security action; state-media allegations; no primary vendor source cached). A 2025-03 detention report is unverified.
- **Possible mis-categorisation:** [NewtonX](../vendors/newtonx.md), [Techspert](../vendors/techspert.md) and [Dialectica](../vendors/dialectica.md) are primary-research and survey firms that also broker calls. [Inex One](../vendors/inex-one.md) is a marketplace over networks. All stay here for now, since the pages name no better-fitting category.
- **Category size:** 18 vendors, under the 20 guideline but close. The Landscape table currently lists all 18 under "Unassigned", and the proposed assignments below would split it.

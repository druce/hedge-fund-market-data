---
name: Investment-Management Agent Platforms
slug: agent-platforms
cluster: ai-research-tools
csv_label: Investment-Management Agent Platforms
vendor_count: 13
last_verified: 2026-12-11
---

## Definition

Platforms for building and running multi-step AI agents over investment workflows (monitoring, screening, memo drafting).

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Auquan](../vendors/auquan.md) | Agentic AI platform for institutional finance that automates credit analysis, deal screening, IC memos, risk… | independent | unverified | — | 3 |
| [BlueFlame AI](../vendors/blueflame-ai.md) | AI agent platform for M&A and investment workflows (sourcing, research, diligence, modeling, portfolio… | acquired | true | — | 3 |
| [Canary Data](../vendors/canary-data.md) | AI investment-research platform for fundamental equity analysts, founded by Joe O'Donnell, a former… | independent | true | — | 3 |
| [Farsight AI](../vendors/farsight-ai.md) | AI platform that produces client-ready finance deliverables (pitch decks, CIMs, financial models, investment… | independent | true | [S&P Global](../vendors/sp-global.md) | 3 |
| [Finster AI](../vendors/finster-ai.md) | AI-native research and agent-orchestration platform for investment banks, asset managers and institutional… | independent | true | [FactSet](../vendors/factset.md) | 3 |
| [Menos AI](../vendors/menos-ai.md) | Agentic AI platform for institutional investors: a single-tenant knowledge layer plus an agent framework… | independent | true | — | 3 |
| [Portrait Analytics](../vendors/portrait-analytics.md) | AI equity-research platform for institutional investors that combines idea screening, cited deep-research… | independent | true | — | 3 |
| [Samaya AI](../vendors/samaya-ai.md) | AI research-agent platform for investment professionals: "Expert AI Agents" that answer cited questions and… | independent | true | — | 3 |
| [Bynd](../vendors/bynd.md) | AI workbench for finance professionals that extracts and traces figures from PDFs and builds models, memos… | independent | true | — | 2 |
| [Clifton AI](../vendors/clifton-ai.md) | AI-native investment research platform that deploys autonomous agents to read issuer documents, transcripts… | independent | true | — | 2 |
| [Deep Insight Labs](../vendors/deep-insight-labs.md) | AI research-agent platform for investment analysis, with a retail co-pilot (Vector) and an institutional… | independent | unverified | — | 2 |
| [DeepVest](../vendors/deepvest.md) | AI investment platform for RIAs, family offices and CIO-level portfolio teams, bundling conversational… | independent | true | — | 2 |
| [Wokelo](../vendors/wokelo.md) | Agentic AI platform for investment research and due diligence, aimed at deal sourcing, company diligence… | independent | unverified | — | 2 |

## Aggregator vs direct

As of 2026-12-11 this category is almost entirely direct. These are software products sold by demo and contract, not datasets, so the usual bundling through Bloomberg, LSEG or a data marketplace barely appears. 11 of 13 pages record no aggregator channel.

- **Direct only.** [Canary Data](../vendors/canary-data.md), [Menos AI](../vendors/menos-ai.md), [Portrait Analytics](../vendors/portrait-analytics.md), [Samaya AI](../vendors/samaya-ai.md), [BlueFlame AI](../vendors/blueflame-ai.md), [Bynd](../vendors/bynd.md), [Clifton AI](../vendors/clifton-ai.md) and [DeepVest](../vendors/deepvest.md) are sold direct with no aggregator channel sourced. [Auquan](../vendors/auquan.md), [Deep Insight Labs](../vendors/deep-insight-labs.md) and [Wokelo](../vendors/wokelo.md) show no aggregator, but their `direct` flag is unverified.
- **Two have an incumbent channel.** [Finster AI](../vendors/finster-ai.md) is carried via [FactSet](../vendors/factset.md): its engine powers FactSet's AI for Banking, which was in private preview with select clients as of 2026-03-30. [Farsight AI](../vendors/farsight-ai.md) is tied to [S&P Global](../vendors/sp-global.md): per S&P's 2026-07-23 release, S&P Global Market Intelligence took a minority stake and plans to sell the capability as an add-on to [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md) "later in 2026". Whether that add-on is live is unverified (see Flags).
- **Cloud marketplaces, not data aggregators.** [Portrait Analytics](../vendors/portrait-analytics.md) is listed on AWS Marketplace at $10,000 per named user per 12-month contract (2026-12-11). [Auquan](../vendors/auquan.md) sells its Risk Agent directly or via the Microsoft Azure Marketplace (2025-03-21 coverage). The pages sourced no Snowflake or Databricks Marketplace, WRDS or Nasdaq Data Link listing for any vendor here.
- **Data is mostly brought by the customer or a partner.** [BlueFlame AI](../vendors/blueflame-ai.md) connects to live data rooms through its owner Datasite ([Datasite](../vendors/datasite.md)). [Menos AI](../vendors/menos-ai.md) deploys single-tenant in the customer's cloud and delivers into Snowflake, MCP and API channels. Check which content licences you must already hold before the agent can read them.

## How to evaluate

1. **Fit to your workflow, not the label.** Several pages say the product is built for banks, PE or wealth advisers more than hedge-fund trading research: [Finster AI](../vendors/finster-ai.md) (investment banking), [Farsight AI](../vendors/farsight-ai.md) (bankers and deal teams), [Wokelo](../vendors/wokelo.md) (PE, banking, consulting), [Auquan](../vendors/auquan.md) (credit, PE, ESG), [DeepVest](../vendors/deepvest.md) (RIAs). Fundamental long/short teams should look first at [Canary Data](../vendors/canary-data.md) or [Portrait Analytics](../vendors/portrait-analytics.md). A fixed-income or macro book should look at [Menos AI](../vendors/menos-ai.md).
2. **Buy-side proof you can call.** Only [Canary Data](../vendors/canary-data.md) (Tiger Global, Flight Deck Capital) and [BlueFlame AI](../vendors/blueflame-ai.md) (Cinctive Capital, Anchorage Capital Partners, Stenham Asset Management) name hedge-fund or asset-manager users. [Samaya AI](../vendors/samaya-ai.md) names Morgan Stanley (sell side) and only claims an unnamed top-5 hedge fund. Ask each vendor for reference calls, since customer and AUM counts are company claims.
3. **Deployment and data boundary.** Compare single-tenant or private-cloud options: [Menos AI](../vendors/menos-ai.md) (inside the customer's cloud boundary), [Farsight AI](../vendors/farsight-ai.md) (self-hosted), [Finster AI](../vendors/finster-ai.md) (VPC or single-tenant), [Bynd](../vendors/bynd.md) (private cloud). Also compare integration surface: [Menos AI](../vendors/menos-ai.md) and [Samaya AI](../vendors/samaya-ai.md) document MCP; [Portrait Analytics](../vendors/portrait-analytics.md) documents an API; most others are web app only or unverified.
4. **AI-use and data terms.** Only [Menos AI](../vendors/menos-ai.md), [Auquan](../vendors/auquan.md), [Bynd](../vendors/bynd.md) and [DeepVest](../vendors/deepvest.md) state that client data is not used for training, and these are vendor statements, not reviewed contracts. Model providers are rarely named. For the other nine, `ai_use_terms` is unverified or not stated, so treat training, retention and sub-processor terms as a contract item.
5. **Price and maturity.** Most prices are unpublished and demo-led. Published figures: [Portrait Analytics](../vendors/portrait-analytics.md) $10,000 per seat per year (AWS listing, 2026-12-11), [DeepVest](../vendors/deepvest.md) about $100 per month introductory, and [Canary Data](../vendors/canary-data.md) mid-five to mid-six figures a year (WSJ report). Several products are young or repositioning (for example [Clifton AI](../vendors/clifton-ai.md) moved from a research "context engine" to autonomous agents within 2026), so ask for a proof-of-concept on your own coverage.

## Adjacent categories

- [Research / Q&A / Chat-Over-Docs](research-qa.md)
- [Due Diligence & Data-Room Agents](due-diligence-data-room.md)

## Flags

- **Ratings evidence (2026-12-11):** all 13 are rated 2 or 3, and none higher. [Finster AI](../vendors/finster-ai.md) has `hf_traction: unverified` and sits at the 3 cap on FactSet and UBS backing. No page names a hedge-fund customer for [Auquan](../vendors/auquan.md), [Farsight AI](../vendors/farsight-ai.md), [Menos AI](../vendors/menos-ai.md), [Portrait Analytics](../vendors/portrait-analytics.md) or [Samaya AI](../vendors/samaya-ai.md). Their hedge-fund use rests on company or unnamed claims.
- **Unconfirmed channel:** the S&P Capital IQ Pro add-on for [Farsight AI](../vendors/farsight-ai.md) is "later in 2026" per the 2026-07-23 release. Search snippets suggest it may already be available. Unverified. S&P's stake amount is undisclosed.
- **Closed deal, brand status unclear:** [BlueFlame AI](../vendors/blueflame-ai.md) was acquired by Datasite (release dated 2025-07-23, completed wording, terms undisclosed). The page treats it as closed on that primary source. Whether it remains a distinct brand is partly unclear.
- **Funding contradictions (recorded, not scored):** [Canary Data](../vendors/canary-data.md) (about $42M vs a Series B led by Tiger Global, no primary release), [Finster AI](../vendors/finster-ai.md) ($58.3M aggregator figure vs $15M primary), [Bynd](../vendors/bynd.md) (bootstrapped vs $500,000 snippets) and [Samaya AI](../vendors/samaya-ai.md) ($43.5M vs $43.92M and $45M; Series A dated 2025-05-14 vs 2025-06-11 on the blog).
- **Leadership and facts conflict:** [Portrait Analytics](../vendors/portrait-analytics.md) CEO differs between the 2023 funding release and 2026 sources. [Deep Insight Labs](../vendors/deep-insight-labs.md) founding date differs (2025 vs 2023 incorporation). [Wokelo](../vendors/wokelo.md) founding year differs (2022 vs 2023). None reconciled.
- **Thin sourcing:** [Wokelo](../vendors/wokelo.md) and [Clifton AI](../vendors/clifton-ai.md) rest largely on search summaries because their sites returned 403 or JS-only pages. `direct` is unverified for [Auquan](../vendors/auquan.md), [Deep Insight Labs](../vendors/deep-insight-labs.md) and [Wokelo](../vendors/wokelo.md).
- **AI-use terms** are unverified or only vendor-stated for every page. Redistribution is unverified on all 13.
- **Possible mis-categorisation (curator call):** [BlueFlame AI](../vendors/blueflame-ai.md) is a deal-workflow agent tied to Datasite data rooms, and [Wokelo](../vendors/wokelo.md) targets diligence; both overlap [Due Diligence & Data-Room Agents](../categories/due-diligence-data-room.md). [Bynd](../vendors/bynd.md) describes itself as document analysis, which overlaps [Research / Q&A](../categories/research-qa.md). [DeepVest](../vendors/deepvest.md) is an RIA and wealth platform with weak hedge-fund fit.
- **Category size:** 13 vendors, under the 20 guideline. `taxonomy.yaml` defines no subcategories for it.

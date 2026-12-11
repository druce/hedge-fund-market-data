---
name: AI-ready data
slug: ai-ready-data
kind: comparison
last_verified: 2026-12-11
---

**As of 2026-12-11, 78 of the 266 vendor, product, parent and aggregator pages list an MCP server as a delivery route, but only 32 pages record any licence position on LLM, agent, training or RAG use, and for most of those the position is a vendor statement about its own models, not a clause in the data licence.**

Counts come from the `delivery` and `ai_use_terms` fields and each page's "AI readiness" section. "Offered" means the vendor says it exists; the wiki has not tested any server. Where a page says a claim comes from a search summary or a company statement, that is repeated here.

## 1. MCP and agent access by vendor

Access conditions are as stated on the pages; "entitlement-based" means the vendor says results follow the user's existing licence.

### Terminals, platforms and index/risk groups

| Vendor | Category | What is offered | Access condition |
|---|---|---|---|
| [Bloomberg Terminal](../vendors/bloomberg-terminal.md) | [Terminals & platforms](../categories/terminals-platforms.md) | ASKB conversational AI (beta, 2026-02-23); AI page also lists an Enterprise MCP interface | Not stated in cached sources |
| [FactSet](../vendors/factset.md) | [Terminals & platforms](../categories/terminals-platforms.md) | Production MCP server announced 2025-12-16 with nine datasets, after a beta with 45 firms | Pricing and terms not in the release |
| [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md) | [Risk & factor models](../categories/risk-factor-models.md) | Portfolio Analytics MCP, limited release reported 2026-06-26 (search summary only); results delivered inside the client's private LLM environment | Limited release |
| [LSEG](../vendors/lseg.md) | [Terminals & platforms](../categories/terminals-platforms.md) | MCP server exposing licensed content to Claude, ChatGPT, Microsoft 365 Copilot, Gemini, Amazon Quick, Databricks and others (July 2026) | Existing LSEG credentials govern access; phased rollout |
| [LSEG Workspace](../vendors/lseg-workspace.md) | [Terminals & platforms](../categories/terminals-platforms.md) | Workspace agents and cited answers; same LSEG MCP server | Existing credentials; entitlements respected |
| [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) | [News & sentiment](../categories/news-sentiment.md) | MCP connectors for news plus GenAI summaries | Terms not stated |
| [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md) | [Terminals & platforms](../categories/terminals-platforms.md) | ChatIQ; Kensho-built MCP server exposing Capital IQ financials and transcripts (2025-07-15) | Terms unverified |
| [S&P Global Ratings Data](../vendors/sp-global-ratings-data.md) | [CDS, loans & ratings](../categories/cds-loans-ratings.md) | Available through the S&P Global AI Data Portal for MCP-enabled apps since 2026-09-28; Adaptive Retrieval was "coming weeks" | Terms unverified |
| [Visible Alpha](../vendors/visible-alpha.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | Added to the S&P Global AI Data Portal 2026-10-15; structured retrieval live, natural-language retrieval planned | Terms unverified |
| [ICE](../vendors/ice.md) / [ICE Data Services](../vendors/ice-data-services.md) | [Terminals & platforms](../categories/terminals-platforms.md) / [Real-time & tick](../categories/realtime-tick-derivatives.md) | MCP connector for LLM workflows mentioned on ICE's market-data page | Not stated |
| [OpenBB](../vendors/openbb.md) | [Terminals & platforms](../categories/terminals-platforms.md) | Copilot, agents, Workspace MCP (2026-05-26), MCP output from the open data platform | Pro: fair-use Copilot or bring-your-own LLM key (2026-07-20) |
| [Moody's](../vendors/moodys.md) / [Moody's Ratings Data](../vendors/moodys-ratings-data.md) | [CDS, loans & ratings](../categories/cds-loans-ratings.md) | MCP connectors, also via Snowflake (2026-11-24); whether ratings data is included is not stated | Terms unverified |
| [Fitch Solutions Ratings Data](../vendors/fitch-solutions-ratings-data.md) | [CDS, loans & ratings](../categories/cds-loans-ratings.md) | Fitch Nexus MCP connector (reported 2026-04-29); CreditSights and BMI listed as later | Clients with existing Fitch Solutions entitlements |
| [Octus](../vendors/octus.md) | [CDS, loans & ratings](../categories/cds-loans-ratings.md) | CreditAI plus MCP connector; homepage names Claude, Harvey AI, Hebbia, Rogo and others | Terms unverified |

### Research, transcripts, expert networks and sell-side workflow

| Vendor | Category | What is offered | Access condition |
|---|---|---|---|
| [AlphaSense](../vendors/alphasense.md) | [Transcripts & research search](../categories/transcripts-research-search.md) | SuperAnalyst MCP for assistants and custom agents | Enterprise Suite account; per-user OAuth; connected models must have zero data retention; no personal or consumer AI accounts (2026-12-11) |
| [Stream by AlphaSense](../vendors/stream-by-alphasense.md) | [Expert networks](../categories/expert-networks.md) | Generative search over expert calls; MCP server and Agent API | Company statements, 2026-12-11 |
| [Aiera](../vendors/aiera.md) | [Transcripts & research search](../categories/transcripts-research-search.md) | MCP server, connector libraries, enrichment services | Terms of Service not read |
| [Quartr](../vendors/quartr.md) | [Transcripts & research search](../categories/transcripts-research-search.md) | Read-only MCP server; markdown-parsed API | Included in Pro subscription (2026-12-11) |
| [Serafis](../vendors/serafis.md) | [Transcripts & research search](../categories/transcripts-research-search.md) | MCP server and API | Terms page unreadable |
| [BlueMatrix](../vendors/bluematrix.md) | [Sell-side research](../categories/sell-side-research.md) | Live API with machine-readable output; "governed AI distribution" described in the 2026-10-08 Aiera announcement | Terms unverified |
| [Bipsync](../vendors/bipsync.md) | [Sell-side research](../categories/sell-side-research.md) | Bipsync AI (2025-04-15) and Toro assistant (2025-11-12) | Toro live for LP clients; GP clients "coming soon" at release |
| [GLG](../vendors/glg.md) | [Expert networks](../categories/expert-networks.md) | MCP connector (announced 2026-07-22) over a client's transcripts and the Expert Content Library | OAuth per user; only content the user is entitled to |
| [Guidepoint](../vendors/guidepoint.md) | [Expert networks](../categories/expert-networks.md) | MCP connector for ChatGPT, Claude, Gemini, Perplexity | Active Insights subscription; not PayGo-only; enabled in about 24-48 hours |
| [Third Bridge](../vendors/third-bridge.md) | [Expert networks](../categories/expert-networks.md) | MCP over 100,000+ transcripts (company, 2026-03) | Trial request or account manager |
| [Arbolus](../vendors/arbolus.md) | [Expert networks](../categories/expert-networks.md) | MCP connector, API, AI transcripts | Vendor statement, 2026-12-11 |
| [Inex One](../vendors/inex-one.md) | [Expert networks](../categories/expert-networks.md) | MCP access and AI summaries; chat over the client's own library | Included in pay-as-you-go plan |
| [Qualitate](../vendors/qualitate.md) | [Expert networks](../categories/expert-networks.md) | MCP integration claimed on homepage | No public docs verified |
| [Datasite](../vendors/datasite.md) | [Due diligence & data room](../categories/due-diligence-data-room.md) | MCP server for Claude, ChatGPT, Copilot, BlueFlame AI over live data-room content (2026-04-28) | Claude connector requires the BlueFlame AI module; permissions preserved |
| [PitchBook](../vendors/pitchbook.md) | [Private markets data](../categories/private-markets-data.md) | Data MCP and LLM connectors (search summary only) | Premium connector needs a PitchBook licence plus an enterprise licence with the AI partner and SSO; a lighter connector exposes limited data without a licence |
| [Preqin](../vendors/preqin.md) | [Private markets data](../categories/private-markets-data.md) | MCP for private-markets data; listed in ChatGPT Marketplace | Within existing entitlements; pricing by demo request |

### AI research tools built on MCP

| Vendor | Category | What is offered | Access condition |
|---|---|---|---|
| [Kensho](../vendors/kensho.md) | [Research Q&A](../categories/research-qa.md) | MCP server feeding S&P Global data into Claude (2025-07-15) | Terms unpublished in cached sources |
| [CapRelay](../vendors/caprelay.md) | [Research Q&A](../categories/research-qa.md) | MCP access | Included in the plan (2026-12-11) |
| [Finbar](../vendors/finbar.md) | [Research Q&A](../categories/research-qa.md) | Agents, Excel integration, MCP server | Contact vendor for data-processing terms |
| [Fira](../vendors/fira.md) | [Research Q&A](../categories/research-qa.md) | LLM research layer and MCP server | Terms of service not found |
| [Hudson Labs](../vendors/hudson-labs.md) | [Research Q&A](../categories/research-qa.md) | MCP access for Claude | Institutional plans |
| [Kepler](../vendors/kepler.md) | [Research Q&A](../categories/research-qa.md) | MCP and API access | Terms text not retrieved |
| [Marvin Labs](../vendors/marvin-labs.md) | [Research Q&A](../categories/research-qa.md) | MCP server so a fund's own assistant can call it | Internal-use licence |
| [MatterFact](../vendors/matterfact.md) | [Research Q&A](../categories/research-qa.md) | AI layer; MCP listed | Not stated |
| [Pascal AI Labs](../vendors/pascal-ai-labs.md) | [Research Q&A](../categories/research-qa.md) | MCP connectors and servers; role-based access, audit log | Terms not read |
| [Sibli](../vendors/sibli.md) | [Research Q&A](../categories/research-qa.md) | MCP integration | Trust Center not read |
| [Stockinsights.ai](../vendors/stockinsights-ai.md) | [Research Q&A](../categories/research-qa.md) | MCP/plugin endpoint | Not stated |
| [Menos AI](../vendors/menos-ai.md) / [Samaya AI](../vendors/samaya-ai.md) | [Agent platforms](../categories/agent-platforms.md) | AI-native agent products with MCP listed | Terms for licensed data: unverified for Samaya |

### Developer APIs, fundamentals, filings, macro and alternative data

| Vendor | Category | What is offered | Access condition |
|---|---|---|---|
| [Alpaca Market Data API](../vendors/alpaca-market-data-api.md) | [Developer APIs](../categories/developer-apis.md) | Official MCP server with 65 tools across trading and market data; read-only market data selectable | API account |
| [Alpha Vantage](../vendors/alpha-vantage.md) | [Developer APIs](../categories/developer-apis.md) | Official MCP server | Not stated |
| [EODHD](../vendors/eodhd.md) | [Developer APIs](../categories/developer-apis.md) | Official open-source MCP server, 72 read-only tools; API-key URL, OAuth 2.1 or local | Licence tier not retrieved |
| [Financial Modeling Prep](../vendors/financial-modeling-prep.md) | [Developer APIs](../categories/developer-apis.md) | Mostly community MCP servers using the user's key; an FMP-hosted endpoint appears to exist but is unconfirmed | Own API key |
| [Intrinio](../vendors/intrinio.md) | [Developer APIs](../categories/developer-apis.md) | Hosted MCP server (OAuth 2.0) for dataset discovery and generated API calls | Scoped to account entitlements |
| [Massive](../vendors/massive.md) | [Developer APIs](../categories/developer-apis.md) | Remote MCP server (rewritten 2026-03-30) | See table 2 |
| [Twelve Data](../vendors/twelve-data.md) | [Developer APIs](../categories/developer-apis.md) | Hosted MCP endpoint and open-source server | Own OpenAI key for the router in the PyPI package |
| [Valyu](../vendors/valyu.md) | [Developer APIs](../categories/developer-apis.md) | Hosted MCP server; structured, cited outputs | Source-licence terms unpublished |
| [Financial Datasets](../vendors/financial-datasets.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | Hosted MCP, OpenAPI spec, `llms.txt` index | Personal vs commercial split by plan |
| [Fiscal.ai](../vendors/fiscal-ai.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | Native MCP with OAuth listings in several assistant directories | Terms page returned HTTP 429 |
| [Daloopa](../vendors/daloopa.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | MCP server and API | Terms of Use not retrieved |
| [ROIC.ai](../vendors/roic-ai.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | Hosted and open-source self-hosted MCP (search summary) | Free plan includes MCP; Free and Individual are personal-use |
| [Quiver Quantitative](../vendors/quiver-quantitative.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | MCP server | Terms URL returned 404 |
| [Sharadar](../vendors/sharadar.md) | [Fundamentals & estimates](../categories/fundamentals-estimates.md) | Claude/MCP integration listed | Institutional terms not public |
| [Fintel](../vendors/fintel.md) | [SEC filings & ownership](../categories/sec-filings-ownership.md) | Own MCP server, Streamable HTTP, screening language | Metered MCP credits |
| [SEC-API.io](../vendors/sec-api-io.md) | [SEC filings & ownership](../categories/sec-filings-ownership.md) | Hosted MCP server | Terms page returned 404 |
| [FRED](../vendors/fred.md) | [Macro & economic](../categories/macro-economic.md) | Official Federal Reserve MCP connector, five tools | Free |
| [Macrobond](../vendors/macrobond.md) | [Macro & economic](../categories/macro-economic.md) | AI Data Feed Service, generally available 2026-06-10: MCP, Skill and API | Separate licence entitlement with generative-AI rights |
| [CEIC Data](../vendors/ceic-data.md) | [Macro & economic](../categories/macro-economic.md) | MCP server and "AskISI" search listed; no detail found | Not stated |
| [Trading Economics](../vendors/trading-economics.md) | [Macro & economic](../categories/macro-economic.md) | MCP server and ChatGPT/Claude integrations | Not stated |
| [GLEIF](../vendors/gleif.md) | [Reference data](../categories/reference-data.md) | MCP servers covered by GLEIF AI Terms of Use (search summary says two) | Data is CC0 |
| [Databento](../vendors/databento.md) | [Real-time & tick](../categories/realtime-tick-derivatives.md) | No MCP listed; included for its AI-terms entry in table 2 | n/a |
| [FirstRate Data](../vendors/firstrate-data.md) | [Real-time & tick](../categories/realtime-tick-derivatives.md) | Beta MCP server (60 requests per minute) | Included with the Fundamentals bundle |
| [OneTick](../vendors/onetick.md) | [Real-time & tick](../categories/realtime-tick-derivatives.md) | MCP server for documentation, coverage, schema and calendar search; the page does not say it returns market data | Cloud service |
| [Unusual Whales API](../vendors/unusual-whales-api.md) | [Real-time & tick](../categories/realtime-tick-derivatives.md) | Official MCP server and agent skills with every API plan (130+ tools on Basic) | Individual-use plans; products need a business plan |
| [Ortex](../vendors/ortex.md) | [Securities lending & flows](../categories/securities-lending-flows.md) | MCP for AI assistants plus ORTEX AI | See table 2 |
| [MT Newswires](../vendors/mt-newswires.md) | [News & sentiment](../categories/news-sentiment.md) | MCP integration for real-time news | Individuals on a waitlist as of 2026-12-11; businesses contact sales |
| [Event Registry](../vendors/event-registry.md) | [News & sentiment](../categories/news-sentiment.md) | Hosted MCP server and SDKs | See table 2 |
| [Argus Media](../vendors/argus-media.md) | [Commodities & physical flows](../categories/commodities-physical-flows.md) | "AI Ready Data" via AI APIs, MCP integrations and Snowflake | Subject to Argus data licences; may need extra subscriptions |
| [Energy Aspects](../vendors/energy-aspects.md) | [Commodities & physical flows](../categories/commodities-physical-flows.md) | EA MCP; Content API for data-lake or RAG use | Setup included in every subscription; per-user authentication |
| [Rystad Energy](../vendors/rystad-energy.md) | [Commodities & physical flows](../categories/commodities-physical-flows.md) | MCP connectors for Copilot, ChatGPT, Claude | Vendor page, 2026-12-11 |
| [Vortexa](../vendors/vortexa.md) | [Commodities & physical flows](../categories/commodities-physical-flows.md) | MCP over cargo, voyage, vessel, inventory and freight pricing | Request access |
| [M Science](../vendors/m-science.md) | [Alternative data](../categories/alternative-data.md) | MCP server launched 2026-06-02 | Contract-based, presumed; terms unpublished |
| [YipitData](../vendors/yipitdata.md) | [Alternative data](../categories/alternative-data.md) | Research & Metrics MCP v1.0 (2026-06-22), v1.2 (2026-07-10); Insight Agent | Entitlement-gated per customer account |

Pages that mention MCP in text but do not list it in `delivery`, such as [Factiva](../vendors/factiva.md), are not counted. The Factiva page says no MCP server was found.

## 2. Licence terms for AI use

The `ai_use_terms` field carries 32 non-`unverified` entries (counts in section 3). Many are vendor statements about the vendor's own model training, which is a different thing from what the licensee may do with the data. The table separates the two where the page does.

| Vendor | Position | What the page says (paraphrased) |
|---|---|---|
| [AlphaSense](../vendors/alphasense.md) | Restricted | MCP and agent API only for Enterprise Suite clients; per-user OAuth; connected models must be zero-data-retention |
| [Guidepoint](../vendors/guidepoint.md) | Restricted | MCP needs an active Insights subscription; client queries and outputs not used to train Guidepoint or third-party models (2026-12-11); transcript reuse terms unverified |
| [Massive](../vendors/massive.md) | Restricted | Business terms bar training, fine-tuning or distilling models on the data unless an Order Form permits it; bar AI tools using it for their own purposes |
| [Ortex](../vendors/ortex.md) | Restricted | Consumer terms bar AI/ML training and benchmarking on API data (clause 6.4(c)) and redistribution; institutional terms unseen |
| [Last10K](../vendors/last10k.md) | Restricted | Terms bar automated access, scraping and data mining; AI not named, so LLM feeding would need written permission |
| [Sharadar](../vendors/sharadar.md) | Restricted | Personal licence: own or controlled models may process data; hosted AI services limited to short excerpts, no training, deletion within 30 days; institutional terms not public |
| [Intelligize](../vendors/intelligize.md) | Restricted | Vendor says responses are not used to train third-party models; no clause on customer LLM use seen |
| [Techspert](../vendors/techspert.md), [Bynd](../vendors/bynd.md), [DeepVest](../vendors/deepvest.md) | Restricted (vendor statements) | Client data or conversations stated not used to train AI models; DeepVest full terms not retrieved |
| [CapRelay](../vendors/caprelay.md) | Permitted and restricted | MCP included in the plan; using Content to build, train or enrich a competing product is barred; wider training or RAG rights unverified |
| [Energy Aspects](../vendors/energy-aspects.md) | Permitted, with a separate licence for training | EA MCP and Content API (RAG) included per subscription; model training only under a separate Training Licence |
| [Macrobond](../vendors/macrobond.md) | Permitted with a separate entitlement | AI Data Feed needs its own generative-AI entitlement; Acceptable AI Use Policy applies (policy text not seen) |
| [Event Registry](../vendors/event-registry.md) | Permitted | AI processing including third-party providers allowed if they do not retain data to train their models; customer owns derived work; no resale of raw data; training the customer's own models not expressly addressed |
| [FirstRate Data](../vendors/firstrate-data.md) | Permitted | Incorporation into internal models and derivative works allowed; raw data cannot be redistributed; licence silent on AI/LLM training |
| [Kibot](../vendors/kibot.md) | Permitted | Own copy may be processed with AI tools; trained models and signals saleable if raw data cannot be reconstructed; internal use on two computers |
| [GLEIF](../vendors/gleif.md) | Permitted and restricted | Data is CC0; chatbot outputs may not be used to train AI/ML without written permission (section 6.2 of AI Terms) |
| [GLG](../vendors/glg.md) | Permitted | Via MCP connector, OAuth, per-user entitlement; GLG says it does not train on client data; licence for feeding transcripts to external LLMs unverified |
| [Factiva](../vendors/factiva.md) | Permitted | Dow Jones states GenAI licensing rights for 8,000+ sources via Factiva APIs (press release 2026-01-20); fees and limits unverified |
| [OpenBB](../vendors/openbb.md) | Permitted | Copilot, agents and Workspace MCP are product features; bring-your-own LLM key on Pro (2026-07-20); underlying data terms set by third-party providers |
| [Kensho](../vendors/kensho.md) | Permitted (design intent) | Built to feed S&P Global data to LLMs and agents via MCP; licence terms unverified |
| [Fitch Solutions Ratings Data](../vendors/fitch-solutions-ratings-data.md) | Negotiated | Nexus MCP available to clients with existing Fitch Solutions entitlements (2026-04); licence terms not published |
| [Argus Media](../vendors/argus-media.md) | Negotiated | AI Ready Data subject to applicable Argus licences and possibly extra subscriptions; footer bars copying any content without written consent |
| [Auquan](../vendors/auquan.md), [Compound](../vendors/compound.md), [Hudson Labs](../vendors/hudson-labs.md), [Kepler](../vendors/kepler.md), [Menos AI](../vendors/menos-ai.md), [Primer](../vendors/primer.md), [Stockinsights.ai](../vendors/stockinsights-ai.md) | Permitted (vendor statements) | No training on customer data, stated by the vendor; contract terms or model providers often unverified |
| [Captide](../vendors/captide.md), [Third Bridge](../vendors/third-bridge.md) | Stated without a position | Captide: usage data not used to train models. Third Bridge: MCP exposes 100,000+ transcripts to client LLMs; training and reuse terms not stated |
| [Databento](../vendors/databento.md), [Twelve Data](../vendors/twelve-data.md), [FINRA TRACE](../vendors/finra-trace.md), [Moody's Ratings Data](../vendors/moodys-ratings-data.md) | Unverified | Terms read and silent on AI. Twelve Data defaults to internal use only; Moody's bars copying and storage for subsequent use without consent |
| [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) | Unverified | Licences cover programmatic internal use such as algorithmic trading and bar redistribution; no LLM or RAG clause found |
| [Financial Datasets](../vendors/financial-datasets.md), [FMP](../vendors/financial-modeling-prep.md), [Tiingo](../vendors/tiingo.md), [Unusual Whales API](../vendors/unusual-whales-api.md), [SEC-API.io](../vendors/sec-api-io.md), [Fiscal.ai](../vendors/fiscal-ai.md) | Unverified, no readable terms | Terms page returned 404, 403, 429 or no text to the fetcher |
| [Bloomberg Terminal](../vendors/bloomberg-terminal.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md), [ICE](../vendors/ice.md) | Unverified | The largest aggregators market MCP and AI features; no cached source states LLM-use, training or redistribution terms. LSEG says use "must respect entitlements and rights" |

## 3. Unverified `ai_use_terms` by primary category

Primary category is the first entry in each page's `categories`. "Unverified" counts every entry beginning `unverified`, including those that record what the pages did read. Two pages (Captide, Third Bridge) have a free-text entry with no position and are counted as "No position". Totals include parent and aggregator pages.

| Category | Pages | Unverified | Permitted | Restricted | Negotiated | No position | MCP in delivery |
|---|---|---|---|---|---|---|---|
| [Terminals & platforms](../categories/terminals-platforms.md) | 16 | 15 | 1 | 0 | 0 | 0 | 7 |
| [Developer APIs](../categories/developer-apis.md) | 16 | 15 | 0 | 1 | 0 | 0 | 8 |
| [Real-time, tick & derivatives](../categories/realtime-tick-derivatives.md) | 18 | 16 | 2 | 0 | 0 | 0 | 4 |
| [Fixed income pricing](../categories/fixed-income-pricing.md) | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| [CDS, loans & ratings](../categories/cds-loans-ratings.md) | 12 | 11 | 0 | 0 | 1 | 0 | 5 |
| [Fundamentals & estimates](../categories/fundamentals-estimates.md) | 13 | 12 | 0 | 1 | 0 | 0 | 7 |
| [SEC filings & ownership](../categories/sec-filings-ownership.md) | 14 | 11 | 0 | 2 | 0 | 1 | 2 |
| [Private markets data](../categories/private-markets-data.md) | 3 | 3 | 0 | 0 | 0 | 0 | 2 |
| [Reference data](../categories/reference-data.md) | 5 | 4 | 1 | 0 | 0 | 0 | 1 |
| [Index constituents](../categories/index-constituents.md) | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| [Risk & factor models](../categories/risk-factor-models.md) | 6 | 6 | 0 | 0 | 0 | 0 | 1 |
| [Securities lending & flows](../categories/securities-lending-flows.md) | 8 | 7 | 0 | 1 | 0 | 0 | 1 |
| [Macro & economic](../categories/macro-economic.md) | 8 | 7 | 1 | 0 | 0 | 0 | 4 |
| [Commodities & physical flows](../categories/commodities-physical-flows.md) | 12 | 10 | 1 | 0 | 1 | 0 | 4 |
| [Weather](../categories/weather.md) | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| [Transcripts & research search](../categories/transcripts-research-search.md) | 7 | 6 | 0 | 1 | 0 | 0 | 4 |
| [Sell-side research](../categories/sell-side-research.md) | 10 | 10 | 0 | 0 | 0 | 0 | 2 |
| [Expert networks](../categories/expert-networks.md) | 18 | 14 | 1 | 2 | 0 | 1 | 7 |
| [News & sentiment](../categories/news-sentiment.md) | 19 | 17 | 2 | 0 | 0 | 0 | 3 |
| [Alternative data](../categories/alternative-data.md) | 8 | 8 | 0 | 0 | 0 | 0 | 2 |
| [Research Q&A](../categories/research-qa.md) | 29 | 22 | 7 | 0 | 0 | 0 | 11 |
| [Agent platforms](../categories/agent-platforms.md) | 13 | 9 | 2 | 2 | 0 | 0 | 2 |
| [Due diligence & data room](../categories/due-diligence-data-room.md) | 8 | 8 | 0 | 0 | 0 | 0 | 1 |
| **Total** | **266** | **234** | **18** | **10** | **2** | **2** | **78** |

Reading the table: 234 of 266 pages (88%) leave AI-use terms unverified. Fixed income pricing, index constituents, weather, sell-side research, due diligence, private markets and risk models have no recorded position at all; the first three have no MCP route listed either. Research Q&A and agent platforms hold most of the "permitted" entries, because those are vendor statements about their own models rather than data-licence clauses.

## 4. What the pattern means

- **MCP availability and licence clarity are decoupled.** Of the 78 pages with an MCP route, most record the MCP product but not the licence under which a fund may feed the output to an LLM, retain it, or train on it. Alpaca, Alpha Vantage, EODHD, Intrinio, FactSet, LSEG, Fiscal.ai, SEC-API.io and others are in this position.
- **Entitlement-gated MCP is the common model for incumbents.** [AlphaSense](../vendors/alphasense.md), [GLG](../vendors/glg.md), [Fitch Solutions](../vendors/fitch-solutions-ratings-data.md), [Preqin](../vendors/preqin.md), [LSEG](../vendors/lseg.md) and [Intrinio](../vendors/intrinio.md) tie access to existing entitlements. That keeps permissioning but does not itself grant training or RAG rights.
- **Training is priced or barred separately in the few cases where it is written down.** [Energy Aspects](../vendors/energy-aspects.md) (separate Training Licence), [Macrobond](../vendors/macrobond.md) (separate generative-AI entitlement), [Massive](../vendors/massive.md) (barred unless an Order Form permits) and [Ortex](../vendors/ortex.md) (consumer terms bar it).
- **Free sources vary.** [GLEIF](../vendors/gleif.md) data is CC0 but its chatbot outputs are restricted; [FRED](../vendors/fred.md) terms are silent on AI and restrict replicating the FRED user experience; the Fed may change or discontinue the API at any time.
- **Zero-retention requirements run in the vendor's favour as well.** AlphaSense requires connected models to have zero data retention and bars personal or consumer AI accounts, which affects which model endpoints a fund can use.

## 5. Buyer guidance

These asks come from gaps and clauses recorded on the pages above. They are not legal advice.

1. **Get the AI-use position in writing before relying on an MCP server.** For [Bloomberg](../vendors/bloomberg-terminal.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md) and [ICE](../vendors/ice.md) the wiki found no stated terms for LLM use, training or redistribution. Ask whether MCP output may be sent to a third-party model endpoint, stored, and used in RAG indexes.
2. **Separate three rights: inference, retrieval and training.** Energy Aspects, Macrobond and Massive show vendors splitting them. Ask for a clause on each, and whether training means the vendor's models, the fund's models or a third-party provider's.
3. **Name the permitted model providers and retention terms.** AlphaSense requires zero data retention and no consumer AI accounts; [Event Registry](../vendors/event-registry.md) allows third-party AI providers that do not retain data to train their models. Confirm your approved model endpoints meet the vendor's condition.
4. **Check the licence tier, not only the product.** Personal and commercial or institutional terms differ at [Sharadar](../vendors/sharadar.md), [Ortex](../vendors/ortex.md), [ROIC.ai](../vendors/roic-ai.md), [Financial Datasets](../vendors/financial-datasets.md) and [Unusual Whales API](../vendors/unusual-whales-api.md). Pages record only the public terms.
5. **Ask what is excluded from the connector.** [Moody's](../vendors/moodys-ratings-data.md) does not say whether ratings data is in its MCP connectors; [OneTick](../vendors/onetick.md)'s MCP, per the page, covers documentation and schema rather than market data; [Fitch](../vendors/fitch-solutions-ratings-data.md) listed some content as later.
6. **Distinguish vendor-training promises from your own rights.** "No training on your data" statements (Kepler, Hudson Labs, Auquan, Bynd and others) describe what the vendor does with your inputs. They do not say what you may do with the vendor's content.
7. **Ask about downstream sharing.** Derived outputs such as summaries, classifications, signals and trained models are covered by explicit clauses at [Event Registry](../vendors/event-registry.md) and [Kibot](../vendors/kibot.md). Most others are silent; a redistribution bar can reach agent outputs shared with colleagues or clients.
8. **Check where third-party content sits inside bundles.** [FactSet Portfolio Analytics](../vendors/factset-portfolio-analytics-risk.md) notes that third-party model content such as Barra may carry separate terms; [Datasite](../vendors/datasite.md)'s Claude connector needs the BlueFlame AI module; PitchBook's premium connector needs a separate enterprise licence with the AI partner.
9. **Compare with the aggregators.** Where a dataset is available both direct and bundled, see [aggregator vs direct](aggregator-vs-direct.md) and ask for the AI-use terms on both routes.

## Caveats

- **Nothing was tested.** MCP servers, connectors and AI features are recorded as the vendor describes them. Some entries rest on search summaries the page authors flag as not opened (FactSet Portfolio Analytics MCP, PitchBook, ROIC.ai, GLEIF's second MCP server, FMP-hosted MCP).
- **Terms were mostly not read.** Many terms pages returned 403, 404 or 429, or were not retrieved. "Unverified" means the wiki could not find or read a clause, not that none exists.
- **Enterprise agreements are not public.** Order forms, DPAs and enterprise terms, where AI rights are most likely negotiated, are outside the cached sources.
- **Vendor statements are not licence terms.** Entries marked "vendor statement" are marketing or security-page claims, dated where the page dates them.
- **The counts are mechanical.** They come from page frontmatter on 2026-12-11 and include parent and aggregator pages. A page whose `delivery` omits `mcp-server` is not counted even if its prose mentions MCP.
- **Dates move fast.** Most MCP launches cited here are from 2025-12 to 2026-11. Re-check before relying on them.

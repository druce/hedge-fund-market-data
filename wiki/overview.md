---
name: "Overview: the hedge-fund front-office data landscape"
slug: overview
kind: overview
last_verified: 2026-12-11
---

**As of 2026-12-11, the wiki's pages show a market where most datasets can be licensed direct from their owner, a few house bundles (Bloomberg, FactSet, LSEG, S&P Global, AlphaSense) sit on top as the integration layer, and the AI-research layer is arriving through MCP servers while the licence terms that govern AI use are still unverified on almost every page.**

This page is the landscape thesis for a hedge-fund CTO, CIO or head of data choosing vendors. It summarises the register of 266 pages (197 vendor, 50 product, 17 parent, 2 aggregator pages) and points to the comparison pages for detail. It uses only what the vendor pages state, with dates. Counts come from page frontmatter on 2026-12-11. For the machine-readable structure see [the taxonomy](../taxonomy.md); for the page catalog see [the index](../index.md).

## 1. How the 23 categories fit together

The wiki groups 23 categories into 8 clusters by data domain. The clusters run roughly from market inputs, through company and reference data, to content, and then to the AI tools that read the content. Page counts are by primary category.

| Cluster | Categories | Pages | What the cluster covers |
|---|---|---|---|
| Prices & trading | [Terminals & platforms](categories/terminals-platforms.md), [Developer APIs](categories/developer-apis.md), [Real-time, tick & derivatives](categories/realtime-tick-derivatives.md) | 50 | Terminals and enterprise platforms (the aggregators), self-serve price APIs, and low-latency, tick and options data |
| Credit & fixed income | [Fixed income pricing](categories/fixed-income-pricing.md), [CDS, loans & ratings](categories/cds-loans-ratings.md) | 21 | Evaluated bond prices, post-trade reporting, ratings and credit data |
| Fundamentals & filings | [Fundamentals & estimates](categories/fundamentals-estimates.md), [SEC filings & ownership](categories/sec-filings-ownership.md), [Private markets data](categories/private-markets-data.md) | 30 | Company financials, estimates, filings and holdings; private-company, fund and investor data |
| Reference, index & risk | [Reference data](categories/reference-data.md), [Index constituents](categories/index-constituents.md), [Risk & factor models](categories/risk-factor-models.md), [Securities lending & flows](categories/securities-lending-flows.md) | 28 | Identifiers and entities, benchmark licensing, risk models, short interest and fund flows |
| Macro, commodities & weather | [Macro & economic](categories/macro-economic.md), [Commodities & physical flows](categories/commodities-physical-flows.md), [Weather](categories/weather.md) | 25 | Economic series, commodity price reporting and physical flows, weather |
| Research content | [Transcripts & research search](categories/transcripts-research-search.md), [Sell-side research](categories/sell-side-research.md), [Expert networks](categories/expert-networks.md) | 35 | Transcripts, research distribution and management, expert calls |
| News & alternative data | [News & sentiment](categories/news-sentiment.md), [Alternative data](categories/alternative-data.md) | 27 | Newswires, NLP and sentiment, non-traditional datasets |
| AI research tools | [Research Q&A](categories/research-qa.md), [Agent platforms](categories/agent-platforms.md), [Due diligence & data room](categories/due-diligence-data-room.md) | 50 | Copilots and chat-over-documents, investment agent platforms, due-diligence agents |

Three things follow from the structure.

- **The terminal category is different in kind.** Every other category lists data owners. [Terminals & platforms](categories/terminals-platforms.md) lists the bundles that carry many of the other categories' data: [Bloomberg](vendors/bloomberg.md), [FactSet](vendors/factset.md), [LSEG](vendors/lseg.md), [S&P Global](vendors/sp-global.md). These are the "aggregators" in the rest of this page.
- **The AI cluster is the largest by page count and the thinnest by evidence.** [Research Q&A](categories/research-qa.md) alone holds 29 pages and stays one category by curator choice, with subcategories; the wiki plans to review that split after research.
- **Several categories are over the wiki's guideline of 20 pages or close to it.** [Research Q&A](categories/research-qa.md) (29), [News & sentiment](categories/news-sentiment.md) (19), [Expert networks](categories/expert-networks.md) (18) and [Real-time, tick & derivatives](categories/realtime-tick-derivatives.md) (18) use subcategories. Treat the page counts as a measure of how the wiki was scoped, not of market size: every seed-sheet row got a page.

How the evidence is distributed: of 266 pages, ratings (buy-side salience, 1 to 5) are 20 at 5, 78 at 4, 104 at 3, 61 at 2 and 3 at 1. The 5-rated pages are mostly the houses and exchange-scale owners, for example [Bloomberg](vendors/bloomberg.md), [FactSet](vendors/factset.md), [LSEG](vendors/lseg.md), [ICE](vendors/ice.md), [MSCI](vendors/msci.md), [Moody's](vendors/moodys.md), [AlphaSense](vendors/alphasense.md), plus public-good [FINRA TRACE](vendors/finra-trace.md) and expert network [GLG](vendors/glg.md). The rubric measures how established a vendor is and how much buy-side adoption evidence exists, not quality.

## 2. Aggregator versus direct

**The finding:** almost every dataset can be licensed direct from its owner. Bundles add one contract, one entitlement layer and workflow integration. The wiki found few items that can only be had through a bundle, and the clear case is each house's own terminal.

| Route | What the pages show | Page |
|---|---|---|
| Direct | 214 of 266 pages have `direct: true`, 48 are unverified and 4 are `false` | [Aggregator vs direct](comparisons/aggregator-vs-direct.md) |
| House terminals | [Bloomberg Terminal](vendors/bloomberg-terminal.md) is sold only by Bloomberg; Data License and B-PIPE are separate contracts. [LSEG Workspace](vendors/lseg-workspace.md) and [S&P Capital IQ Pro](vendors/sp-capital-iq-pro.md) are also house products with no third-party resale channel sourced | [Terminals & platforms](categories/terminals-platforms.md) |
| Third-party content inside houses | [S3 Partners](vendors/s3-partners.md) short-interest data is on Bloomberg Data License Per Security (S3 release, 2025-09-16); [GLG](vendors/glg.md) transcripts are searchable in Bloomberg and FactSet; [Reuters News via LSEG](vendors/reuters-news-via-lseg.md) is sold to finance only through LSEG | [Aggregator vs direct](comparisons/aggregator-vs-direct.md) |
| Cloud marketplaces | 46 pages carry an `available_via` tag. [Snowflake Marketplace](vendors/snowflake-marketplace.md) is tagged on 25 and [Databricks Marketplace](vendors/databricks-marketplace.md) on 3 (see caveats on how thin some of these are) | [Snowflake Marketplace](vendors/snowflake-marketplace.md) |
| Open or public | [FRED](vendors/fred.md), [SEC EDGAR APIs](vendors/sec-edgar-apis.md), [GLEIF](vendors/gleif.md), [OpenFIGI](vendors/openfigi.md) and [CFTC COT](vendors/cftc-commitments-of-traders.md) are free; ten pages carry the `public-good` status | [Free and low-cost stack](comparisons/free-and-low-cost-stack.md) |

What this means for the buyer:

1. **The bundle question is per dataset, not per vendor.** [LSEG](vendors/lseg.md) says every product is sold direct, and [S&P Global](vendors/sp-global.md) sells most products both inside Capital IQ Pro and direct. The practical question is whether a direct enterprise feed beats the entitlement you already hold. The wiki does not source what datasets cost inside a bundle, so ask each house for an itemised entitlement list.
2. **Marketplaces change delivery, not licensability.** [Snowflake Marketplace](vendors/snowflake-marketplace.md) moves delivery and billing into a warehouse you already run. [Daloopa](vendors/daloopa.md) says eligible customers can buy against committed Snowflake spend (since 2026-11-18). Neither marketplace page found a named hedge fund buying through it.
3. **Specialists are usually direct.** Exchange history ([CME DataMine](vendors/cme-datamine.md), [Cboe DataShop](vendors/cboe-datashop.md)), weather, due diligence and most energy specialists show no sourced bundle route in the pages.

See [Aggregator vs direct](comparisons/aggregator-vs-direct.md) for the category-by-route grid. A dash there means no route is sourced, not that none exists.

## 3. Buy versus build

The wiki is a buyer's map, so it records "build" mainly where a vendor page names it as the alternative.

| Layer | Buy | Build or self-run, as the pages describe it |
|---|---|---|
| Prices and history | Developer APIs with published rate cards, such as [Alpha Vantage](vendors/alpha-vantage.md) (premium from $49.99 a month), [Intrinio](vendors/intrinio.md) and [Databento](vendors/databento.md) (usage pricing, $125 free credit) | Fund running its own direct-feed handling can build feed handlers or buy a software normalizer; [Exegy](vendors/exegy.md) is the infrastructure-layer option and is not a data licensor |
| Tick storage and analytics | [Tick Data](vendors/tick-data.md) and OneTick cloud for history without running infrastructure | Buy the [OneTick](vendors/onetick.md) platform for in-house tick storage and analytics. [OneTick](vendors/onetick.md) merged with KX on 2025-09-15 (company release) and overlap is an open question |
| Company models | [Canalyst](vendors/canalyst.md) models, now inside [AlphaSense](vendors/alphasense.md) | Described on its page as a long-running alternative to building company models in-house |
| Private-company credit risk | [Moody's EDF-X](vendors/moodys-edf-x.md) | Described as an alternative to building private-company default probabilities in-house |
| Filings and macro | Commercial wrappers such as [sec-api.io](vendors/sec-api-io.md) | Free primary sources: [SEC EDGAR APIs](vendors/sec-edgar-apis.md) and [FRED](vendors/fred.md) |
| Research workbench | Commercial terminals and AI tools | [OpenBB](vendors/openbb.md) offers an open-source data platform (Apache 2.0) plus paid Pro; its assets move to a non-profit per an unconfirmed company notice of 2026-10-01 |
| Data sourcing | Direct vendor contracts | [Neudata](vendors/neudata.md) competes with in-house data-sourcing teams as a discovery layer |

Constraints on "build" shown on the pages:

- **Low-cost licences are mostly personal or internal.** Most plans sourced in [Free and low-cost stack](comparisons/free-and-low-cost-stack.md) are personal, internal-use or non-commercial. A fund usually needs a higher tier or a written agreement. The wiki did not verify whether a small fund's own use counts as personal.
- **Cheap tiers give delayed or end-of-day data.** Real-time consolidated and full-depth feeds are priced as add-ons carrying exchange licences.
- **Free data has its own terms.** [FINRA short interest](vendors/finra-short-interest.md) website terms bar building a database; [FRED](vendors/fred.md) third-party series need owner permission for non-personal use.
- **Point-in-time history is rarely documented.** 249 of 266 pages are `unverified` on point-in-time, 13 are `partial` and 4 are `yes`. A fund building its own backtest store should treat this as a diligence item, not an assumption.

## 4. AI readiness

**The finding:** MCP availability and licence clarity are decoupled. 78 pages list an MCP server as a delivery route, but 234 of 266 pages leave `ai_use_terms` `unverified`, and the remaining entries are mostly vendor statements about their own models, not clauses in the data licence.

- **Incumbents are shipping MCP.** [FactSet](vendors/factset.md) announced a production MCP server with nine datasets on 2025-12-16; [LSEG](vendors/lseg.md) describes an MCP server exposing licensed content to several assistants (July 2026); [S&P Capital IQ Pro](vendors/sp-capital-iq-pro.md) has ChatIQ and a Kensho-built MCP server (2025-07-15); [Bloomberg Terminal](vendors/bloomberg-terminal.md) lists ASKB (beta, 2026-02-23); [AlphaSense](vendors/alphasense.md) has a SuperAnalyst MCP.
- **Access is usually entitlement-gated.** [AlphaSense](vendors/alphasense.md), [GLG](vendors/glg.md), [Fitch Solutions Ratings Data](vendors/fitch-solutions-ratings-data.md), [Preqin](vendors/preqin.md) and [LSEG](vendors/lseg.md) tie access to existing entitlements. That keeps permissioning but does not itself grant training or retrieval-augmented generation (RAG) rights.
- **Where training is written down, it is priced or barred separately.** [Energy Aspects](vendors/energy-aspects.md) (separate Training Licence), [Macrobond](vendors/macrobond.md) (separate generative-AI entitlement), [Massive](vendors/massive.md) (barred unless an Order Form permits) and [Ortex](vendors/ortex.md) (consumer terms bar it).
- **No stated terms at the largest houses.** For [Bloomberg Terminal](vendors/bloomberg-terminal.md), [FactSet](vendors/factset.md), [LSEG](vendors/lseg.md) and [ICE](vendors/ice.md), no cached source states LLM-use, training or redistribution terms.
- **Some whole categories have no recorded position.** [Fixed income pricing](categories/fixed-income-pricing.md), [Index constituents](categories/index-constituents.md), [Weather](categories/weather.md), [Sell-side research](categories/sell-side-research.md), [Due diligence & data room](categories/due-diligence-data-room.md), [Private markets data](categories/private-markets-data.md) and [Risk & factor models](categories/risk-factor-models.md) record no AI-use position at all.
- **Most AI research tools are software, not data.** They depend on content licences you must already hold. [Matterfact](vendors/matterfact.md) uses licensed FactSet and S&P Capital IQ content, and its page says the terms for that data are not stated.

Treat "AI-ready" as a contract question to settle in writing: inference, retrieval and training are separate rights, and a vendor's "no training on your data" statement says nothing about what you may do with the vendor's content. See [AI-ready data](comparisons/ai-ready-data.md) for the vendor-by-vendor tables and buyer asks.

## 5. Consolidation

**The finding:** many research-content and data assets now sit with a small set of acquirers or private-equity owners, and several deals that look settled are not sourced as closed.

| Pattern | Pages show | Pages |
|---|---|---|
| Strategic roll-ups in research content | Tegus (about $930M, closed 2024-07-08), with BamSEC and Canalyst inside, is part of [AlphaSense](vendors/alphasense.md); [BlueMatrix](vendors/bluematrix.md) has absorbed Street Contxt and Aiera (2026-11-12) and agreed to buy RMS Partners from FactSet (announced 2025-09-16) | [Tegus](vendors/tegus.md), [Street Contxt](vendors/street-contxt.md), [Aiera](vendors/aiera.md) |
| Terminal-house deals | S&P Global and IHS Markit merged 2022-02-28; [Visible Alpha](vendors/visible-alpha.md) closed 2024-05-01; [LSEG](vendors/lseg.md) retired the Refinitiv brand after 2021-01-29 | [S&P Global](vendors/sp-global.md), [Visible Alpha](vendors/visible-alpha.md) |
| Index and data owners | [Morningstar](vendors/morningstar.md) completed CRSP on 2026-02-02 and renamed the indexes on 2026-07-28; [MSCI](vendors/msci.md) agreed Vantager on 2026-03-02 | [CRSP / WRDS](vendors/crsp-wrds.md), [Vantager](vendors/vantager.md) |
| Private-equity ownership | Thoma Bravo (BlueMatrix), Nordic Capital (BMLL, reported), Francisco Partners (Macrobond, The Weather Company), TA Associates (KX) and others | [BMLL](vendors/bmll.md), [Macrobond](vendors/macrobond.md), [OneTick](vendors/onetick.md) |
| AI-tool tuck-ins | [Datasite](vendors/datasite.md) with BlueFlame AI; Rogo with Plux; Model ML with Captide (pending) | [BlueFlame AI](vendors/blueflame-ai.md), [Plux](vendors/plux.md), [Captide](vendors/captide.md) |

**Pending, not closed, on 2026-12-11** (seven pages carry `acquired-pending`):

| Target | Buyer | Status | Page |
|---|---|---|---|
| Octus | LSEG | Agreed 2026-10-22 for $3.535B cash; close expected H1 2027 | [Octus](vendors/octus.md) |
| Enverus | Blackstone | Announced 2025-08-06; close not confirmed | [Enverus](vendors/enverus.md) |
| Trepp | Fitch Group | Announced 2026-04-30; close unconfirmed | [Trepp](vendors/trepp.md) |
| OptionMetrics | Equality Asset Management | Completion announced 2026-08-05 per a release mirror; wire page not opened | [OptionMetrics](vendors/optionmetrics.md) |
| Rivanna | Rogo | Only Rivanna's homepage says so | [Rivanna](vendors/rivanna.md) |
| Captide | Model ML | Announced 2026-02-12; no closing date | [Captide](vendors/captide.md) |
| Accern | Wand AI | Based on a LinkedIn title and blog snippet | [Accern](vendors/accern.md) |

Deutsche Börse's purchase of General Atlantic's remaining 20% of ISS STOXX (announced 2026-02-11) is also unconfirmed as closed ([STOXX](vendors/stoxx.md)). Practical consequences for a buyer: renewals may now be priced or contracted with a parent; brand and product continuity is not guaranteed after a rename; and a pending deal is a change-of-control risk during your contract term. See [M&A map](comparisons/ma-map.md).

## 6. Where the evidence is thin

The wiki's discipline is that an unsourced claim stays `unverified`. The size of those gaps is itself a finding.

| Field | Pages `unverified` (of 266) | What it means |
|---|---|---|
| `hf_traction` | 136 | Hedge-fund use is claimed or inferred, not shown. The rubric caps a rating at 3 when traction is unverified |
| `ai_use_terms` | 234 | LLM, RAG and training rights unknown for most vendors |
| `redistribution` | 234 | Onward-use limits unknown; these sit in enterprise agreements |
| `point_in_time` | 249 | Backtest-grade history not documented |
| `pricing_model` | 127 | Roughly half of pages state no pricing model |
| `direct` | 48 | Whether a vendor sells direct is unconfirmed |

Practical reading:

- **A rating is a salience score, not an endorsement.** Rating 5 for the large houses rests on scale. For example, the terminals category page notes FactSet lists hedge funds among client types without naming any, and ICE's figure on top-hedge-fund customers is a 2022 company claim ([ICE Data Services](vendors/ice-data-services.md)).
- **Customer evidence is mostly vendor-claimed.** Where pages record traction, it is often anonymous testimonials, logos or company-stated customer counts (see [Databento](vendors/databento.md) and [OneTick](vendors/onetick.md) for examples that are better sourced than most).
- **Pricing is rarely public.** Published rate cards exist mainly at the low end; seat and enterprise prices for FactSet, LSEG Workspace, S&P Capital IQ Pro and AlphaSense are unpublished or unverified. The one Bloomberg Terminal figure (about USD 31,980 per terminal in 2025) is a secondary trade summary ([Bloomberg](vendors/bloomberg.md)).
- **Big-name ownership and scale figures are secondary.** Bloomberg ownership and revenue are estimates from press, and the page says so.

## Where to go next

- [Aggregator vs direct](comparisons/aggregator-vs-direct.md): route per category.
- [M&A map](comparisons/ma-map.md): who owns what, and what is pending.
- [AI-ready data](comparisons/ai-ready-data.md): MCP routes and AI-use terms.
- [Free and low-cost stack](comparisons/free-and-low-cost-stack.md): what a small fund can assemble cheaply, and what it cannot.

## Caveats

- **The counts are mechanical.** They come from page frontmatter on 2026-12-11 and include parent and aggregator pages. The generated table in [the taxonomy](../taxonomy.md) shows different per-category vendor counts (253 in total) and has not been synced to the 266 pages used here.
- **The wiki's scope was set by a seed sheet.** Every seed row got a page, including thin vendors, so page counts do not measure market share and absence of a vendor is not evidence it is unimportant.
- **A page count of "no route" is not a negative finding.** A dash in the aggregator grid means no route is sourced, not that none exists. Many marketplace tags rest on vendor-site channel lists rather than a listing page, and Snowflake's own marketplace pages could not be fetched.
- **Nothing was tested.** MCP servers and AI features are recorded as the vendor describes them. Several entries rest on search summaries the page authors flag as not opened.
- **Terms were mostly not read.** Many terms pages returned errors or were not retrieved, and enterprise agreements, where AI and redistribution rights are most likely negotiated, are outside the cached sources. "Unverified" means the wiki could not find or read a clause, not that none exists.
- **Deals.** The pending list above is as of 2026-12-11. Announced is not closed; each pending row has a `verify_after` date on its page. Ownership of large private companies and several PE-held vendors was not re-confirmed after the dates shown.
- **No buy-side adoption data by channel.** The wiki does not compare how funds actually split spend between bundles, direct contracts and marketplaces, or how many funds use any given AI tool.
- **Dates move fast.** Most MCP launches and 2026 deals cited here are from 2025-12 to 2026-11. Re-check before relying on them.

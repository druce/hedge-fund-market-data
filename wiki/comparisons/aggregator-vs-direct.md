---
name: Aggregator vs direct
slug: aggregator-vs-direct
kind: comparison
last_verified: 2026-12-11
---

**As of 2026-12-11, almost every dataset in the wiki can be licensed direct from its owner. Bundles (Bloomberg, FactSet, LSEG, S&P Capital IQ) mainly add one contract, one entitlement layer and workflow integration, and the two cloud marketplaces move delivery into a warehouse the fund already runs. The wiki found few datasets that can only be had through a bundle, and the one clear case is each house's own terminal.**

This page maps each of the 23 categories against the eight routes a buyer can take. It uses only what the vendor pages state. A dash means no route is sourced on the pages. That is not proof that none exists. Every claim links to the page that sources it.

## How to read the tables

- **Listed:** a vendor page records the route with a date or a named source.
- **Claimed or unconfirmed:** the route rests on a vendor site, a trade-press snippet or a search summary, and the page says so.
- **Direct:** the owner sells the data under its own contract. The `direct` flag is `true` on the cited pages unless the cell says "unverified".
- [Nasdaq Data Link](../vendors/nasdaq-data-link.md) and [CRSP / WRDS](../vendors/crsp-wrds.md) are also aggregators in the register, but they are not columns here. They appear in the cells where a page sources them.

## 1. Category-level map

Parent bundles: [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md), [S&P Global](../vendors/sp-global.md), [AlphaSense](../vendors/alphasense.md). Marketplaces: [Snowflake Marketplace](../vendors/snowflake-marketplace.md), [Databricks Marketplace](../vendors/databricks-marketplace.md).

### Prices and trading

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Terminals & platforms](../categories/terminals-platforms.md) | [Bloomberg Terminal](../vendors/bloomberg-terminal.md) is the house product, sold only by Bloomberg; Data License and B-PIPE are separate contracts ([Bloomberg](../vendors/bloomberg.md)) | [FactSet](../vendors/factset.md) Workstation plus feeds and APIs; a nine-dataset MCP server since 2025-12-16 | [LSEG Workspace](../vendors/lseg-workspace.md) is the house product | [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md) is the house product; several datasets reach Databricks via Delta Sharing (2025-05-28) ([S&P Global](../vendors/sp-global.md)) | Platform, API and MCP sold by [AlphaSense](../vendors/alphasense.md) itself | FactSet: 58 datasets in 2020-05, current set unverified ([Snowflake Marketplace](../vendors/snowflake-marketplace.md)) | [Databricks Marketplace](../vendors/databricks-marketplace.md) names FactSet as a featured provider; datasets unverified | Each house sells its own front end. [Morningstar Direct](../vendors/morningstar-direct.md), [Koyfin](../vendors/koyfin.md), [YCharts](../vendors/ycharts.md), [TIKR](../vendors/tikr.md): direct, no resale channel documented |
| [Developer APIs](../categories/developer-apis.md) | — | — | — | — | — | — | — | All 15 pages direct, `available_via` empty: [Intrinio](../vendors/intrinio.md), [Financial Modeling Prep](../vendors/financial-modeling-prep.md), [Alpha Vantage](../vendors/alpha-vantage.md), [Massive](../vendors/massive.md). [marketstack](../vendors/marketstack.md) resells Tiingo and IEX data. [Yahoo Finance](../vendors/yahoo-finance.md) has no supported data API |
| [Real-time, tick & derivatives](../categories/realtime-tick-derivatives.md) | [Bloomberg](../vendors/bloomberg.md) sells its own real-time feed (B-PIPE); no third-party tick vendor is sourced on it | — | [LSEG](../vendors/lseg.md) lists Tick History on Databricks (own product) | — | — | [BMLL](../vendors/bmll.md) (order-book history, T+1, listed); [OptionMetrics](../vendors/optionmetrics.md) (customers need their own Snowflake licence) | [BMLL](../vendors/bmll.md): trade press only, listing page not opened; [LSEG](../vendors/lseg.md) lists Tick History | [CME DataMine](../vendors/cme-datamine.md), [Cboe DataShop](../vendors/cboe-datashop.md), [NYSE TAQ](../vendors/nyse-taq.md), [Databento](../vendors/databento.md), [OneTick](../vendors/onetick.md), [Tick Data](../vendors/tick-data.md): direct. TAQ and OptionMetrics are also on WRDS ([CRSP / WRDS](../vendors/crsp-wrds.md)), mainly an academic channel |

### Credit and fixed income

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Fixed income pricing](../categories/fixed-income-pricing.md) | [Bloomberg BVAL](../vendors/bloomberg-bval.md), via Bloomberg; also an enterprise feed, extra cost for Data License | [MarketAxess CP+](../vendors/marketaxess-cp.md) in FactSet Workstation (trade press, 2025-09-09) | [LSEG Pricing Service](../vendors/lseg-pricing-service.md) via LSEG; Workspace route unverified | [S&P Global Evaluated Bond Pricing](../vendors/sp-global-evaluated-bond-pricing.md), own product; S&P agreed to integrate CP+ (release of 2024-10-31), go-live unconfirmed ([MarketAxess CP+](../vendors/marketaxess-cp.md)) | — | — | — | All sellers are the pricers themselves: [ICE Pricing & Reference Data](../vendors/ice-pricing-reference-data.md), [Tradeweb Ai-Price](../vendors/tradeweb-ai-price.md), [SOLVE](../vendors/solve.md), [FINRA TRACE](../vendors/finra-trace.md), [MSRB EMMA](../vendors/msrb-emma.md). TRACE history is also on WRDS |
| [CDS, loans & ratings](../categories/cds-loans-ratings.md) | — | [Fitch Solutions ratings data](../vendors/fitch-solutions-ratings-data.md) in FactSet workstations (2013 report, not rechecked) | [Octus](../vendors/octus.md): LSEG agreed to buy it for $3.535B (announced 2026-10-22), **pending**, close expected H1 2027 | [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md) also inside Capital IQ Pro; [Moody's ratings data](../vendors/moodys-ratings-data.md) historically supplied S&P Xpressfeed (2014), not re-verified | — | [Moody's ratings data](../vendors/moodys-ratings-data.md) (release of 2026-11-24); [Moody's EDF-X](../vendors/moodys-edf-x.md); [S&P Global Ratings data](../vendors/sp-global-ratings-data.md) (release of 2025-11-18); [S&P Global CDS pricing](../vendors/sp-global-cds-pricing.md) only in snippets | — | All sold direct. [Octus](../vendors/octus.md) lists Snowflake and Databricks shares; whether these are Marketplace listings is unconfirmed |

### Fundamentals and filings

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Fundamentals & estimates](../categories/fundamentals-estimates.md) | — (page does not cover Bloomberg's own fundamentals) | [Wall Street Horizon](../vendors/wall-street-horizon.md) on Open:FactSet Marketplace (2019-11-19), not re-checked | — | [Visible Alpha](../vendors/visible-alpha.md): direct and a Capital IQ Pro add-on (launched 2025-03-25) | [Canalyst](../vendors/canalyst.md) models now part of AlphaSense; standalone licence unconfirmed | [Daloopa](../vendors/daloopa.md) (since 2026-11-18, can use committed Snowflake spend); [CRSP / WRDS](../vendors/crsp-wrds.md); [Visible Alpha](../vendors/visible-alpha.md) unconfirmed | — | [Estimize](../vendors/estimize.md), [Sharadar](../vendors/sharadar.md), [Zacks Data](../vendors/zacks-data.md), [roic.ai](../vendors/roic-ai.md): empty `available_via`. [Fiscal.ai](../vendors/fiscal-ai.md): direct unverified |
| [SEC filings & ownership](../categories/sec-filings-ownership.md) | — | — | — | — | [BamSEC](../vendors/bamsec.md) is a sub-product of AlphaSense, no documented API | — | — | [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) free, no key. [Audit Analytics](../vendors/audit-analytics.md) and [2iQ Research](../vendors/2iq-research.md) also on WRDS. [Intelligize](../vendors/intelligize.md), [Fintel](../vendors/fintel.md), [WhaleWisdom](../vendors/whalewisdom.md): direct |
| [Private markets data](../categories/private-markets-data.md) | — | — | — | — | — | — | — | [Preqin](../vendors/preqin.md): direct, also inside BlackRock Aladdin/eFront. [MSCI Private Capital Solutions](../vendors/msci-private-capital-solutions.md): direct (Private i, Data API). [PitchBook](../vendors/pitchbook.md): sold by Morningstar per licensed user, `direct` unverified |

### Reference, index and risk

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Reference data](../categories/reference-data.md) | [OpenFIGI](../vendors/openfigi.md): Bloomberg carries FIGI fields, not sourced | CUSIP Global Services is a FactSet unit; no separate page ([FactSet](../vendors/factset.md)) | — | — | — | [Exchange Data International](../vendors/exchange-data-international.md) (21 products, 2025-01-29); [Moody's Orbis](../vendors/moodys-orbis.md) (datasets not named) | — | [GLEIF](../vendors/gleif.md) and [OpenFIGI](../vendors/openfigi.md) are free; [SIX Financial Information](../vendors/six-financial-information.md) direct |
| [Index constituents](../categories/index-constituents.md) | [Bloomberg Indices](../vendors/bloomberg-indices.md): sold direct and on the Terminal | MSCI ICF format adopted 2011; current carriage unverified ([MSCI indexes](../vendors/msci-indexes.md)) | [FTSE Russell](../vendors/ftse-russell.md) integrated into LSEG data products | [S&P Dow Jones Indices](../vendors/sp-dow-jones-indices.md): `direct` unverified; redistributed by [ICE](../vendors/ice.md) | — | — | — | [MSCI indexes](../vendors/msci-indexes.md), [Solactive](../vendors/solactive.md), [STOXX](../vendors/stoxx.md): direct licence |
| [Risk & factor models](../categories/risk-factor-models.md) | [Bloomberg PORT](../vendors/bloomberg-port.md): not shown to be sold without a Bloomberg account; Snowflake delivery to PORT Enterprise clients since 2024-12-04 is client-account delivery | [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md) hosts Barra and other third-party models | — | — | — | [Axioma](../vendors/axioma.md) (since 2025-10-21); [MSCI Barra](../vendors/msci-barra.md) names Snowflake in its brochure, Marketplace specifically unverified | — | [MSCI Barra](../vendors/msci-barra.md), [Axioma](../vendors/axioma.md), [Northfield](../vendors/northfield-information-services.md), [BlackRock Aladdin Risk](../vendors/blackrock-aladdin-risk.md): direct |
| [Securities lending & flows](../categories/securities-lending-flows.md) | [S3 Partners](../vendors/s3-partners.md) on Data License Per Security (announced 2025-09-16) and the Terminal | [S3 Partners](../vendors/s3-partners.md) lists FactSet | [S3 Partners](../vendors/s3-partners.md) lists LSEG | [S&P Global Securities Finance](../vendors/sp-global-securities-finance.md) is S&P's own, delivered by SFTP, API and web portal | — | [S3 Partners](../vendors/s3-partners.md) (vendor-site channel list) | — | [ORTEX](../vendors/ortex.md) also via [Nasdaq Data Link](../vendors/nasdaq-data-link.md). [EPFR](../vendors/epfr.md), [Hazeltree](../vendors/hazeltree.md), [CFTC COT](../vendors/cftc-commitments-of-traders.md) (free), [FINRA short interest](../vendors/finra-short-interest.md): direct |

### Macro, commodities, weather

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Macro & economic](../categories/macro-economic.md) | [Macrobond](../vendors/macrobond.md) lists a Bloomberg Connector (integration) | [Macrobond](../vendors/macrobond.md) lists a FactSet integration | [S&P Global PMI](../vendors/sp-global-pmi.md) redistributed by LSEG (history from 1992) | [S&P Global PMI](../vendors/sp-global-pmi.md): Capital IQ Pro and the S&P Global Marketplace | — | [CEIC Data](../vendors/ceic-data.md) (launched 2023-09-28) | — | [FRED](../vendors/fred.md) free; [Haver Analytics](../vendors/haver-analytics.md), [Trading Economics](../vendors/trading-economics.md), [Macrobond](../vendors/macrobond.md) direct |
| [Commodities & physical flows](../categories/commodities-physical-flows.md) | [Argus Media](../vendors/argus-media.md), [Fastmarkets](../vendors/fastmarkets.md) | [Fastmarkets](../vendors/fastmarkets.md) | [Argus Media](../vendors/argus-media.md), [Fastmarkets](../vendors/fastmarkets.md); Platts carriage per LSEG FAQ not cached ([LSEG](../vendors/lseg.md)) | [S&P Global Platts](../vendors/sp-global-platts.md) is S&P's own | — | [S&P Global Platts](../vendors/sp-global-platts.md) (announced 2022-06-15); [Energy Aspects](../vendors/energy-aspects.md) (2026-02-19); [ICIS](../vendors/icis.md) and [Argus Media](../vendors/argus-media.md) unconfirmed | [S&P Global Platts](../vendors/sp-global-platts.md) | [Enverus](../vendors/enverus.md), [Rystad Energy](../vendors/rystad-energy.md), [Vortexa](../vendors/vortexa.md), [OPIS](../vendors/opis.md): no route sourced. [Kpler](../vendors/kpler.md) and [Wood Mackenzie](../vendors/wood-mackenzie.md): `direct` unverified |
| [Weather](../categories/weather.md) | — | — | — | — | — | — | — | [Commodity Weather Group](../vendors/commodity-weather-group.md), [DTN](../vendors/dtn.md), [The Weather Company](../vendors/the-weather-company.md), [Speedwell Climate](../vendors/speedwell-climate.md): direct. [Atmospheric G2](../vendors/atmospheric-g2.md): unverified |

### Research content, news and alternative data

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Transcripts & research search](../categories/transcripts-research-search.md) | — | [FactSet CallStreet](../vendors/factset-callstreet.md): standalone sale unverified | [LSEG StreetEvents](../vendors/lseg-streetevents.md): LSEG-sold and in Workspace products | — | [AlphaSense](../vendors/alphasense.md) sells platform, API and MCP itself | [LSEG StreetEvents](../vendors/lseg-streetevents.md) names Snowflake delivery, listing unchecked; [Serafis](../vendors/serafis.md) Snowflake or BigQuery delivery, not a listing | — | [Quartr](../vendors/quartr.md), [AlphaSense](../vendors/alphasense.md): direct. [Aiera](../vendors/aiera.md), [Serafis](../vendors/serafis.md): `direct` unverified |
| [Sell-side research](../categories/sell-side-research.md) | — | FactSet sold RMS Partners to BlueMatrix (announced 2025-09-16) and is its preferred data provider ([FactSet](../vendors/factset.md)) | — | [ONEaccess](../vendors/oneaccess.md) sits inside S&P via Visible Alpha; standalone status unverified | [Bipsync](../vendors/bipsync.md) is connected, not sold, by AlphaSense | — | — | [BlueMatrix](../vendors/bluematrix.md): broker research reaches buyers mostly through broker entitlements. Pricing unpublished |
| [Expert networks](../categories/expert-networks.md) | [GLG](../vendors/glg.md) transcripts in Terminal Document Search (2023-07-12) | [GLG](../vendors/glg.md) transcripts in Workstation Document Search (2023-09-14) | — | [Arbolus](../vendors/arbolus.md): vendor says its research shows in Capital IQ Pro; no S&P source | [Tegus](../vendors/tegus.md) and [Stream by AlphaSense](../vendors/stream-by-alphasense.md), reached via the platform | — | — | Call brokering is direct: [GLG](../vendors/glg.md), [Guidepoint](../vendors/guidepoint.md), [Third Bridge](../vendors/third-bridge.md), [Coleman Research](../vendors/coleman-research.md). [Inex One](../vendors/inex-one.md) publishes USD 500 per project plus call costs |
| [News & sentiment](../categories/news-sentiment.md) | [Bloomberg Event-Driven Feeds](../vendors/bloomberg-event-driven-feeds.md) (own); [MT Newswires](../vendors/mt-newswires.md); [Brain](../vendors/brain.md) (vendor-site claim) | [FactSet StreetAccount](../vendors/factset-streetaccount.md) (own); [MT Newswires](../vendors/mt-newswires.md) | [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md): LSEG is exclusive distributor to finance under a 30-year agreement from 2018 | — | — | [RavenPack](../vendors/ravenpack.md) (since 2023-07-24); [Brain](../vendors/brain.md) (vendor site) | — | [Dataminr](../vendors/dataminr.md), [Event Registry](../vendors/event-registry.md), [Marketaux](../vendors/marketaux.md), [NewsAPI.org](../vendors/newsapi-org.md): no aggregator found. [Dow Jones Newswires](../vendors/dow-jones-newswires.md): `direct` unverified |
| [Alternative data](../categories/alternative-data.md) | — | — | — | — | — | [SafeGraph](../vendors/safegraph.md): named as an integration, listing not confirmed | [SafeGraph](../vendors/safegraph.md): same caveat | [YipitData](../vendors/yipitdata.md), [M Science](../vendors/m-science.md), [Thinknum](../vendors/thinknum.md): direct. [M Science](../vendors/m-science.md) ships via Snowflake Share and Delta Sharing under its own contract |

### AI research tools

| Category | Bloomberg | FactSet | LSEG | S&P Capital IQ / S&P Global | AlphaSense | Snowflake MP | Databricks MP | Direct |
|---|---|---|---|---|---|---|---|---|
| [Research Q&A](../categories/research-qa.md) | — | — | — | [Kensho](../vendors/kensho.md): requested through the S&P Global Marketplace; MCP server and Python client | — | — | — | 28 of 29 pages have empty `available_via`. [Hebbia](../vendors/hebbia.md), [Rogo](../vendors/rogo.md): `direct` unverified |
| [Agent platforms](../categories/agent-platforms.md) | — | [Finster AI](../vendors/finster-ai.md) powers FactSet's AI for Banking (private preview, 2026-03-30) | — | [Farsight AI](../vendors/farsight-ai.md): S&P plans an add-on to Capital IQ Pro "later in 2026"; live status unverified | — | — | — | [Samaya AI](../vendors/samaya-ai.md), [BlueFlame AI](../vendors/blueflame-ai.md), [Portrait Analytics](../vendors/portrait-analytics.md) (AWS Marketplace, $10,000 per named user per 12 months, 2026-12-11): direct |
| [Due diligence & data room](../categories/due-diligence-data-room.md) | — | — | — | — | — | — | — | [Datasite](../vendors/datasite.md), [Anduin](../vendors/anduin.md), [Keye](../vendors/keye.md), [Finpilot](../vendors/finpilot.md): direct. [ToltIQ](../vendors/toltiq.md): `direct` unverified. [Ansarada](../vendors/ansarada.md) now sits inside Datasite |

## 2. Notable vendor-level cases

These are the vendors that appear in more than one channel, or whose channel carries a caveat that changes the buy decision.

| Vendor | Routes sourced (2026-12-11) | Caveat |
|---|---|---|
| [S3 Partners](../vendors/s3-partners.md) | Bloomberg (Data License Per Security, Terminal, BQL), FactSet, LSEG, Snowflake, also direct | Bloomberg route confirmed by S3's own release of 2025-09-16, not by Bloomberg ([Bloomberg](../vendors/bloomberg.md)). Pricing unpublished |
| [GLG](../vendors/glg.md) | Direct (myGLG, SFTP content feed); transcripts in Bloomberg and FactSet search | Terminals carry transcripts, not call brokering ([Expert networks](../categories/expert-networks.md)) |
| [Argus Media](../vendors/argus-media.md) and [Fastmarkets](../vendors/fastmarkets.md) | Direct plus Bloomberg and LSEG; Fastmarkets also FactSet | Argus's Snowflake listing is unconfirmed |
| [S&P Global Platts](../vendors/sp-global-platts.md) | S&P direct, Snowflake and Databricks listings | Named listings sourced; ICE distribution also recorded ([Commodities](../categories/commodities-physical-flows.md)) |
| [MarketAxess CP+](../vendors/marketaxess-cp.md) | Direct, FactSet Workstation, and a planned S&P integration | S&P go-live unconfirmed |
| [Moody's ratings data](../vendors/moodys-ratings-data.md) | Direct and Snowflake Marketplace (2026-11-24) | Other-house redistribution is historical (2013, 2014) and not re-verified |
| [Daloopa](../vendors/daloopa.md) | Direct and Snowflake Marketplace (2026-11-18) | Can be bought against committed Snowflake spend, per its release |
| [BMLL](../vendors/bmll.md) | Direct, Snowflake, Databricks | Databricks route rests on trade press |
| [OptionMetrics](../vendors/optionmetrics.md) | Direct, Snowflake (customer's own Snowflake licence), WRDS | Ownership change reported (completion announced 2026-08-05); status `acquired-pending`, verify after 2027-01-31 |
| [Octus](../vendors/octus.md) | Direct, Snowflake and Databricks shares | LSEG purchase **pending**, so distribution may change |
| [Kensho](../vendors/kensho.md) | S&P Global Marketplace only (plus direct) | Whether a Capital IQ Pro subscription is needed: not stated |
| [Macrobond](../vendors/macrobond.md) | Direct, with Bloomberg and FactSet connectors, Snowflake and Databricks feeds | Marketplace listing not checked; ownership close date not found |
| [Visible Alpha](../vendors/visible-alpha.md) | Direct from S&P, Capital IQ Pro add-on | Snowflake listing unconfirmed |
| [ORTEX](../vendors/ortex.md) | Direct and Nasdaq Data Link | Other distributors named on its own site |

## 3. What the pages show as available only bundled

Few items qualify, and most carry an "unverified" on the standalone question.

| Item | Bundle | What the page says |
|---|---|---|
| Bloomberg Terminal, with BQL and PORT access | [Bloomberg](../vendors/bloomberg.md) | Terminal is sold only by Bloomberg ([Bloomberg Terminal](../vendors/bloomberg-terminal.md)). [Bloomberg PORT](../vendors/bloomberg-port.md) is not shown to be sold without Bloomberg credentials. BQL from Excel and BQuant needs Terminal-linked credentials |
| [Tegus](../vendors/tegus.md), [Stream by AlphaSense](../vendors/stream-by-alphasense.md), [BamSEC](../vendors/bamsec.md), [Canalyst](../vendors/canalyst.md) | [AlphaSense](../vendors/alphasense.md) | Reached through the platform. Standalone access or API is not confirmed, except Tegus Expert Call Services |
| [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) | [LSEG](../vendors/lseg.md) | No Reuters-direct finance route; LSEG is the exclusive distributor |
| [FactSet CallStreet](../vendors/factset-callstreet.md) | [FactSet](../vendors/factset.md) | Standalone sale unverified |
| [Farsight AI](../vendors/farsight-ai.md) add-on | [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md) | Planned as an add-on; live status unverified |
| [Ansarada](../vendors/ansarada.md), [Plux](../vendors/plux.md) | [Datasite](../vendors/datasite.md), [Rogo](../vendors/rogo.md) | Absorbed by an owner; Plux has `direct: false`, so look at Rogo |
| [Intex](../vendors/intex.md) | Aladdin, FactSet, MSCI, ICE and others | The page records embedding as integration, not resale |

The Terminal is the main case. For the others the wiki records "integration" or "unverified", not exclusivity.

## 4. What the pages show as direct only

- **Developer and low-cost APIs:** all 15 vendors in [Developer APIs](../categories/developer-apis.md).
- **Public-good and free sources:** [FRED](../vendors/fred.md), [SEC EDGAR APIs](../vendors/sec-edgar-apis.md), [GLEIF](../vendors/gleif.md), [OpenFIGI](../vendors/openfigi.md), [CFTC COT](../vendors/cftc-commitments-of-traders.md). [FINRA TRACE](../vendors/finra-trace.md) and [MSRB EMMA](../vendors/msrb-emma.md) are direct too, with TRACE history also on WRDS.
- **Exchange history:** [CME DataMine](../vendors/cme-datamine.md) (searches of Snowflake, Databricks and LSEG found no listing) and [Cboe DataShop](../vendors/cboe-datashop.md).
- **Weather, alternative data, due diligence, sell-side research:** no sourced bundle route in any of the four categories.
- **Software, not data:** most research Q&A and agent tools. They need content licences you must already hold. [Matterfact](../vendors/matterfact.md) uses licensed FactSet and S&P Capital IQ content, and its page says the terms for that data are not stated.
- **Energy specialists:** [Enverus](../vendors/enverus.md), [Rystad Energy](../vendors/rystad-energy.md), [Vortexa](../vendors/vortexa.md), [OPIS](../vendors/opis.md).

## 5. The buy decision

**Where a bundle tends to win**

1. **You already hold the seat.** Terminal-linked entitlements cost nothing extra for data inside the bundle. [GLG](../vendors/glg.md) transcripts, [Argus Media](../vendors/argus-media.md) and [Fastmarkets](../vendors/fastmarkets.md) assessments, [S3 Partners](../vendors/s3-partners.md) short interest and [MT Newswires](../vendors/mt-newswires.md) appear inside Bloomberg, FactSet or LSEG workflows. The wiki does not source what each costs inside the bundle, so ask each house for an itemised entitlement list.
2. **One contract and one entitlement layer.** [LSEG](../vendors/lseg.md) says its products are sold direct, and the practical question is per dataset: whether a direct enterprise feed beats the Workspace entitlement. [S&P Global](../vendors/sp-global.md) frames it the same way.
3. **The product has no standalone route.** Use the bundle where the wiki found no direct sale: [Bloomberg PORT](../vendors/bloomberg-port.md), [Bloomberg Terminal](../vendors/bloomberg-terminal.md), [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md).
4. **Model plus data in one place.** [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md) hosts Barra and other models. [MSCI Barra](../vendors/msci-barra.md) says separate licensing is needed to use multiple Barra and FactSet systems, so check the licence before assuming one contract covers both.

**Where direct tends to win**

1. **Regulatory and public data.** [FINRA TRACE](../vendors/finra-trace.md) charges $1,500 per month for a real-time vendor feed, $60 per professional user for real-time display and $7,500 for an enterprise display licence. [MSRB EMMA](../vendors/msrb-emma.md) charges $11,000 a year for the real-time transaction feed. [FRED](../vendors/fred.md) and [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) are free. A terminal seat is not needed to get these; most funds receive them embedded in terminal and pricing services ([Fixed income pricing](../categories/fixed-income-pricing.md)).
2. **Cost and flexibility at the low end.** The wiki sources published rate cards direct: [Alpha Vantage](../vendors/alpha-vantage.md) premium from $49.99 a month, [Intrinio](../vendors/intrinio.md) from $150 a month, [OANDA Exchange Rates API](../vendors/oanda-exchange-rates-api.md) from $450 a month, [Massive](../vendors/massive.md) Stocks Business at $2,499 a month, and [Databento](../vendors/databento.md) usage pricing with $125 of free credit (2026-12-11). Against that, [Bloomberg Terminal](../vendors/bloomberg-terminal.md) was about USD 31,980 per terminal in 2025 (trade summary, secondary), with a 6.5% increase from 2025-01-01 reported for data licences and B-PIPE as well ([Bloomberg](../vendors/bloomberg.md)). These are not like-for-like products. Cheap plans are mostly personal or internal use, and several vendors require a written agreement for a firm ([Developer APIs](../categories/developer-apis.md)). Budget for the business tier.
3. **Specialist depth.** Where one vendor is the source of record (exchange history, [S&P Global Platts](../vendors/sp-global-platts.md) assessments, ratings), the bundle usually carries a subset. The wiki records what a bundle lists, not what it omits, so test coverage on your own universe.
4. **Redistribution and AI use.** Terms are `unverified` on most pages. [Alpha Vantage](../vendors/alpha-vantage.md), [Finnhub](../vendors/finnhub.md) and [Tiingo](../vendors/tiingo.md) restrict firm or redistribution use on personal plans. For AI workloads a direct contract is where you can negotiate LLM and RAG terms; no page sources a marketplace-wide clause ([Snowflake Marketplace](../vendors/snowflake-marketplace.md)).

**Where a cloud marketplace changes the answer**

- It moves delivery and billing into a warehouse you already run. It does not widen what is licensable ([Snowflake Marketplace](../vendors/snowflake-marketplace.md)). Paid listings are priced by the provider, usage-based or flat-fee, and billing runs through Snowflake. Capacity commitments can be used, and [Daloopa](../vendors/daloopa.md) says eligible customers can buy against committed Snowflake spend.
- Snowflake has more sourced listings than [Databricks Marketplace](../vendors/databricks-marketplace.md). Databricks has sourced listings from [LSEG](../vendors/lseg.md) (Lipper, Cross Asset Analytics, Quantitative Analytics Database, Tick History), [S&P Global Platts](../vendors/sp-global-platts.md) and [S&P Capital IQ Pro](../vendors/sp-capital-iq-pro.md).
- Neither marketplace page found a named hedge fund or asset manager buying through it. Treat it as a delivery option, not a reason to pick a vendor. Listings with weaker evidence (SafeGraph, Visible Alpha, ICIS, Argus Media) need a call to the vendor.

**Rule of thumb from the pages**

| If you | Then |
|---|---|
| Already pay for a terminal and need a niche dataset occasionally | Check the bundle's entitlement list first; the wiki shows Bloomberg, FactSet and LSEG carrying GLG, S3, Argus, Fastmarkets and MT Newswires |
| Run a Snowflake or Databricks warehouse and want data without ETL | Look for a marketplace listing, and confirm it is a listing, not a data share under a direct contract |
| Need regulatory or macro data for a model | Go direct, or use the free source ([FRED](../vendors/fred.md), [SEC EDGAR APIs](../vendors/sec-edgar-apis.md)) |
| Buy AI research tools | Buy direct, then confirm which content licences the tool needs you to hold |
| Need real-time or tick data in production | Buy direct from the exchange or tick vendor; the wiki sources no bundle carrying equivalent tick history |

## Caveats

- **Absence is not proof.** A dash means no route is sourced on the pages, not that none exists. Several category pages say so explicitly.
- **Weak evidence is labelled in the cells.** Snowflake `available_via` tags for [CRSP / WRDS](../vendors/crsp-wrds.md), [S3 Partners](../vendors/s3-partners.md), [Brain](../vendors/brain.md), [Argus Media](../vendors/argus-media.md), [SafeGraph](../vendors/safegraph.md), [Visible Alpha](../vendors/visible-alpha.md), [ICIS](../vendors/icis.md), [MSCI Barra](../vendors/msci-barra.md) and [OptionMetrics](../vendors/optionmetrics.md) rest on vendor-site channel lists rather than a listing page. FactSet's Snowflake evidence dates from 2020-05.
- **Snowflake's own marketplace pages returned 403.** The positioning source is a search summary, and listing and provider counts and Snowflake's take rate were not found.
- **Databricks.** FactSet and Moody's are "featured providers" only; datasets are unverified. The `available_via` tags on the LSEG and S&P Capital IQ Pro pages are not yet set to `databricks-marketplace`; the Databricks page flags this for the main session.
- **Bundle contents.** The [S&P Global](../vendors/sp-global.md) page says no cached source shows it reselling other vendors' datasets. Third-party redistribution is unverified for [FactSet](../vendors/factset.md), [Bloomberg](../vendors/bloomberg.md) (beyond S3 Partners), [AlphaSense](../vendors/alphasense.md) (which brokers and news providers) and [LSEG](../vendors/lseg.md) (Platts only in an FAQ).
- **ICE and other channels not in the vocabulary.** ICE Connect and the ICE Data API recur as channels for Platts, ICIS, Kpler, OPIS and S&P Dow Jones Indices. [ICE](../vendors/ice.md) is not a column here, so these routes do not appear in the grid ([Commodities](../categories/commodities-physical-flows.md)). The same applies to AWS Marketplace and Azure Marketplace listings.
- **Pricing.** Seat and enterprise prices for Bloomberg beyond the 2025 secondary figure, and for FactSet, LSEG Workspace, S&P Capital IQ Pro and AlphaSense, are unpublished or unverified. The page therefore cannot price a bundle against its direct components. [Financial Modeling Prep](../vendors/financial-modeling-prep.md) prices come from a third-party transcription (2026-10-28).
- **Pending and unconfirmed deals.** [Octus](../vendors/octus.md) (LSEG, **pending**) and [OptionMetrics](../vendors/optionmetrics.md) (`acquired-pending`) may change distribution. The S&P integration of [MarketAxess CP+](../vendors/marketaxess-cp.md) has no sourced go-live. Historical redistribution in [CDS, loans & ratings](../categories/cds-loans-ratings.md) (Fitch 2013, Moody's 2013 and 2014) was not rechecked.
- **Licence and AI terms.** Redistribution and AI-use terms are `unverified` on most pages, so the "AI readiness" of a bundle versus a direct contract is not compared here.
- **No buy-side adoption evidence by channel.** Neither marketplace page names a hedge fund buyer, and the wiki does not compare how funds actually split spend between bundles and direct contracts.

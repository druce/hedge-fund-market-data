# Taxonomy

**GENERATED from `taxonomy.yaml` by `scripts/gen_taxonomy_md.py` — do not edit by hand.**
Taxonomy version 1, last updated 2026-12-11.

Vendors = listed vendor pages whose primary category this is (0 until pages exist); seed = rows in the 2026-12-11 seed sheet. Guideline: < 20 vendors per category.

| Cluster | Category | Vendors | Seed |
|---|---|---|---|
| prices-trading | [Market Data Terminals & Enterprise Data Platforms](wiki/categories/terminals-platforms.md) (`terminals-platforms`) | 9 | 12 |
| prices-trading | [Developer Market-Data APIs](wiki/categories/developer-apis.md) (`developer-apis`) | 16 | 15 |
| prices-trading | [Real-Time, Tick & Derivatives Data](wiki/categories/realtime-tick-derivatives.md) (`realtime-tick-derivatives`) | 18 | 16 |
| credit-fixed-income | [Fixed Income Pricing & Trade Data](wiki/categories/fixed-income-pricing.md) (`fixed-income-pricing`) | 9 | 9 |
| credit-fixed-income | [CDS, Loans & Ratings Data](wiki/categories/cds-loans-ratings.md) (`cds-loans-ratings`) | 11 | 8 |
| fundamentals-filings | [Fundamentals & Estimates](wiki/categories/fundamentals-estimates.md) (`fundamentals-estimates`) | 12 | 12 |
| fundamentals-filings | [SEC Filings, Ownership & Regulatory Data](wiki/categories/sec-filings-ownership.md) (`sec-filings-ownership`) | 13 | 13 |
| fundamentals-filings | [Private Markets Data](wiki/categories/private-markets-data.md) (`private-markets-data`) | 3 | 0 |
| reference-index-risk | [Reference Data, Corporate Actions & Entities](wiki/categories/reference-data.md) (`reference-data`) | 5 | 5 |
| reference-index-risk | [Index Constituent Licensing](wiki/categories/index-constituents.md) (`index-constituents`) | 7 | 6 |
| reference-index-risk | [Risk & Factor Models](wiki/categories/risk-factor-models.md) (`risk-factor-models`) | 6 | 6 |
| reference-index-risk | [Securities Lending, Short Interest & Fund Flows](wiki/categories/securities-lending-flows.md) (`securities-lending-flows`) | 8 | 8 |
| macro-commodities-weather | [Macro & Economic Data](wiki/categories/macro-economic.md) (`macro-economic`) | 8 | 8 |
| macro-commodities-weather | [Commodity Price Reporting & Physical Flows](wiki/categories/commodities-physical-flows.md) (`commodities-physical-flows`) | 12 | 11 |
| macro-commodities-weather | [Weather Data](wiki/categories/weather.md) (`weather`) | 5 | 5 |
| research-content | [Transcripts & Research Search](wiki/categories/transcripts-research-search.md) (`transcripts-research-search`) | 7 | 7 |
| research-content | [Sell-Side Research Aggregation & Research Management](wiki/categories/sell-side-research.md) (`sell-side-research`) | 10 | 10 |
| research-content | [Expert Networks & Expert-Call Transcripts](wiki/categories/expert-networks.md) (`expert-networks`) | 18 | 18 |
| news-altdata | [News & Sentiment Feeds](wiki/categories/news-sentiment.md) (`news-sentiment`) | 18 | 17 |
| news-altdata | [Alternative Data](wiki/categories/alternative-data.md) (`alternative-data`) | 8 | 6 |
| ai-research-tools | [Research / Q&A / Chat-Over-Docs](wiki/categories/research-qa.md) (`research-qa`) | 29 | 29 |
| ai-research-tools | [Investment-Management Agent Platforms](wiki/categories/agent-platforms.md) (`agent-platforms`) | 13 | 13 |
| ai-research-tools | [Due Diligence & Data-Room Agents](wiki/categories/due-diligence-data-room.md) (`due-diligence-data-room`) | 8 | 8 |
| **Total** | | **253** | **242** |

## Prices & Trading Data (`prices-trading`)

### 1. terminals-platforms

- **Name / CSV label:** Market Data Terminals & Enterprise Data Platforms
- **Definition:** Desktop terminals and enterprise data platforms that bundle prices, fundamentals, news and analytics across asset classes — the aggregators.

### 2. developer-apis

- **Name / CSV label:** Developer Market-Data APIs
- **Definition:** Self-serve REST/websocket APIs for prices and basic fundamentals, priced for developers and small funds.
- **Subcategories:** Multi-asset REST APIs (`multi-asset-rest-apis`) · Broker & FX APIs (`broker-fx-apis`) · Unofficial / scraped sources (`unofficial-scraped`)

### 3. realtime-tick-derivatives

- **Name / CSV label:** Real-Time, Tick & Derivatives Data
- **Definition:** Low-latency feeds, tick and order-book history, and options/derivatives datasets and analytics.
- **Subcategories:** Exchange-direct historical data (`exchange-direct-historical`) · Normalized feeds & tick platforms (`normalized-feeds-tick-platforms`) · Options analytics (`options-analytics`)


## Credit & Fixed Income (`credit-fixed-income`)

### 4. fixed-income-pricing

- **Name / CSV label:** Fixed Income Pricing & Trade Data
- **Definition:** Evaluated bond prices, dealer quotes, and post-trade reporting (TRACE, EMMA) for corporates, munis and structured products.

### 5. cds-loans-ratings

- **Name / CSV label:** CDS, Loans & Ratings Data
- **Definition:** CDS pricing, leveraged-loan pricing and news, credit ratings feeds, distressed/credit intelligence and structured-credit cash-flow models.


## Fundamentals & Filings (`fundamentals-filings`)

### 6. fundamentals-estimates

- **Name / CSV label:** Fundamentals & Estimates
- **Definition:** Standardized and as-reported financials, KPIs, consensus and granular estimates, and academic/backtest-grade history.

### 7. sec-filings-ownership

- **Name / CSV label:** SEC Filings, Ownership & Regulatory Data
- **Definition:** Filings search and APIs, XBRL, 13F/insider ownership, and filing-derived analytics.

### 8. private-markets-data

- **Name / CSV label:** Private Markets Data
- **Definition:** Private-company, deal, fund and investor data — PE, VC and private-credit fundraising, fund performance and benchmarks, LP/GP intelligence, and private-company financials.


## Reference, Index & Risk (`reference-index-risk`)

### 9. reference-data

- **Name / CSV label:** Reference Data, Corporate Actions & Entities
- **Definition:** Security master, identifiers (FIGI, LEI), corporate actions and legal-entity hierarchies.

### 10. index-constituents

- **Name / CSV label:** Index Constituent Licensing
- **Definition:** Index levels, constituents and weights licensed from index providers for benchmarking and product creation.

### 11. risk-factor-models

- **Name / CSV label:** Risk & Factor Models
- **Definition:** Equity and multi-asset factor risk models and the portfolio-risk systems that ship them.

### 12. securities-lending-flows

- **Name / CSV label:** Securities Lending, Short Interest & Fund Flows
- **Definition:** Borrow cost and utilization, short interest, positioning (COT) and fund-flow data.


## Macro, Commodities & Weather (`macro-commodities-weather`)

### 13. macro-economic

- **Name / CSV label:** Macro & Economic Data
- **Definition:** Economic time series, surveys (PMI/ISM), nowcasts and high-frequency price indices.

### 14. commodities-physical-flows

- **Name / CSV label:** Commodity Price Reporting & Physical Flows
- **Definition:** Price-reporting agencies (benchmark assessments), energy/metals research, and cargo/ship-tracking flow data.

### 15. weather

- **Name / CSV label:** Weather Data
- **Definition:** Forecasts, observations and weather-risk analytics used for energy, ag and weather-sensitive trading.


## Research Content & Expert Insight (`research-content`)

### 16. transcripts-research-search

- **Name / CSV label:** Transcripts & Research Search
- **Definition:** Earnings-call and event transcripts, live audio, and search platforms across filings, transcripts and broker research.

### 17. sell-side-research

- **Name / CSV label:** Sell-Side Research Aggregation & Research Management
- **Definition:** Distribution and aggregation of broker research, independent research marketplaces, and research-management (RMS) tools.

### 18. expert-networks

- **Name / CSV label:** Expert Networks & Expert-Call Transcripts
- **Definition:** Brokered calls with industry experts and libraries of expert-call transcripts.
- **Subcategories:** Call-brokering networks (`call-brokering-networks`) · Expert-transcript libraries (`expert-transcript-libraries`)


## News, Sentiment & Alternative Data (`news-altdata`)

### 19. news-sentiment

- **Name / CSV label:** News & Sentiment Feeds
- **Definition:** Machine-readable newswires, event detection, and NLP-derived sentiment signals.
- **Subcategories:** Institutional newswires (`institutional-newswires`) · NLP / sentiment analytics (`nlp-sentiment-analytics`) · Low-cost news APIs (`low-cost-news-apis`)

### 20. alternative-data

- **Name / CSV label:** Alternative Data
- **Definition:** Transaction, web, geolocation and other non-traditional datasets, plus alt-data discovery and analytics platforms.


## AI Research Tools (`ai-research-tools`)

### 21. research-qa

- **Name / CSV label:** Research / Q&A / Chat-Over-Docs
- **Definition:** AI research copilots that answer questions over filings, transcripts, broker research and a fund's own documents, with citations.
- **Subcategories:** Enterprise document-analysis platforms (`enterprise-doc-analysis`) · Public-equity AI analysts (`public-equity-ai-analysts`) · Model- & Excel-integrated research (`model-integrated-research`) · Other (`other`)

### 22. agent-platforms

- **Name / CSV label:** Investment-Management Agent Platforms
- **Definition:** Platforms for building and running multi-step AI agents over investment workflows (monitoring, screening, memo drafting).

### 23. due-diligence-data-room

- **Name / CSV label:** Due Diligence & Data-Room Agents
- **Definition:** AI over deal data rooms and diligence documents, plus the data-room and private-markets workflow platforms they sit on (private-markets data itself is in private-markets-data).

## Parent and aggregator pages

- **Parent pages (not CSV rows):** `bloomberg`, `sp-global`, `lseg`, `ice`, `msci`, `moodys`, `news-corp`, `deutsche-borse`, `relx`, `tmx-group`, `morningstar`
- **Row pages that double as parent:** `factset`, `alphasense`, `bluematrix`, `onetick`, `datasite`, `rogo`
- **Aggregator pages (not CSV rows):** `snowflake-marketplace`, `databricks-marketplace`

## Controlled vocabularies

- **`kind`:** `vendor` · `product` · `parent` · `aggregator`
- **`status`:** `independent` · `public` · `pe-owned` · `acquired` · `acquired-pending` · `subsidiary` · `public-good` · `pivoted` · `stealth` · `defunct` · `unverified`
- **`asset_classes`:** `equities` · `options` · `futures` · `fx` · `rates` · `govt-bonds` · `corporate-bonds` · `munis` · `structured-credit` · `loans` · `cds` · `commodities` · `crypto` · `funds-etfs` · `private-markets` · `multi-asset` · `unverified`
- **`data_types`:** `prices-realtime` · `prices-delayed` · `prices-historical` · `tick-order-book` · `options-analytics` · `evaluated-pricing` · `trade-reporting` · `fundamentals` · `estimates` · `kpis` · `reference-data` · `corporate-actions` · `entity-data` · `index-data` · `risk-factors` · `securities-lending` · `short-interest` · `fund-flows` · `positioning` · `ownership-holdings` · `insider-transactions` · `filings` · `transcripts` · `audio-events` · `broker-research` · `independent-research` · `expert-calls` · `news` · `sentiment` · `event-calendar` · `macro-economic` · `commodity-prices` · `physical-flows` · `weather` · `ratings` · `credit-intelligence` · `alternative-data` · `private-markets-data` · `research-search` · `ai-research` · `unverified`
- **`delivery`:** `api` · `streaming-feed` · `flat-files-sftp` · `cloud-share` · `terminal-desktop` · `excel-add-in` · `mcp-server` · `web-app` · `python-sdk` · `unverified`
- **`latency`:** `real-time` · `delayed` · `intraday` · `eod` · `periodic` · `unverified`
- **`point_in_time`:** `yes` · `no` · `partial` · `unverified`
- **`pricing_model`:** `free` · `freemium` · `per-seat` · `subscription` · `enterprise` · `usage` · `unverified`
- **`direct`:** `true` · `false` · `unverified`
- **`redistribution`:** `display-only` · `non-display` · `derived-data-permitted` · `redistribution-licensed` · `unverified`
- **`ai_use_terms`:** `permitted` · `restricted` · `prohibited` · `negotiated` · `unverified`
- **`available_via`:** `bloomberg` · `factset` · `lseg` · `sp-global` · `alphasense` · `snowflake-marketplace` · `databricks-marketplace` · `crsp-wrds` · `nasdaq-data-link`

---
name: Bloomberg
slug: bloomberg
kind: parent
aka: []
website: "https://www.bloomberg.com"
company: null
parent_page: null
categories: [terminals-platforms, fixed-income-pricing, index-constituents, risk-factor-models, news-sentiment]
subcategory: null
listed: false
status: independent
ownership_note: "Private; Michael Bloomberg owns an estimated 88% (Forbes estimate via Semafor, 2026-07-28; not a filing)."
verify_after: null
founded: 1981
hq: "New York, NY"
funding: bootstrapped
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [prices-realtime, prices-historical, evaluated-pricing, fundamentals, estimates, reference-data, corporate-actions, index-data, risk-factors, short-interest, news, event-calendar, macro-economic, ratings]
delivery: [terminal-desktop, api, streaming-feed, flat-files-sftp, cloud-share, excel-add-in]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [per-seat, enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: "Scale clearly top-tier (~$13-15B revenue, 300k+ Terminal users) but hedge-fund use not documented in cached sources; capped at 3."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Private financial-data, analytics and news company whose Terminal, enterprise data feeds, evaluated pricing, indices and portfolio-risk tools form the broadest single-vendor bundle in front-office market data. Founded in 1981 and headquartered in New York ([ownership & scale](../../raw/sources/2026-12-11-bloomberg-ownership-scale.md)); this page maps what the bundle contains and what can be bought outside it.

- **Ownership:** private. Michael Bloomberg owns an estimated 88%, per a Forbes estimate reported by Semafor on 2026-07-28; a Bloomberg spokesman said he "controls the firm, is the majority shareholder." The source does not say who holds the rest. Merrill Lynch held a stake from the early 1980s and sold its remaining 20% in 2008 for a reported $4.43 billion (Wikipedia, secondary). Bloomberg files nothing public, so all figures are estimates.
- **Scale (secondary, dated):** revenue about $15 billion (Forbes, as of 2026-07; Wikipedia infobox, 2024) versus "above $13 billion" (WSJ, May 2025, via a trade summary). Terminal users: more than 300,000 finance professionals (Semafor, 2026-07), about 350,000 (Bloomberg blog, undated), more than 355,000 (WSJ, 2025); 325,000 subscribers as of 2022 (Wikipedia). These count users, not firms, and the sources disagree.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Bloomberg Terminal](bloomberg-terminal.md) | [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md) | Desktop workstation: data, analytics, news and messaging in one subscription; Bloomberg's own pages list PORT under the Terminal menu. Bloomberg Query Language (BQL) is reachable from Excel, BQuant and a Power BI connector, which need Terminal-linked credentials (Bloomberg Anywhere plus B-Unit). 2025 list price about USD 31,980 per terminal, per a trade summary. | The Terminal is the anchor product and is sold by Bloomberg only. |
| [Bloomberg BVAL](bloomberg-bval.md) | [Fixed Income Pricing & Trade Data](../categories/fixed-income-pricing.md) | Evaluated pricing, listed under the "Pricing Data" family of the enterprise catalog. | Yes, per a search summary of Bloomberg's 2022 SEC comment letter (letter not readable): available on the Terminal or as an enterprise feed, and to Data License subscribers at extra cost priced by number of securities. Newer Bloomberg text reportedly lists SFTP, REST or cloud delivery. Unverified in full. |
| [Bloomberg Indices](bloomberg-indices.md) | [Index Constituent Licensing](../categories/index-constituents.md) | Benchmark indices run by Bloomberg Index Services Limited, which grew from Bloomberg's 2015 agreement to buy Barclays' index business (Wikipedia, secondary). Constituent and licensing terms not sourced here. | unverified |
| [Bloomberg PORT](bloomberg-port.md) | [Risk & Factor Models](../categories/risk-factor-models.md) | Portfolio & Risk Analytics: "unifies positions, risk and performance in one place." PORT Enterprise is the enterprise version; a search summary of a Bloomberg release cites 600+ clients and Snowflake delivery through Data License Plus (Dec 2024). | Not shown to be sold without Terminal or Bloomberg account credentials: Bloomberg's page only offers "Contact Us"; the Microsoft connector needs a PORT Enterprise subscription plus Bloomberg Anywhere and B-Unit. |
| [Bloomberg Event-Driven Feeds](bloomberg-event-driven-feeds.md) | [News & Sentiment Feeds](../categories/news-sentiment.md) | Real-time machine-readable feeds for black-box use: breaking headlines, structured data, news analytics, economic indicators; EcoNext (economic data, Equinix Secaucus), textual news from 151 bureaus plus third-party web and social sources, and a corporate events calendar (EVTS) for 48,000+ companies. | Yes, as an enterprise product bought through a Bloomberg specialist; eligibility and standalone terms not stated. Whether it needs Data License or B-PIPE is unverified. |

### Enterprise data channels

- **Data License:** Bloomberg describes it as a way to "Feed multiple enterprise applications with comprehensive data from Bloomberg." The enterprise catalog lists families: company financials, estimates and pricing (point-in-time), ESG, event-driven feeds, funds, investment research, real-time market data feed, pricing, reference and regulatory data. Delivery is via a hypermedia REST API with standardized machine-readable output, plus Data.Bloomberg.com, a site to "browse, test and acquire datasets from Bloomberg and third-party data providers" ([catalog](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md)). Scope was cited as 50 million securities and 30,000 fields in 2022 ([cloud delivery](../../raw/sources/2026-12-11-bloomberg-cloud-delivery.md)); a search summary of newer Bloomberg releases cites 70 million securities and 40,000 fields (unverified).
- **Per Security and bulk:** the S3 release refers to Data License "Per Security" service, where enterprise customers select specific content ([S3 release](../../raw/sources/2026-12-11-bloomberg-s3-data-license.md)). Bulk datasets were mentioned only in a search summary. Pricing for either is not published in the sources.
- **B-PIPE (real-time feed):** Bloomberg's real-time market data feed; real-time Bloomberg data is available through AWS PrivateLink. Figures of 35 million instruments, 330+ exchanges and 5,000+ contributors are from a search summary only (unverified). NeuGroup reported that a 6.5% price increase from 2025-01-01 also applies to data licenses and B-PIPE.
- **Cloud and warehouse delivery:** Data License content on Google Cloud (announced 2022-10-18: Pub/Sub, BigQuery, Vertex AI, Dataproc); Azure and AWS announcements and a Data License Plus (DL+) Snowflake Native App are known only from headlines and search summaries (text not opened; unverified). No Snowflake Marketplace or Databricks Marketplace listing for Bloomberg data was found, so `available_via` is not asserted for either.

### Third-party content redistributed

Bloomberg's data site offers datasets "from Bloomberg and third-party data providers." The one named example sourced here is **S3 Partners**: on 2025-09-16 S3 announced its short-interest and securities-finance dataset (62,000+ global securities; real-time short interest, financing rates, utilization, crowding analytics; point-in-time and revised feeds) is available through Bloomberg Data License Per Security, and also through the Terminal ({SI<GO>}) and BQL in Excel and BQuant. This confirms the seed item; the source is S3's own release, not Bloomberg's. Other redistributed third-party datasets: unverified.

## Data & coverage

Multi-asset. Data License families (reference, pricing, point-in-time fundamentals and estimates, ESG, funds, regulatory, research, event-driven) plus real-time via B-PIPE. Per-product coverage is on the product pages. Historical depth and point-in-time scope beyond the catalog's "point-in-time" label on financials and estimates: unverified.

## Delivery & access

Terminal desktop; Excel, BQL and BQuant; Power BI connector (Terminal credentials required); Data License via REST API and Data.Bloomberg.com; B-PIPE real-time feed (AWS PrivateLink); Google Cloud delivery for Data License content (2022). Snowflake and other cloud channels: see Products & bundle (unverified beyond headlines). Terminal-linked access means some "API" routes need a Terminal-class entitlement.

## AI readiness

Unverified. No cached source states Bloomberg's AI/LLM licence terms; `ai_use_terms` stays unverified. Data is machine-readable via REST, BQL/SQL and cloud delivery, but that is not a licence to feed it to models.

## Traction

Scale is documented (revenue and 300,000+ users, above), but none of the cached sources documents hedge-fund use specifically. PORT Enterprise "600+ clients" (search summary) is not broken out by buyer type. `hf_traction` stays unverified.

## Position

The reference bundle that other vendors are measured against: terminal, real-time feed, enterprise data, evaluated pricing, indices and risk under one contract. Several components are sold apart from the Terminal (Data License, B-PIPE, BVAL, Event-Driven Feeds), while PORT access appears tied to a Bloomberg account. It also resells third-party content (S3), which makes it an aggregator as well as a primary source; see [Terminals & Platforms](../categories/terminals-platforms.md).

## Flags

- Bloomberg's own pages (bloomberg.com/professional, /company) returned HTTP 403 to the fetcher; several product claims rest on search-result summaries of those pages and are labelled unverified.
- Ownership and revenue are third-party estimates (Forbes, WSJ) and disagree ($13B vs $15B); the 88% stake is an estimate, and Semafor reports some shares moved to Bloomberg Philanthropies (not confirmed from opened text).
- Rating is capped at 3 by the `hf_traction: unverified` rule, though scale would otherwise support 5; curator may want to source buy-side adoption and re-rate.
- Seed item "S3 Partners data on Bloomberg Data License (2025-09)": confirmed by S3's 2025-09-16 release; Bloomberg-side confirmation not obtained.
- DL+ Snowflake Native App, B-PIPE instrument counts and the Data License per-security/bulk split need a readable Bloomberg primary source.

## Sources

- [Ownership, scale, history](../../raw/sources/2026-12-11-bloomberg-ownership-scale.md) (retrieved 2026-12-11)
- [Enterprise catalog, Event-Driven Feeds, PORT](../../raw/sources/2026-12-11-bloomberg-enterprise-catalog.md) (retrieved 2026-12-11)
- [Cloud and delivery channels](../../raw/sources/2026-12-11-bloomberg-cloud-delivery.md) (retrieved 2026-12-11)
- [S3 Partners on Data License](../../raw/sources/2026-12-11-bloomberg-s3-data-license.md) (retrieved 2026-12-11)

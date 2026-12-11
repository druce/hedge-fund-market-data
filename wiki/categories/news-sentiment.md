---
name: News & Sentiment Feeds
slug: news-sentiment
cluster: news-altdata
csv_label: News & Sentiment Feeds
vendor_count: 18
last_verified: 2026-12-11
---

## Definition

Machine-readable newswires, event detection, and NLP-derived sentiment signals.

## Landscape

### Institutional newswires

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Bloomberg Event-Driven Feeds](../vendors/bloomberg-event-driven-feeds.md) | Machine-readable real-time news, news-analytics, economic-data and corporate-event feeds from Bloomberg,… | subsidiary | true | — | 4 |
| [Dow Jones Newswires](../vendors/dow-jones-newswires.md) | Real-time business and financial newswire from Dow Jones, the Dow Jones segment of News Corp | subsidiary | unverified | — | 4 |
| [Factiva](../vendors/factiva.md) | Business-news archive, search and licensed-content service from Dow Jones, a segment of News Corp | subsidiary | true | — | 4 |
| [FactSet StreetAccount](../vendors/factset-streetaccount.md) | Real-time financial news and market-summary service for institutional investors, owned by FactSet | subsidiary | true | — | 4 |
| [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) | Machine-readable newswire feed carrying Reuters news plus third-party newswires, sold by LSEG for algorithmic… | subsidiary | true | [LSEG](../vendors/lseg.md) | 4 |
| [Dataminr](../vendors/dataminr.md) | Real-time event-detection and alerting service that scans public data (social posts, news, images, video,… | independent | true | — | 3 |
| [MT Newswires](../vendors/mt-newswires.md) | Real-time financial newswire of short, original business and market stories, licensed to brokers, terminals,… | independent | true | [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md) | 3 |
| [The Fly](../vendors/the-fly.md) | Real-time equity news service from Theflyonthewall.com Inc. (d/b/a The Fly), covering analyst actions,… | acquired | true | — | 3 |

### NLP / sentiment analytics

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [RavenPack](../vendors/ravenpack.md) | News-analytics and sentiment data vendor that turns news, social, filings and transcripts into structured,… | independent | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md), [CRSP / WRDS](../vendors/crsp-wrds.md) | 4 |
| [Alexandria Technology](../vendors/alexandria-technology.md) | Financial text-analytics vendor that sells sentiment and event data derived from NLP of earnings calls,… | independent | unverified | — | 3 |
| [Amenity Analytics](../vendors/amenity-analytics.md) | NLP service that scores earnings-call transcripts, news, filings and other text for sentiment and "key… | acquired | true | — | 3 |
| [Accern](../vendors/accern.md) | News and sentiment analytics vendor, founded in New York in 2013-2014, that sold sentiment, impact and… | acquired-pending | unverified | — | 2 |
| [Brain](../vendors/brain.md) | Provider of NLP-based news sentiment indicators and machine-learning stock signals, based in Milan, Italy | independent | true | [Bloomberg](../vendors/bloomberg.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 2 |

### Low-cost news APIs

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Benzinga APIs](../vendors/benzinga-apis.md) | Financial news and market-data API suite from Benzinga, a Detroit-based financial media company, covering… | pe-owned | true | — | 3 |
| [Event Registry](../vendors/event-registry.md) | News-analytics API and monitoring platform that aggregates articles from publishers worldwide and tags each… | independent | true | — | 3 |
| [Marketaux](../vendors/marketaux.md) | News API that tags financial articles with entities and sentiment scores, sold by self-serve subscription… | independent | true | — | 2 |
| [NewsAPI.org](../vendors/newsapi-org.md) | Low-cost REST API for searching and retrieving news article metadata and snippets from sources across the web | independent | true | — | 2 |
| [Webz.io](../vendors/webz-io.md) | Web-data API provider that crawls news, blogs, forums, reviews and dark-web sources and returns them as… | independent | true | — | 2 |

### Unassigned

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|

## Aggregator vs direct

As of 2026-12-11, every vendor page in this category records a direct sale, or leaves direct access unverified. Carriage through an aggregator is narrow and uneven.

- **Institutional newswires are sold by their owners and bundled in their owners' platforms.**
  - [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) is sold direct by [LSEG](../vendors/lseg.md). Feeds are streaming, API and bulk files, plus Workspace access. Marketplace availability (Snowflake, Databricks) is unverified.
  - [Bloomberg Event-Driven Feeds](../vendors/bloomberg-event-driven-feeds.md) are bought through a Bloomberg specialist. End-of-day News Analytics packages also go through Bloomberg Data License ([Bloomberg](../vendors/bloomberg.md)). No other aggregator is sourced.
  - [FactSet StreetAccount](../vendors/factset-streetaccount.md) is sold by FactSet direct, with no other aggregator channel confirmed. Its free AWS Data Exchange XML listing is undated and may be legacy.
  - [Dow Jones Newswires](../vendors/dow-jones-newswires.md) sells direct, but delivery and `direct` status are unverified. ICE lists it in its developer catalogue, though the page does not say it is delivered on the ICE Consolidated Feed.
- **Independent wires reach funds mostly through terminals.** [MT Newswires](../vendors/mt-newswires.md) licenses direct and is carried on [Bloomberg](../vendors/bloomberg.md) and [FactSet](../vendors/factset.md). Its page also names ICE Connect, S&P and others. [The Fly](../vendors/the-fly.md) sells direct. A Bloomberg relationship is a TipRanks claim, with no sourced listing. [Benzinga APIs](../vendors/benzinga-apis.md) sells direct, with a free Basic News API on AWS Data Exchange. No Bloomberg, FactSet or LSEG channel was found.
- **NLP and sentiment datasets use marketplaces.** [RavenPack](../vendors/ravenpack.md) is on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) (since 2023-07-24) and on WRDS ([CRSP / WRDS](../vendors/crsp-wrds.md)), an academic channel. [Brain](../vendors/brain.md) lists Bloomberg and Snowflake Marketplace on its own site. [Accern](../vendors/accern.md) shows marketplace integrations only on an unclaimed Datarade profile, so they are not recorded. [Alexandria Technology](../vendors/alexandria-technology.md) shows a possible FactSet feed that could not be opened.
- **Direct-only, with no aggregator found:** [Dataminr](../vendors/dataminr.md) (AWS Marketplace only), [Event Registry](../vendors/event-registry.md), [Marketaux](../vendors/marketaux.md), [NewsAPI.org](../vendors/newsapi-org.md), [Webz.io](../vendors/webz-io.md) and [Amenity Analytics](../vendors/amenity-analytics.md). Amenity's standalone availability after the Symphony rebrand is unverified. No Databricks or Nasdaq Data Link listing was sourced for any vendor.

## How to evaluate

1. **Latency and delivery format.** Real-time feeds differ in what they publish. [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) describes multicast delivery "in milliseconds" with no numeric SLA. [Event Registry](../vendors/event-registry.md) says "minutes after publication". [NewsAPI.org](../vendors/newsapi-org.md) is delayed 24 hours on the free tier. Most pages give no figure, so measure it in a trial.
2. **History and point-in-time integrity for backtesting.** LSEG describes its archive as point-in-time, from 1996 for news and 2003 for analytics. [RavenPack](../vendors/ravenpack.md) lists point-in-time and WRDS history from 2000-01-01. Most other pages leave history and point-in-time unverified. Ask for timestamped, non-revised archives.
3. **Licence scope and redistribution.** [Marketaux](../vendors/marketaux.md) restricts content to personal, non-commercial use unless endorsed. LSEG's standard licences are for programmatic internal use and bar redistribution. [Event Registry](../vendors/event-registry.md) bars resale of raw data. Clear commercial and internal-use rights in writing before production use.
4. **AI and LLM use terms.** Almost every page is `unverified`. The exception is [Event Registry](../vendors/event-registry.md), which permits AI processing provided third parties do not retain data to train their models. Make LLM, RAG and training rights an explicit contract term. Hosted MCP access is evidenced for [Event Registry](../vendors/event-registry.md), LSEG and [MT Newswires](../vendors/mt-newswires.md), though MT's was on a waitlist as of 2026-12-11.
5. **Route to the content and what you pay for it.** Check whether you already hold the content in a platform: [MT Newswires](../vendors/mt-newswires.md) in Bloomberg or FactSet, [FactSet StreetAccount](../vendors/factset-streetaccount.md) in the workstation. Otherwise compare direct enterprise contracts with published ladders: [Marketaux](../vendors/marketaux.md) $29-$199/month, [NewsAPI.org](../vendors/newsapi-org.md) $449-$1,749/month, [Event Registry](../vendors/event-registry.md) $90-$3,000/month. Public ladders suit prototyping, not licensed institutional use.

## Adjacent categories

- [Alternative Data](alternative-data.md)

## Flags

- **Subcategories not applied.** `taxonomy.yaml` defines three subcategories, but every vendor page has `subcategory: null`, so the generated Landscape lists all 17 vendors under "Unassigned". See the assignments below.
- **Size:** 17 vendors, under the <20 guideline.
- **Pending deals:**
  - [Accern](../vendors/accern.md) is `acquired-pending`. Wand AI's acquisition rests on a LinkedIn title and a blog snippet, with no date or terms. Whether the sentiment feed is still sold is unverified.
  - [Dataminr](../vendors/dataminr.md) agreed to acquire ThreatConnect (2025-10-21, $290M). A headline says it closed, but no primary close source was read.
  - [The Fly](../vendors/the-fly.md): TipRanks announced the deal 2023-01-04. The close date is not sourced. Price is reported inconsistently (about $15M vs undisclosed).
- **Conflicting facts:**
  - [Amenity Analytics](../vendors/amenity-analytics.md) funding is $25.6M vs $36M, and the 2022-11-29 acquisition date is from Traders Magazine only.
  - [Accern](../vendors/accern.md) founding year is 2013 vs 2014.
  - [Alexandria Technology](../vendors/alexandria-technology.md) HQ is New York vs Los Angeles.
  - [Marketaux](../vendors/marketaux.md): the free plan is 25 vs 100 requests a day, and HQ is Vancouver vs UK.
  - [Webz.io](../vendors/webz-io.md) HQ and founding year conflict.
- **Ownership not sourced.** [Alexandria Technology](../vendors/alexandria-technology.md), [Brain](../vendors/brain.md), [Event Registry](../vendors/event-registry.md), [Marketaux](../vendors/marketaux.md), [NewsAPI.org](../vendors/newsapi-org.md) and [Webz.io](../vendors/webz-io.md) are `independent` on seed-sheet notes alone. [Benzinga APIs](../vendors/benzinga-apis.md) ownership (Beringer Capital, 2021-10-25) and [MT Newswires](../vendors/mt-newswires.md) ownership (2024 profile) were not re-checked.
- **Ratings evidence gap.** No page names a hedge-fund customer. [Bloomberg Event-Driven Feeds](../vendors/bloomberg-event-driven-feeds.md), [Dow Jones Newswires](../vendors/dow-jones-newswires.md), [FactSet StreetAccount](../vendors/factset-streetaccount.md), [RavenPack](../vendors/ravenpack.md) and [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) are rated 4 on scale. [Bloomberg Event-Driven Feeds](../vendors/bloomberg-event-driven-feeds.md), [Dow Jones Newswires](../vendors/dow-jones-newswires.md), [FactSet StreetAccount](../vendors/factset-streetaccount.md) and [Reuters News via LSEG](../vendors/reuters-news-via-lseg.md) are marked `hf_traction: unverified` or carry no named funds. RavenPack's traction is company-claimed and unnamed. Under the tie-break, `unverified` caps the rating at 3, so these 4s need a curator ruling. [Dataminr](../vendors/dataminr.md)'s traction evidence dates from 2016-17.
- **AI-use terms are unverified for every vendor** except [Event Registry](../vendors/event-registry.md), where AI processing is permitted with conditions. [Webz.io](../vendors/webz-io.md)'s terms page returned 404.
- **Source gaps.** [Bloomberg Event-Driven Feeds](../vendors/bloomberg-event-driven-feeds.md) rests on Hedgeweek because Bloomberg's own release returned 403. Its multicast and XML claims are snippet-only. [Dow Jones Newswires](../vendors/dow-jones-newswires.md) bundles Factiva on one page, so the curator may want a split. Its algo-feed evidence dates from 2007.
- **Possible mis-categorisation.**
  - [Webz.io](../vendors/webz-io.md) reads as a raw web-crawl input, and [alternative-data](alternative-data.md) may fit better.
  - [Dataminr](../vendors/dataminr.md) is event detection with growing security and cyber sales. It is in scope by this category's definition, but alternative-data is a candidate.
  - [Benzinga APIs](../vendors/benzinga-apis.md) also covers fundamentals, estimates and delayed prices. Its page says `developer-apis` is a possible second category.

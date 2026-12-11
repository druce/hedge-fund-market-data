---
name: Alternative Data
slug: alternative-data
cluster: news-altdata
csv_label: Alternative Data
vendor_count: 8
last_verified: 2026-12-11
---

## Definition

Transaction, web, geolocation and other non-traditional datasets, plus alt-data discovery and analytics platforms.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [MSCI ESG Ratings](../vendors/msci-esg-ratings.md) | Issuer-level ESG rating and scores product that rates companies AAA to CCC on industry-specific… | subsidiary | true | — | 4 |
| [YipitData](../vendors/yipitdata.md) | Alternative-data and market-intelligence provider that sells transaction-based consumer and B2B spend… | independent | true | — | 4 |
| [Exabel](../vendors/exabel.md) | Alternative-data discovery, integration and analytics platform that maps third-party datasets to listed… | acquired | true | — | 3 |
| [M Science](../vendors/m-science.md) | Alternative-data research and analytics provider that sells analyst-curated datasets, written research and an… | subsidiary | unverified | — | 3 |
| [Morningstar Sustainalytics](../vendors/morningstar-sustainalytics.md) | ESG ratings, research and data provider covering more than 16,000 companies, owned by Morningstar | subsidiary | true | — | 3 |
| [Neudata](../vendors/neudata.md) | Alternative-data scouting, research and marketplace platform that helps institutional buyers find and… | independent | true | — | 3 |
| [SafeGraph](../vendors/safegraph.md) | Location-intelligence dataset vendor selling points-of-interest (POI) attributes, building footprints,… | independent | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md), [Databricks Marketplace](../vendors/databricks-marketplace.md) | 3 |
| [Thinknum](../vendors/thinknum.md) | Web-scraped alternative-data platform that turns public web content (job listings, store locations, product… | independent | true | — | 3 |

## Aggregator vs direct

As of 2026-12-11, every vendor in this category is sold direct, and the pages show almost no bundling through the big terminal or data-platform aggregators.

- **Direct only, no aggregator route found.** [YipitData](../vendors/yipitdata.md), [M Science](../vendors/m-science.md), [Thinknum](../vendors/thinknum.md), [Neudata](../vendors/neudata.md) and [Exabel](../vendors/exabel.md) list empty `available_via`. The M Science page says "Direct from M Science; no aggregator listing found", and the Thinknum page found no Snowflake or other marketplace listing. Neudata and Exabel are discovery and analytics layers, not primary data sources. The datasets in Exabel come from third-party vendors.
- **Cloud-share delivery is the closest thing to an aggregator.** [SafeGraph](../vendors/safegraph.md) lists [Snowflake Marketplace](../vendors/snowflake-marketplace.md) and [Databricks Marketplace](../vendors/databricks-marketplace.md) in `available_via`. Its own page cautions that the cached sources name Snowflake and Databricks as integrations, not confirmed marketplace listings. [M Science](../vendors/m-science.md) delivers via Snowflake Share, Databricks Delta Sharing, S3 and API under its own contract (2026-06-02 release), which is direct delivery, not a marketplace listing. [Exabel](../vendors/exabel.md) can pull datasets from a customer's own Snowflake warehouse (announced 2022-07-18).
- **No Bloomberg, FactSet, LSEG, S&P, AlphaSense, WRDS or Nasdaq Data Link route is documented** for any vendor here. The one adjacent link is a FactSet logo on SafeGraph's site (2026-12-11), which the SafeGraph page does not treat as a distribution arrangement. Where a fund needs these datasets inside a terminal workflow, the pages do not show that it can.
- **Delivery mix differs.** [YipitData](../vendors/yipitdata.md) sells via a web portal and an MCP server (other channels unverified). [Thinknum](../vendors/thinknum.md) has query, historical, company and upload APIs plus a Python package. [Neudata](../vendors/neudata.md) is a web platform with no API described.

## How to evaluate

1. **Check whether the product is data, insight or discovery.** [SafeGraph](../vendors/safegraph.md) sells a POI reference layer, [YipitData](../vendors/yipitdata.md) and [M Science](../vendors/m-science.md) sell curated analytics and research, [Thinknum](../vendors/thinknum.md) sells web-scraped datasets, and [Neudata](../vendors/neudata.md) and [Exabel](../vendors/exabel.md) help you find and test third-party data. Decide which job you are buying before comparing prices.
2. **Test delivery against your stack.** Ask for API, file or cloud-share delivery, not just a portal. [M Science](../vendors/m-science.md) lists Snowflake Share, Delta Sharing, S3 and API. [SafeGraph](../vendors/safegraph.md) lists API, S3 and cloud share. [Thinknum](../vendors/thinknum.md) documents four APIs and a Python package. [YipitData](../vendors/yipitdata.md) and [Neudata](../vendors/neudata.md) are stated as portal-led, with API or file delivery not found in the cached sources.
3. **Ask for point-in-time history and refresh timing.** Only [M Science](../vendors/m-science.md) states point-in-time as "yes" (periodic latency). [SafeGraph](../vendors/safegraph.md) states monthly updates (Places by the 7th, Spend about two weeks after month end) but point-in-time is unverified. History depth, latency and point-in-time are unverified for [YipitData](../vendors/yipitdata.md), [Thinknum](../vendors/thinknum.md), [Neudata](../vendors/neudata.md) and [Exabel](../vendors/exabel.md). Request a backfill sample before backtesting.
4. **Check licence scope, including AI use.** No page in this category sources redistribution or AI-use terms. Where an MCP server exists ([YipitData](../vendors/yipitdata.md), launched 2026-06-22; [M Science](../vendors/m-science.md), launched 2026-06-02), the pages say access is entitlement-gated or contract-based and that LLM, training and RAG rights on the underlying data are unverified. Treat AI rights as a contract term to negotiate.
5. **Verify buy-side adoption and data-provenance compliance.** Customer evidence is mostly company claims and no page names a hedge fund client (YipitData's page: "No named fund found"; Thinknum names Consumer Edge Research and banks). Ask for references. For location data, [SafeGraph](../vendors/safegraph.md) records past controversies (2020 sale to US agencies, 2022 abortion-clinic data report) that belong in compliance diligence.

## Adjacent categories

- [News & Sentiment Feeds](news-sentiment.md)

## Flags

- **Ratings evidence gaps (2026-12-11):** no vendor in this category has a named hedge-fund customer. [YipitData](../vendors/yipitdata.md) (4) rests on company claims of 650+ customers and one secondary report. [M Science](../vendors/m-science.md), [Neudata](../vendors/neudata.md), [SafeGraph](../vendors/safegraph.md) and [Exabel](../vendors/exabel.md) all say named funds were not found. [Thinknum](../vendors/thinknum.md) names banks and Consumer Edge, with Balyasny only a webinar-speaker affiliation. Its hf_traction is not a stated "unverified", so the 3-cap rule is not triggered, but these gaps are common to all six.
- **Ownership and deals:** [Exabel](../vendors/exabel.md)'s acquisition by BattleFin Group (2024-12-17) is sourced only to Exabel's own blog and About page, with terms undisclosed. [M Science](../vendors/m-science.md)'s 2016 Leucadia purchase from ITG is supported only by secondary snippets, and the close is not confirmed from a primary source. [YipitData](../vendors/yipitdata.md) status stays independent although Carlyle led a 2021 Series E, and control is unsourced. Independent status for [Neudata](../vendors/neudata.md), [SafeGraph](../vendors/safegraph.md) and [Thinknum](../vendors/thinknum.md) rests on the seed sheet plus absence of an acquisition notice. No pending-deal (`acquired-pending`) item in this category.
- **Conflicting figures:** [Exabel](../vendors/exabel.md) dataset counts differ (60+ in 2024-12, 75+ in 2026-07). [M Science](../vendors/m-science.md) company coverage figures vary (200+ / 255 / 259 / 1,400+ / 1,600+). None are reconciled.
- **AI-use terms are unverified for all six vendors.** MCP servers exist at [YipitData](../vendors/yipitdata.md) and [M Science](../vendors/m-science.md); [Neudata](../vendors/neudata.md), [Exabel](../vendors/exabel.md), [SafeGraph](../vendors/safegraph.md) and [Thinknum](../vendors/thinknum.md) have none sourced. Redistribution terms are also unverified everywhere, and `direct` is unverified for [M Science](../vendors/m-science.md) (the page says it sells direct but lists it as unverified).
- **Marketplace status unconfirmed:** [SafeGraph](../vendors/safegraph.md)'s Snowflake and Databricks entries in `available_via` reflect the site's integration list, not a confirmed listing.
- **Possible mis-categorisation:** [Neudata](../vendors/neudata.md) (discovery and scouting hub, "closer to a discovery and research layer than a data vendor") and [Exabel](../vendors/exabel.md) (an analytics platform whose data comes from third parties) are not data vendors. The pages place them here and name no better category in the taxonomy, so no move is proposed.
- **Pricing:** published pricing is absent for most vendors (YipitData, Thinknum, Neudata and M Science unpublished; Exabel's pricing page returned 404). Cost comparison needs quotes.
- **Category size:** 6 vendors, well under the 20-vendor guideline; no subcategories defined.

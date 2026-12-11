---
name: S&P Global
slug: sp-global
kind: parent
aka: []
website: https://www.spglobal.com
company: null
parent_page: null
categories: [terminals-platforms, fixed-income-pricing, cds-loans-ratings, index-constituents, securities-lending-flows, macro-economic, commodities-physical-flows, research-qa, fundamentals-estimates]
subcategory: null
listed: false
status: public
ownership_note: "Listed company, NYSE: SPGI (S&P Global release, 2026-07-01); IHS Markit merger completed 2022-02-28; Mobility division spun off 2026-07-01 as Mobility Global (NYSE: MBGL)"
verify_after: null
founded: unverified
hq: "New York, NY, US"
funding: public
hf_traction: "Group-level: no named hedge funds. S&P Global names hedge fund managers as target users of its Claude/MCP integration (2025-07-15, per product pages); named fund use sits on the product pages"
asset_classes: [multi-asset]
data_types: [unverified]
delivery: [unverified]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 5
rating_note: Listed ($15.3B FY2025 revenue); owns S&P 500/DJIA, Platts, ratings and CapIQ Pro; fund-level use sits on product pages.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---
## What it is

Listed financial-information group whose Market Intelligence, Ratings, Indices and energy (Platts) divisions sell the data, ratings, index and benchmark-price products a front office licenses, as a bundle or product by product. S&P Global trades on the NYSE as SPGI; full-year 2025 revenue was $15.336 billion, up 8% (per a search summary of the 2026-02-10 results release, secondary; [source](../../raw/sources/2026-12-11-sp-global-fy2025-results.md)). Mobility was spun off as Mobility Global (NYSE: MBGL) on 2026-07-01, leaving Ratings, Market Intelligence, S&P Dow Jones Indices and Platts (plus CRISIL, listed on the company site) ([source](../../raw/sources/2026-12-11-sp-global-mobility-separation-and-divisions.md)). The 2022-02-28 merger with IHS Markit (about $140 billion, per the release) brought in the Markit pricing, CDS, loan, securities-finance and PMI lines ([source](../../raw/sources/2026-12-11-sp-global-ihs-markit-merger-close.md)). This page is the parent page: it maps products to categories, not a product itself.

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [S&P Capital IQ Pro](sp-capital-iq-pro.md) | [Market Data Terminals & Enterprise Data Platforms](../categories/terminals-platforms.md) | Desktop front end over financials, estimates, transcripts, news, credit and macro, with ChatIQ and Excel tooling; the 2023 rebuild integrated IHS Markit data, ChartIQ and Kensho; Visible Alpha is an add-on (launched 2025-03-25) | The platform is the main route; delivery to Databricks via Delta Sharing for several datasets (2025-05-28) |
| [S&P Global evaluated bond pricing](sp-global-evaluated-bond-pricing.md) | [Fixed Income Pricing & Trade Data](../categories/fixed-income-pricing.md) | Evaluated prices for corporate, sovereign, agency, muni and securitized bonds (IHS Markit heritage) | Yes (per product page) |
| [S&P Global CDS pricing](sp-global-cds-pricing.md) | [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md) | Markit-origin CDS pricing and liquidity: single names, indices, tranches | Yes (per product page) |
| [S&P Global loan pricing](sp-global-loan-pricing.md) | [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md) | Composite and evaluated leveraged-loan prices from 60+ dealer desks | Yes (per product page) |
| [S&P Global Ratings data](sp-global-ratings-data.md) | [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md) | RatingsXpress issuer and security ratings; Snowflake delivery listed | Yes, via Market Intelligence |
| [S&P Dow Jones Indices](sp-dow-jones-indices.md) | [Index Constituent Licensing](../categories/index-constituents.md) | S&P 500 and DJIA index data and constituents; joint venture, S&P Global 73% / CME Group 27% | Yes, licensed by the JV |
| [S&P Global Securities Finance](sp-global-securities-finance.md) | [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md) | Securities-lending supply, demand, borrow cost and short interest (Markit heritage) | Yes (per product page) |
| [S&P Global PMI](sp-global-pmi.md) | [Macro & Economic Data](../categories/macro-economic.md) | PMI surveys across 40+ countries; carried in CapIQ Pro and by LSEG | Yes (per product page) |
| [S&P Global Platts](sp-global-platts.md) | [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md) | Benchmark price assessments for energy, metals and agriculture; Snowflake and Databricks listings | Yes (per product page) |
| [Visible Alpha](visible-alpha.md) | [Fundamentals & Estimates](../categories/fundamentals-estimates.md) | Bottom-up broker-model consensus; acquisition closed 2024-05-01 | Yes, and as a Capital IQ Pro add-on |
| [Kensho](kensho.md) | [Research Q&A](../categories/research-qa.md) | S&P's AI unit (acquired 2018): LLM-ready API and MCP server over Capital IQ data | Yes, via the S&P Global Marketplace |

Other lines not given pages here: CRISIL (listed on the company site as "An S&P Global Company"; not researched) and Mobility, now a separate company.

Third-party datasets redistributed: unverified. No cached source shows S&P Global reselling other vendors' datasets; PMI is also carried by [LSEG](lseg.md) per the PMI product page.

## Data & coverage

Group-level coverage is the union of the product pages above: fundamentals and estimates, bond, loan and CDS pricing, ratings, securities lending, indices, PMI macro and commodity price assessments. Depth, history and point-in-time status are set product by product; see the pages. Group-level: unverified.

## Delivery & access

Products are delivered through the Capital IQ Pro desktop, Xpressfeed and APIs, and cloud sharing (Snowflake; Databricks Delta Sharing for Capital IQ Pro datasets, 2025-05-28 per the [Databricks listing](../../raw/sources/2026-12-11-databricks-marketplace-sp-global-listing.md)). S&P also runs its own S&P Global Marketplace and an AI Data Portal (per product pages). Terms differ by product; pricing is enterprise-negotiated where stated, and group-level pricing is unverified.

## AI readiness

Per product pages: Kensho sells an LLM-ready API and MCP server over Capital IQ data, and S&P Global announced a Claude/MCP integration for Capital IQ Pro on 2025-07-15, naming hedge fund managers among intended users. Capital IQ Pro has a ChatIQ AI layer (2026-10-06). Licence terms for AI use: unverified at group level.

## Traction

S&P Global is a listed group at $15.3B revenue (FY2025), so scale is established. Named hedge-fund use of its products is mostly unsourced: product pages find no named funds, except hedge funds listed as a customer segment for Securities Finance (company factsheets, 2020 and 2022). Group-level hf_traction: see frontmatter.

## Position

One of the three large conglomerate bundles (with [LSEG](lseg.md) and [Bloomberg](bloomberg.md)), and the owner of several benchmark standards (S&P 500, Platts assessments, S&P ratings). It sells most products both inside Capital IQ Pro and direct, so the practical buyer question is per dataset. See the [category page](../categories/terminals-platforms.md).

## Flags

- Revenue and segment figures come from a search-result summary of the FY2025 release, not the release body; treat as secondary.
- Mobility spin-off completed 2026-07-01 (primary release); product pages that mention "S&P Global Mobility" are out of this bundle.
- With Intelligence acquisition (November 2025) appears only in a search summary; no primary deal release opened, so it is not listed as a product. Unverified.
- CRISIL appears as a division on the company site only; ownership share and products unverified.
- Seed open item "Several S&P Global product URLs unverified": resolved or flagged on the individual product pages, not here.

## Sources

- [FY2025 results](../../raw/sources/2026-12-11-sp-global-fy2025-results.md) (retrieved 2026-12-11)
- [Mobility separation and divisions](../../raw/sources/2026-12-11-sp-global-mobility-separation-and-divisions.md) (retrieved 2026-12-11)
- [IHS Markit merger close](../../raw/sources/2026-12-11-sp-global-ihs-markit-merger-close.md) (retrieved 2026-12-11)
- [Databricks listing](../../raw/sources/2026-12-11-databricks-marketplace-sp-global-listing.md) (retrieved 2026-12-11)

---
name: Risk & Factor Models
slug: risk-factor-models
cluster: reference-index-risk
csv_label: Risk & Factor Models
vendor_count: 6
last_verified: 2026-12-11
---

## Definition

Equity and multi-asset factor risk models and the portfolio-risk systems that ship them.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [MSCI Barra](../vendors/msci-barra.md) | Equity and multi-asset factor risk models, with the analytics around them, for portfolio risk, attribution… | subsidiary | true | [FactSet](../vendors/factset.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 5 |
| [Axioma](../vendors/axioma.md) | Factor risk model and portfolio-construction vendor, sold as the Axioma brand within SimCorp, a Deutsche… | subsidiary | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [BlackRock Aladdin Risk](../vendors/blackrock-aladdin-risk.md) | Portfolio risk and analytics engine within BlackRock's Aladdin investment platform, offered to institutional… | subsidiary | true | — | 4 |
| [Bloomberg PORT](../vendors/bloomberg-port.md) | Portfolio and risk analytics product from Bloomberg that "unifies positions, risk and performance in one… | subsidiary | unverified | — | 4 |
| [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md) | Portfolio performance, attribution and risk analytics suite sold by FactSet, used to analyse and report on… | subsidiary | true | — | 4 |
| [Northfield Information Services](../vendors/northfield-information-services.md) | Independent provider of equity and multi-asset factor risk models and portfolio optimization tools, founded… | independent | unverified | — | 3 |

## Aggregator vs direct

Two kinds of product sit in this category, and they are bought differently (pages dated 2026-12-11).

- **Model vendors, direct plus some resale.** [MSCI Barra](../vendors/msci-barra.md) is sold direct (Barra Portfolio Manager, BarraOne, Models Direct flat files). The same Barra analytics also run inside [FactSet](../vendors/factset.md)'s portfolio analytics, and MSCI cites Snowflake distribution. The page says separate licensing is needed to use multiple Barra and FactSet systems. Whether the Snowflake route is [Snowflake Marketplace](../vendors/snowflake-marketplace.md) specifically is unverified, and the FactSet factsheet is undated. [Axioma](../vendors/axioma.md) is sold as the Axioma Risk platform on SimCorp One or as standalone model licences. Its equity model suite and global fixed income model have been on Snowflake Marketplace since 2025-10-21. [Northfield](../vendors/northfield-information-services.md) is sold direct through its Nexus cloud platform and API, and is embedded in Charles River IMS (2017 release). Other channels such as FactSet appear only in unsourced search snippets.
- **Platform risk modules, mainly bundled with the host.** [BlackRock Aladdin Risk](../vendors/blackrock-aladdin-risk.md) is sold directly by BlackRock inside Aladdin, and the page shows no aggregator resale. [Bloomberg PORT](../vendors/bloomberg-port.md) is reached through the [Bloomberg](../vendors/bloomberg.md) relationship. Since 2024-12-04, PORT Enterprise clients can also receive analytics in Snowflake through Data License Plus. That is client-account delivery, not a Marketplace listing. [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md) is delivered inside FactSet's own application and hosts Barra and other third-party models, so a FactSet shop can add Barra without separate infrastructure.
- **Where the pages show neither.** None of the six pages shows Databricks Marketplace, LSEG, S&P, AlphaSense, WRDS or Nasdaq Data Link as a route. Standalone terms for PORT, and whether Aladdin Risk can be bought as a risk module alone, are unverified. Pricing is unpublished or unverified on every page.

## How to evaluate

1. **Model or platform?** Decide whether you want factor data and models you run yourself, or risk delivered inside an operating platform. [MSCI Barra](../vendors/msci-barra.md) (Models Direct flat files), [Axioma](../vendors/axioma.md) and [Northfield](../vendors/northfield-information-services.md) sell models. [BlackRock Aladdin Risk](../vendors/blackrock-aladdin-risk.md) delivers risk within positions, trading and compliance, which suits firms adopting Aladdin end to end more than a fund wanting only factor data.
2. **Delivery route and what you already run.** A FactSet shop can reach Barra through [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md). A Bloomberg shop can use [Bloomberg PORT](../vendors/bloomberg-port.md), including Snowflake delivery via Data License Plus. A Snowflake-centred team can look at Axioma's Marketplace listing. Check each route against the vendor's own terms: the Barra and FactSet factsheet is undated, and it says multiple-system use needs separate licences.
3. **Asset-class and model coverage.** MSCI cites over 70 equity factor models plus a multi-asset class model. Axioma lists an equity suite (updated daily on Snowflake) and a global fixed income model. Compare these with your book. History depth and point-in-time availability are unverified on all six pages, so ask for them in writing.
4. **Licence terms and AI use.** Redistribution and AI-use terms are unverified for every vendor here. If you plan to feed risk outputs to LLMs or agents, ask for terms in writing. [FactSet](../vendors/factset-portfolio-analytics-risk.md) offers a limited-release Portfolio Analytics MCP (announced 2026-06-26), and [Bloomberg PORT](../vendors/bloomberg-port.md) added AI Portfolio Commentary (2025-09-23). Neither page states licence terms. Third-party model content such as Barra may carry its own terms.
5. **Evidence of hedge-fund use.** No page names a hedge-fund client. Adoption claims are firm-wide or company-stated: Axioma has 380+ managers, PORT has 750+ clients, and Northfield has 200+ clients (a 2017 claim). Ask for hedge-fund references.

## Adjacent categories

- [Reference Data, Corporate Actions & Entities](reference-data.md)
- [Index Constituent Licensing](index-constituents.md)
- [Securities Lending, Short Interest & Fund Flows](securities-lending-flows.md)

## Flags

- **No named hedge-fund customers on any of the six pages.** Ratings of 4 to 5 rest on scale and category standing. [MSCI Barra](../vendors/msci-barra.md) (rated 5) relies on MSCI's own audience claim and firm-wide hedge fund growth figures that are not Barra-specific. Revisit if named-customer sources appear.
- **Company-claimed figures, not independent.** [Bloomberg PORT](../vendors/bloomberg-port.md) client counts conflict by date (600+ on 2024-12-04, 750+ on 2025-09-23). [Axioma](../vendors/axioma.md) 380+ managers dates from 2023-11. [Northfield](../vendors/northfield-information-services.md) 200+ clients dates from 2017.
- **Unconfirmed deal or merger status.** Per the seed sheet, Axioma "merged into SimCorp 2024". The merger was announced 2023-11-07, but no completion date was found ([Axioma](../vendors/axioma.md)).
- **AI-use terms, redistribution and history depth are unverified on all six pages.** The two AI features ([FactSet MCP](../vendors/factset-portfolio-analytics-risk.md), [PORT commentary](../vendors/bloomberg-port.md)) have no stated licence terms. BlackRock's Aladdin Copilot function was not confirmed from a cached source ([BlackRock Aladdin Risk](../vendors/blackrock-aladdin-risk.md)).
- **Stale or secondary sources.** The Barra-on-FactSet factsheet is undated and the 2012 model-vendor article is stale, so the current FactSet channel and third-party lineup need confirming ([MSCI Barra](../vendors/msci-barra.md), [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md)). The FactSet MCP release was read via a mirror. Northfield's FactSet and Alexandria partnerships and Aladdin's 10-K revenue figure appear only in uncached search snippets.
- **Ownership and listing claims from the seed sheet only.** These cover MSCI's NYSE ticker, BlackRock's NYSE listing and Northfield's "Independent" status ([Northfield](../vendors/northfield-information-services.md), whose HQ also differs between sources).
- **Direct-availability gaps.** The `direct` field is unverified for [Bloomberg PORT](../vendors/bloomberg-port.md) and [Northfield](../vendors/northfield-information-services.md). Whether MSCI's Snowflake distribution is the Marketplace is unverified.
- **Possible category fit.** [Bloomberg PORT](../vendors/bloomberg-port.md), [FactSet Portfolio Analytics & Risk](../vendors/factset-portfolio-analytics-risk.md) and [BlackRock Aladdin Risk](../vendors/blackrock-aladdin-risk.md) are portfolio analytics and attribution platforms, not pure model data. They fit the category definition ("portfolio-risk systems that ship them") and no move is needed. A buyer wanting only factor-model data should focus on the MSCI Barra, Axioma and Northfield pages.
- **Category size.** 6 vendors, well under the 20 guideline, and no subcategories are defined.

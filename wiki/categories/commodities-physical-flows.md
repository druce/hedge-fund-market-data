---
name: Commodity Price Reporting & Physical Flows
slug: commodities-physical-flows
cluster: macro-commodities-weather
csv_label: Commodity Price Reporting & Physical Flows
vendor_count: 12
last_verified: 2026-12-11
---

## Definition

Price-reporting agencies (benchmark assessments), energy/metals research, and cargo/ship-tracking flow data.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [S&P Global Platts](../vendors/sp-global-platts.md) | Commodity price-assessment and market-data service from S&P Global's energy division (branded Commodity… | subsidiary | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md), [Databricks Marketplace](../vendors/databricks-marketplace.md) | 5 |
| [Argus Media](../vendors/argus-media.md) | Price reporting agency (PRA) for energy and commodity markets, publishing independent price assessments,… | independent | true | [Bloomberg](../vendors/bloomberg.md), [LSEG](../vendors/lseg.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Energy Aspects](../vendors/energy-aspects.md) | Energy-market research and data service covering oil, gas, LNG, power, coal and carbon, sold by subscription… | independent | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Enverus](../vendors/enverus.md) | Energy data, analytics and workflow software for the oil, gas and power value chain, sold mainly to… | acquired-pending | true | — | 4 |
| [ICIS](../vendors/icis.md) | Commodity price-reporting and market-intelligence service for chemicals, energy and fertilizers, run as a… | subsidiary | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Kpler](../vendors/kpler.md) | Physical commodity-flow intelligence platform tracking cargoes, vessels and terminals across energy, dry… | independent | unverified | — | 4 |
| [OPIS](../vendors/opis.md) | Price-reporting agency and data provider for fuels, petrochemicals and environmental commodities, founded… | subsidiary | true | — | 4 |
| [Fastmarkets](../vendors/fastmarkets.md) | Price reporting agency publishing independent price assessments and indices for metals and mining,… | pe-owned | true | [Bloomberg](../vendors/bloomberg.md), [FactSet](../vendors/factset.md), [LSEG](../vendors/lseg.md) | 3 |
| [Kayrros](../vendors/kayrros.md) | Satellite and geospatial analytics for energy, commodities and listed-company activity, sold by subscription… | acquired | true | — | 3 |
| [Rystad Energy](../vendors/rystad-energy.md) | Energy market-intelligence and asset-level data provider covering oil and gas, power and renewables, supply… | independent | true | — | 3 |
| [Vortexa](../vendors/vortexa.md) | Physical oil, gas and freight flow analytics platform tracking waterborne cargoes, vessels and inventories | independent | true | — | 3 |
| [Wood Mackenzie](../vendors/wood-mackenzie.md) | Commercial intelligence provider for energy, renewables and natural resources, selling research, data and… | pe-owned | unverified | — | 3 |

## Aggregator vs direct

As of 2026-12-11, all 11 vendors in this category can be licensed direct, though two pages leave the point open. [Kpler](../vendors/kpler.md) and [Wood Mackenzie](../vendors/wood-mackenzie.md) have `direct: unverified`. Both are sold by demo request with no published pricing. Aggregator routes are uneven.

- **Price-reporting agencies reach funds through terminals and ICE.** [Argus Media](../vendors/argus-media.md) lists [Bloomberg](../vendors/bloomberg.md) and [LSEG](../vendors/lseg.md) as channel partners, and LSEG states it carries Argus energy and fertiliser assessments. [Fastmarkets](../vendors/fastmarkets.md) lists [Bloomberg](../vendors/bloomberg.md) (metals and mining, forest products), [LSEG](../vendors/lseg.md) Workspace and [FactSet](../vendors/factset.md) Workstation (metals and mining, forest products) on its partners page. [ICIS](../vendors/icis.md) reportedly appears on LSEG, but the page could not be read, so it is not recorded as `available_via`. [OPIS](../vendors/opis.md) has no terminal listing recorded.
- **Cloud marketplaces carry some of the data.** [S&P Global Platts](../vendors/sp-global-platts.md) is on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) and [Databricks Marketplace](../vendors/databricks-marketplace.md). [Energy Aspects](../vendors/energy-aspects.md) launched Cargo Tracking datasets on Snowflake on 2026-02-19. [ICIS](../vendors/icis.md) lists Snowflake on its Data as a Service page, but that listing was not opened. [Argus Media](../vendors/argus-media.md)'s Snowflake listing is also unconfirmed.
- **ICE is a recurring channel that the vocabulary does not capture.** The pages for [S&P Global Platts](../vendors/sp-global-platts.md), [ICIS](../vendors/icis.md), [Kpler](../vendors/kpler.md) and [OPIS](../vendors/opis.md) record ICE distribution through ICE Connect or the ICE Data API. ICE is not an `available_via` value, so these routes do not show in the Via column.
- **Neither route is shown for several vendors.** [Enverus](../vendors/enverus.md), [Rystad Energy](../vendors/rystad-energy.md), [Vortexa](../vendors/vortexa.md) and [Wood Mackenzie](../vendors/wood-mackenzie.md) have empty `available_via`. A fund buys direct. [Kpler](../vendors/kpler.md) also has none confirmed. Its Snowflake data share is listed on its own pages, but the Marketplace listing could not be opened.
- No WRDS or Nasdaq Data Link route was found for any vendor in this category.

## How to evaluate

1. **Benchmark versus flow versus fundamentals.** The category mixes three products: assessed prices ([S&P Global Platts](../vendors/sp-global-platts.md), [Argus Media](../vendors/argus-media.md), [OPIS](../vendors/opis.md), [Fastmarkets](../vendors/fastmarkets.md), [ICIS](../vendors/icis.md)), cargo and vessel tracking ([Kpler](../vendors/kpler.md), [Vortexa](../vendors/vortexa.md)), and asset-level research ([Rystad Energy](../vendors/rystad-energy.md), [Wood Mackenzie](../vendors/wood-mackenzie.md), [Enverus](../vendors/enverus.md), [Energy Aspects](../vendors/energy-aspects.md)). Pick by the commodity and question you trade, not by vendor size. [Fastmarkets](../vendors/fastmarkets.md) is strongest in metals and forest products, and [OPIS](../vendors/opis.md) in US refined products and NGL.
2. **Delivery route and entitlement.** Check whether you can take the data in a warehouse, through an API or on a terminal, and whether a second contract is needed. Cloud shares ([S&P Global Platts](../vendors/sp-global-platts.md) on Snowflake and Databricks; [Energy Aspects](../vendors/energy-aspects.md) cargo data on Snowflake) reduce ingestion work. [Fastmarkets](../vendors/fastmarkets.md) and [Argus Media](../vendors/argus-media.md) are also on terminals. Pricing is unpublished or by quotation on nearly every page.
3. **History and latency.** Pages give few firm figures. [S&P Global Platts](../vendors/sp-global-platts.md) shows daily history from February 1970 on the ICE catalogue. [Kpler](../vendors/kpler.md) shows ICE history since 2018, but its own site is inconsistent (15+ vs 10+ years). [OPIS](../vendors/opis.md) Rack API benchmarks run from 2016. Point-in-time status is unverified on the pages read. Request revision and backfill policies before backtesting.
4. **AI and licence terms.** Only [Energy Aspects](../vendors/energy-aspects.md) states them: MCP and Content API (RAG) are included, and model training needs a separate Training Licence. [Argus Media](../vendors/argus-media.md) says AI Ready Data is subject to its licences and may need extra subscriptions. [Kpler](../vendors/kpler.md), [Vortexa](../vendors/vortexa.md) and [Rystad Energy](../vendors/rystad-energy.md) offer MCP access without published licence terms. Treat LLM use as a negotiation point.
5. **Evidence of buy-side use.** Most pages cite no named hedge-fund customer. [Vortexa](../vendors/vortexa.md) and [Energy Aspects](../vendors/energy-aspects.md) claim hedge-fund clients without naming them. [Enverus](../vendors/enverus.md), [Rystad Energy](../vendors/rystad-energy.md) and [Wood Mackenzie](../vendors/wood-mackenzie.md) are mainly operator or corporate tools. Ask for fund references and a trial.

## Adjacent categories

- [Macro & Economic Data](macro-economic.md)
- [Weather Data](weather.md)

## Flags

- **Pending deal:** [Enverus](../vendors/enverus.md). Blackstone agreed to acquire it (announced 2025-08-06). No closing was found as of 2026-12-11, so status stays `acquired-pending` with `verify_after` 2027-01-31. Primary release pages returned 403.
- **Pending minority investment:** [Rystad Energy](../vendors/rystad-energy.md). A Marlin Equity Partners minority investment was agreed on 2026-10-05, and completion is unconfirmed (re-check by 2027-03-01).
- **Ownership not fully closed out:** [Argus Media](../vendors/argus-media.md). Hg's exit is inferred from 2026-01-27 boilerplate, with no completion notice cached, and secondary reports differ on who holds the majority. [ICIS](../vendors/icis.md)'s parent mapping to RELX rests on a 2020 release, and a recent RELX document placing it in a segment was not obtained. The 2025 20-F text contained no "ICIS" string.
- **Conflicting figures:** [Kpler](../vendors/kpler.md) history depth (15+ vs 10+ years). [Rystad Energy](../vendors/rystad-energy.md) customers (500+ vs 700+). [Vortexa](../vendors/vortexa.md) employees (120+ vs 160+). [Energy Aspects](../vendors/energy-aspects.md) MMSA acquisition date (company page 2025, Risk.net 2024). None are reconciled.
- **Ratings evidence gap:** every vendor except [Energy Aspects](../vendors/energy-aspects.md) and [Vortexa](../vendors/vortexa.md) has `hf_traction: unverified`, and those two rest on unnamed company claims. [S&P Global Platts](../vendors/sp-global-platts.md) is rated 5 on scale and benchmark status although its page says hedge-fund use is not directly sourced. Under the CLAUDE.md tie-break, an unverified `hf_traction` caps the rating at 3, so the 5 for [S&P Global Platts](../vendors/sp-global-platts.md) and the 4s for [Argus Media](../vendors/argus-media.md), [Enverus](../vendors/enverus.md), [ICIS](../vendors/icis.md), [Kpler](../vendors/kpler.md) and [OPIS](../vendors/opis.md) need curator review. The register already records the tier reasoning on each page.
- **AI-use terms:** unverified for 8 of 11 vendors. [Energy Aspects](../vendors/energy-aspects.md) (permitted, with a separate Training Licence for training) and [Argus Media](../vendors/argus-media.md) (negotiated) are the exceptions, and [Vortexa](../vendors/vortexa.md) is unverified. [S&P Global Platts](../vendors/sp-global-platts.md) is unconfirmed on whether Platts prices sit inside the S&P MCP server.
- **Unconfirmed listings:** [Argus Media](../vendors/argus-media.md), [ICIS](../vendors/icis.md) and [Kpler](../vendors/kpler.md) Snowflake Marketplace listings were not opened. Delivery methods for [S&P Global Platts](../vendors/sp-global-platts.md) (API, FTP, AWS Data Exchange, Delta Sharing) come from a search snippet only. ICE is not in the `available_via` vocabulary, and four pages note ICE distribution. The curator may wish to add it.
- **Mis-categorisation candidates:** [Enverus](../vendors/enverus.md), [Wood Mackenzie](../vendors/wood-mackenzie.md) and [Rystad Energy](../vendors/rystad-energy.md) are operator-centric energy intelligence tools and fit the "price reporting and flows" definition loosely. No better category is evident, and the category Definition already covers energy and metals research.
- **Open register question:** Kayrros was acquired by [Energy Aspects](../vendors/energy-aspects.md) (closed 2026-05-21 per company release) and has no page. The curator is to decide whether it needs a register row.
- **Category size:** 11 vendors, under the guideline of 20. No subcategories are defined or needed.

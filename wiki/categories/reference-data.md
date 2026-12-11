---
name: Reference Data, Corporate Actions & Entities
slug: reference-data
cluster: reference-index-risk
csv_label: Reference Data, Corporate Actions & Entities
vendor_count: 5
last_verified: 2026-12-11
---

## Definition

Security master, identifiers (FIGI, LEI), corporate actions and legal-entity hierarchies.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [GLEIF](../vendors/gleif.md) | Non-profit operator of the Global LEI System: a free, open directory of Legal Entity Identifiers (LEIs) and… | public-good | true | — | 4 |
| [Moody's Orbis](../vendors/moodys-orbis.md) | Global company and ownership database covering private and listed entities, sold by Moody's and originating… | subsidiary | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [OpenFIGI](../vendors/openfigi.md) | Free open-standard instrument identifier registry and mapping service for the Financial Instrument Global… | subsidiary | true | — | 4 |
| [SIX Financial Information](../vendors/six-financial-information.md) | Reference-data, market-data and regulatory-data provider, the financial information business of Swiss… | subsidiary | true | — | 4 |
| [Exchange Data International](../vendors/exchange-data-international.md) | Securities reference data, corporate actions and end-of-day pricing provider based in London, selling… | unverified | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 3 |

## Aggregator vs direct

As of 2026-12-11, all five vendors on the pages can be licensed direct. Bundling is thinner than in the pricing categories.

- **Free public identifier sources.** [GLEIF](../vendors/gleif.md) is a free, CC0 directory of LEIs with a REST API and daily files. [OpenFIGI](../vendors/openfigi.md) is a free FIGI mapping API; a free key raises rate limits. Neither page claims an aggregator channel. The OpenFIGI page notes that Bloomberg's Terminal and [Data License](../vendors/bloomberg.md) carry FIGI fields, but marks this as not sourced. GLEIF says commercial vendors repackage LEI data in their own reference products, but which ones and how is unverified.
- **Commercial entity and reference data, sold direct.** [Moody's Orbis](../vendors/moodys-orbis.md) is sold by Moody's (demo request, pricing not disclosed). It is also shared into a customer's account through [Snowflake Marketplace](../vendors/snowflake-marketplace.md). That page does not tie Orbis to named Marketplace datasets. [SIX Financial Information](../vendors/six-financial-information.md) is sold direct by feed, API and bulk file. Its Snowflake delivery is SIX's own listing, not the wiki's Marketplace aggregator, so no aggregator route is recorded.
- **Snowflake is the only aggregator channel sourced.** [Exchange Data International](../vendors/exchange-data-international.md) is listed there with 21 products (FinanceFeeds, 2025-01-29). No Bloomberg, FactSet or LSEG route is sourced for any vendor here. The same goes for WRDS, Nasdaq Data Link, AlphaSense and Databricks Marketplace.
- **Neither route shown.** None of the pages shows how a fund would get cleaned LEI data through a terminal vendor, or FIGI-keyed data outside Bloomberg. Treat those as questions for the vendor.

## How to evaluate

1. **Identifier coverage and crosswalks.** Test on your own holdings and counterparty list. [OpenFIGI](../vendors/openfigi.md) maps third-party identifiers to FIGI, and [GLEIF](../vendors/gleif.md) exposes mapped BIC and ISIN, though whether this covers all securities is unverified. [SIX](../vendors/six-financial-information.md) cross-references ISIN, VALOR, CUSIP and SEDOL.
2. **Entity hierarchy and ownership depth.** GLEIF Level 2 gives accounting-consolidation parents only. [Moody's Orbis](../vendors/moodys-orbis.md) adds corporate hierarchies and beneficial owners across private companies (650M+ entities per Moody's). Counts conflict between Moody's pages, so test on your names.
3. **Corporate actions and point-in-time history.** Check whether history is reconstructable. [Exchange Data International](../vendors/exchange-data-international.md) rates `partial`, with a point-in-time field in its Security Reference File and no wider guarantee stated. Point-in-time and history depth are unverified for SIX, Orbis, OpenFIGI and GLEIF.
4. **Delivery and rate limits.** Free sources are rate-limited (OpenFIGI: 25 mapping requests a minute without a key, 250 with one). GLEIF API limits are unverified. SIX reference data is delivered at 15-minute intervals. EDI offers SFTP, API and Snowflake.
5. **Licence and AI use.** GLEIF data is CC0, but its terms bar training AI/ML on chatbot outputs without permission and set CHF 100,000 liquidated damages for access outside the official service. For every other vendor, redistribution and AI terms are unverified, so ask for them before buying.

## Adjacent categories

- [Index Constituent Licensing](index-constituents.md)
- [Risk & Factor Models](risk-factor-models.md)
- [Securities Lending, Short Interest & Fund Flows](securities-lending-flows.md)

## Flags

- **AI-use terms** are unverified for [OpenFIGI](../vendors/openfigi.md), [Moody's Orbis](../vendors/moodys-orbis.md), [SIX](../vendors/six-financial-information.md) and [EDI](../vendors/exchange-data-international.md). [GLEIF](../vendors/gleif.md) is the only page with sourced terms (CC0 data, chatbot-output restriction).
- **Buy-side evidence gap (2026-12-11):** `hf_traction` is unverified for GLEIF, Orbis, OpenFIGI and SIX, yet all four are rated 4 on scale or source-of-record status. EDI holds at 3, with only a Code Willing partnership aimed at hedge funds and no named fund. Under the rating rules an unverified `hf_traction` caps the rating at 3, so these four ratings need a curator ruling or evidence.
- **Ownership unresolved:** [EDI](../vendors/exchange-data-international.md) has `status: unverified`. The seed sheet says "Independent". A CB Insights snippet says it was acquired by Information Publishing in 1995. Neither was checked against Companies House.
- **Status mismatch:** [OpenFIGI](../vendors/openfigi.md) is marked `subsidiary` as a closest fit, though Bloomberg is Registration Authority and the standard is held by OMG. The page says the curator may prefer `public-good`.
- **Conflicting figures:** Orbis entity counts (650M+ vs 630M); SIX instrument counts (36M vs over 30M) and owner counts (about 120 per SIX vs 125 or 140 elsewhere); FIGI counts (300M+ vs 1.4B).
- **Licence nuance:** a secondary source says OMG copyrights the FIGI structure while also calling it unrestricted. The OpenFIGI API Terms of Service were not read.
- **Possible mis-categorisation:** SIX's pages describe pricing, real-time feeds, indices and regulatory and ESG data, so it also fits [Real-time, Tick & Derivatives Data](../categories/realtime-tick-derivatives.md) as a secondary category. Orbis also carries fundamentals, ratings and credit intelligence, which would fit [CDS, Loans & Ratings Data](../categories/cds-loans-ratings.md). Neither page proposes a move. Both stay here as primary.
- **Category size:** 5 vendors, well under the 20-vendor guideline. No subcategories are defined.

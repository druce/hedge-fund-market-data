---
name: Fitch Solutions ratings data
slug: fitch-solutions-ratings-data
kind: vendor
aka: []
website: https://www.fitchsolutions.com/
company: "Fitch Group"
parent_page: null
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Fitch Solutions is a unit of Fitch Group, which is owned by Hearst (per Fitch Group press release boilerplate, 2026-04-30)."
verify_after: null
founded: unverified
hq: "Fitch Group: dual headquarters London and New York (2026-04-30 release)"
funding: unverified
hf_traction: unverified
asset_classes: [corporate-bonds, munis, structured-credit, govt-bonds]
data_types: [ratings, entity-data, fundamentals]
delivery: [mcp-server]
history_depth: "unverified (Nexus MCP lists current and historical ratings; depth not stated)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: "negotiated: Fitch Nexus MCP is available to clients with existing Fitch Solutions entitlements (2026-04); licence terms not published"
available_via: [factset]
direct: "true"
rating: 4
rating_note: Major global rating agency's licensable ratings feed; wide cross-sector coverage and MCP launch, but named hedge-fund users not found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Licensed credit-ratings dataset from Fitch Ratings, sold by Fitch Solutions, the data and analytics arm of Fitch Group, covering issuers and instruments across sovereigns, public finance, corporates, financial institutions and structured finance.

## Data & coverage

Company-claimed coverage from the vendor brochure (data as of May 2025): 6,400+ structured finance transactions, 2,850+ public finance entities, 3,400+ corporates, ~5,300+ financial institutions and 120 sovereigns. It also advertises "XGS" ex-government-support bank ratings built for the revised Basel III standardized approach, and claims Fitch plus one other agency rate +$8 trillion of bonds issued since 2010, covering 39% of the Bloomberg Global Aggregate by issuance volume (as of June 2025). These are company figures, not independently checked. See [brochure](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-ratings-brochure.md).

Through the Nexus connector, Fitch lists current and historical ratings, outlooks and watch-status changes, plus fundamentals, forecasts and rating factors. History depth and point-in-time handling are not stated in cached sources: `unverified`.

## Delivery & access

- Direct: sold by Fitch Solutions; the brochure gives no delivery or pricing terms. Fitch Solutions also advertises an MCP connector (below).
- Via FactSet: WatersTechnology reported on 2013-06-17 that FactSet integrated Fitch Solutions credit ratings data for workstation users. Current availability not rechecked. See [brochure and FactSet note](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-ratings-brochure.md).
- Other channels (S&P Capital IQ Xpressfeed, LSEG, an integrated Fitch data feed) appear in search-result titles but were not opened at source; treated as leads, not claims.
- Pricing, API specs, file formats and redistribution terms: `unverified`.

## AI readiness

Fitch Solutions launched Fitch Nexus, an MCP connector, reported 2026-04-29: clients connect internal AI tools and LLMs to Fitch Ratings research, ratings data, fundamentals and rating factors through one governed interface. CreditSights was "available soon" and BMI and Sustainable Fitch "in the coming months" at launch. A Claude connector directory listing (fetched 2026-12-11) shows an Anthropic-verified Fitch Solutions connector, 18 tools (8 Fitch Ratings, 10 CreditSights), sign-in required, added June 2026. Access depends on existing entitlements; pricing and licensing are not disclosed. A third-party listing claims Fitch's general terms prohibit inputting Fitch data into AI platforms; this was not verified (see Flags). Source: [Nexus MCP](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-nexus-mcp.md).

## Traction

No named hedge-fund or asset-manager customers found in cached sources (`hf_traction: unverified`). The ratings are a standard input to institutional credit work (the brochure pitches median-of-three composite ratings for eligibility rules), and the data is distributed by FactSet (2013), but that shows channel presence, not hedge-fund use.

## Position

One of the three major global rating agencies' data arms, alongside [Moody's ratings data](moodys-ratings-data.md) and [S&P ratings data](sp-global-ratings-data.md). Ratings are a source of record for credit work, which carries the rating, while buy-side adoption evidence is thin in cached sources. Fitch Group's agreement to buy Trepp (below) would add CRE and structured-finance data to Fitch Solutions. Category: [CDS, Loans & Ratings](../categories/cds-loans-ratings.md).

## Flags

- **[Trepp](trepp.md) (open):** Fitch Group announced on 2026-04-30 a definitive agreement to acquire Trepp from Rothermere Continuation Holdings (DMGT's parent), to become a wholly owned subsidiary of Fitch Solutions; about USD 1 billion in cash per Baker McKenzie (terms undisclosed by parties); close expected Q2 2026 subject to HSR clearance. Searches on 2026-12-11 found no closing announcement. Treat as agreed, not closed. See [deal source](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-trepp-deal.md).
- Seed note "Subsidiary of Fitch Group (Hearst, private)" is confirmed by the same source (Fitch Group "is owned by Hearst").
- AI licence tension: unverified third-party claim that Fitch terms of use bar inputting data into AI platforms, versus the Nexus connector; check Fitch's terms.
- Product naming: the brochure and connector refer to "Fitch Credit Ratings Data" / "rdr" tools; no separate page for Fitch Connect, CreditSights or BMI exists in the register.

## Sources

- [Trepp deal and Fitch Group ownership](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-trepp-deal.md) (retrieved 2026-12-11)
- [Credit Ratings Data brochure and FactSet 2013](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-ratings-brochure.md) (retrieved 2026-12-11)
- [Fitch Nexus MCP](../../raw/sources/2026-12-11-fitch-solutions-ratings-data-nexus-mcp.md) (retrieved 2026-12-11)

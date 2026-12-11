---
name: MSCI Barra
slug: msci-barra
kind: product
aka: []
website: https://www.msci.com/our-solutions/analytics
company: MSCI
parent_page: msci
categories: [risk-factor-models]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of MSCI Inc. (SEC CIK 0001408198); NYSE listing per the seed sheet, ticker not in cached sources (2026-12-11)"
verify_after: null
founded: "1975 (first Barra multi-factor risk models, per MSCI brochure)"
hq: unverified
funding: unverified
hf_traction: "MSCI names hedge funds as an audience for the factor models (MSCI page, 2026-12-11); no named funds; MSCI reported 13% hedge fund subscription run-rate growth in Q4 2025 (call summary, firm-wide, not Barra-specific)"
asset_classes: [equities, multi-asset]
data_types: [risk-factors]
delivery: [terminal-desktop, flat-files-sftp, cloud-share]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [factset, snowflake-marketplace]
direct: "true"
rating: 5
rating_note: "Category-standard equity factor risk models since 1975; sold direct and via FactSet; hedge funds named as audience, no named funds."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Equity and multi-asset factor risk models, with the analytics around them, for portfolio risk, attribution and optimization. MSCI traces the Barra models to 1975 and now sells them as over 70 equity factor models plus a multi-asset class model. Buyers are portfolio managers, hedge funds, asset owners, banks and market makers.

## Data & coverage

- Equity factor models: "over 70 equity factor models across more than 90,000 securities, 49 industries and over 85 countries" (MSCI, footnote as of March 2025). Global, regional and single-country models; recent factors include crowding, machine learning and sustainability ([models](../../raw/sources/2026-12-11-msci-barra-factor-models.md)).
- Multi-asset class (MAC) factor model with a tiered structure of "3,500+ factors", a MAC performance attribution model and a private infrastructure modeling service (same source).
- A Barra Hedge Fund Model (alternative risk factors built from hedge fund databases) is known only from a search excerpt: unverified ([excerpt](../../raw/sources/2026-12-11-msci-barra-hedge-fund-model.md)).
- History depth, point-in-time availability and update frequency of model data: unverified.

## Delivery & access

MSCI lists these routes: Barra Portfolio Manager, BarraOne, Models Direct flat files, third-party suppliers and Snowflake distribution ([brochure](../../raw/sources/2026-12-11-msci-barra-factor-models.md)). Barra analytics are also integrated into [FactSet](factset.md)'s portfolio analytics (risk, attribution, Barra Open Optimizer); the factsheet is undated and says separate licensing is required to use multiple Barra and FactSet systems ([factsheet](../../raw/sources/2026-12-11-msci-barra-factset-factsheet.md)). Snowflake distribution is cited by MSCI; whether it is through [Snowflake Marketplace](snowflake-marketplace.md) specifically is unverified. Pricing: not published; enterprise assumed only in the sense of no public price list (unverified).

## AI readiness

No MCP server or LLM licence terms found in cached sources. Delivery by flat files and Snowflake suits programmatic use. Barra Optimizer documentation mentions a C++/Java/COM API (search excerpt only). AI-use terms: unverified.

## Traction

MSCI names hedge funds among the audiences for the models (hedge funds "isolate and enhance alpha signals, reduce unintended exposures"). No named hedge-fund customers were found. Firm-wide, a Q4 2025 call summary cites 13% hedge fund subscription run-rate growth ([MSCI FY2025 results](../../raw/sources/2026-12-11-msci-indexes-fy2025-results.md)); that is not Barra-specific.

## Position

Long-standing reference vendor for equity factor risk models, alongside peers in [Risk & Factor Models](../categories/risk-factor-models.md). Buy direct for the full model set (Models Direct, BarraOne, Portfolio Manager); the [FactSet](factset.md) route suits shops already running FactSet portfolio analytics. Parent: [MSCI](msci.md).

## Flags

- Rated 5 on category-standard status and 50-year lineage; buy-side adoption is by MSCI's own audience claim only, no named funds found (hf_traction otherwise unverified). Revisit if a named-customer source appears.
- Ownership: company and parent page rest on the MSCI source files; the NYSE ticker comes from the seed sheet ("Product of MSCI (NYSE: MSCI)") and is not in a cached source.
- FactSet factsheet is undated (references 2009 material); confirm the FactSet channel is current.
- Barra Hedge Fund Model: search excerpt only.

## Sources

- [Barra factor models, brochure and MAC page](../../raw/sources/2026-12-11-msci-barra-factor-models.md) (retrieved 2026-12-11)
- [Barra analytics on FactSet factsheet](../../raw/sources/2026-12-11-msci-barra-factset-factsheet.md) (retrieved 2026-12-11)
- [Barra Hedge Fund Model excerpt](../../raw/sources/2026-12-11-msci-barra-hedge-fund-model.md) (retrieved 2026-12-11)
- [MSCI FY2025 results](../../raw/sources/2026-12-11-msci-indexes-fy2025-results.md) (retrieved 2026-12-11)

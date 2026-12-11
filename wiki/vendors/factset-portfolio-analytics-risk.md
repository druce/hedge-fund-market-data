---
name: FactSet Portfolio Analytics & Risk
slug: factset-portfolio-analytics-risk
kind: product
aka: []
website: https://www.factset.com/
company: FactSet
parent_page: factset
categories: [risk-factor-models]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Product of FactSet (NYSE: FDS); FactSet 10-K and 2026-06-26 release describe portfolio analytics as a FactSet offering"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "No named hedge-fund users found. FactSet FY2025 10-K lists hedge fund professionals within its Institutional Buyside firm type (as of 2025-08-31); not product-specific"
asset_classes: [equities, multi-asset]
data_types: [risk-factors]
delivery: [mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Part of FactSet (S&P 500, ~9,000 clients); hosts Barra and other risk models; no named hedge-fund users found, so not tier 5
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Portfolio performance, attribution and risk analytics suite sold by [FactSet](factset.md), used to analyse and report on portfolios, including factor-model risk. FactSet's FY2025 10-K lists "portfolio analytics" as one of three product lines and describes middle-office performance, attribution, reporting and risk workflows for institutional buy-side firms ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)). It is a risk and analytics application, not a standalone data feed.

## Data & coverage

- Risk models: MSCI's factsheet says Barra equity risk models (single-country, global including the Barra Integrated Model, regional), the Barra Open Optimizer and attribution run inside FactSet's portfolio analytics suite. Outputs include tracking error, common vs stock-specific risk decomposition, active exposures, contributions to risk, daily factor attribution, and ETF look-through ([MSCI factsheet](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-barra-on-factset.md), undated). See [MSCI Barra](msci-barra.md) for the model owner's page.
- A 2012 FactSet article named five third-party risk-model vendors on the platform (R-Squared, Northfield, SunGard APT, Axioma, MSCI-Barra); the current lineup is unverified ([source](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-model-vendors.md)). A FactSet proprietary multi-asset-class risk model is reported only in a search summary: unverified.
- Point-in-time status, history depth, latency: unverified.

## Delivery & access

- Delivered within FactSet's integrated portfolio management application; Barra use requires licensing from both Barra and FactSet where multiple systems are used ("Separate licensing is required to use multiple systems from Barra and FactSet").
- Portfolio Analytics MCP: limited release announced 2026-06-26; detail on FactSet's Marketplace catalog; no pricing, eligibility or GA date stated ([release mirror](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-mcp-release.md)).
- Pricing, API and Excel access for this product: unverified (the parent states revenue is subscription-based).

## AI readiness

The 2026-06-26 release says the Portfolio Analytics MCP delivers "pre-calculated, approved analytics" through a semantic and metadata layer, with results delivered inside clients' private LLM environments, and supports developers building proprietary agents. Licence terms for LLM use, training or RAG: not stated; `ai_use_terms: unverified`. Third-party model content (for example Barra) may carry separate terms: unverified.

## Traction

No named hedge-fund or asset-manager users of this product were found. FactSet reports about 9,000 clients and over 237,000 users (as of 2025-08-31) and lists hedge funds among its buy-side clients ([10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md)); this is parent-level, not product-level.

## Position

Competes with other analytics/risk platforms such as MSCI (Barra, RiskMetrics), BlackRock Aladdin and Morningstar, which FactSet's 10-K names as competitors. Its distinguishing feature per the sources is that third-party factor models sit alongside FactSet data in one application, so a fund already on FactSet can add Barra analytics without separate infrastructure ([MSCI factsheet](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-barra-on-factset.md)). The model owners (MSCI) also sell the same models directly; see the [Risk & Factor Models](../categories/risk-factor-models.md) category.

## Flags

- Ownership: FactSet 10-K and the 2026-06-26 release describe portfolio analytics as FactSet's own offering, consistent with the parent map.
- Per the seed sheet (2026-12-11): "Product of FactSet (NYSE: FDS)". Confirmed by the sources above.
- Barra-on-FactSet factsheet is undated; the 2012 model-vendor article is stale. Current third-party model lineup is unverified.
- The Portfolio Analytics MCP release was read via a mirror; the primary investor.factset.com page returned 403.
- No CLAUDE.md open item names this product.

## Sources

- [FactSet FY2025 10-K](../../raw/sources/2026-12-11-factset-10k-fy2025.md) (retrieved 2026-12-11)
- [Portfolio Analytics MCP release](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-mcp-release.md) (retrieved 2026-12-11)
- [Barra analytics on FactSet](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-barra-on-factset.md) (retrieved 2026-12-11)
- [Risk model vendors on FactSet](../../raw/sources/2026-12-11-factset-portfolio-analytics-risk-model-vendors.md) (retrieved 2026-12-11)

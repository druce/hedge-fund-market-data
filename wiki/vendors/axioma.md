---
name: Axioma
slug: axioma
kind: product
aka: [Axioma (SimCorp)]
website: https://www.simcorp.com/
company: Deutsche Börse Group
parent_page: deutsche-borse
categories: [risk-factor-models]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Part of Deutsche Börse Group via SimCorp (takeover offer expected to settle 2023-09-29); merger of Axioma into SimCorp announced 2023-11-07, completion date not sourced"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Company claim: 380+ investment managers, core base in North America (SimCorp, 2023-11). Hedge funds named as target market for Trading Horizon model (2026-01); no named hedge-fund clients found"
asset_classes: [equities, corporate-bonds, structured-credit, munis, commodities, multi-asset]
data_types: [risk-factors]
delivery: [cloud-share]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: "Category-recognised factor risk model vendor, 380+ managers (company claim), Deutsche Börse/SimCorp owned; hedge-fund use not named."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Factor risk model and portfolio-construction vendor, sold as the Axioma brand within SimCorp, a Deutsche Börse Group company. Its products are equity, fixed income and multi-asset factor risk models, the Axioma Risk platform and a portfolio optimizer ([source](../../raw/sources/2026-12-11-axioma-factor-risk-models.md)). Axioma was part of Qontigo, a Deutsche Börse subsidiary since 2019; SimCorp announced on 2023-11-07 that it would merge with Axioma and that Qontigo would cease to exist ([source](../../raw/sources/2026-12-11-axioma-simcorp-merger-announcement.md)). Parent: [Deutsche Börse](deutsche-borse.md). Category: [Risk & Factor Models](../categories/risk-factor-models.md).

## Data & coverage

- Equity factor models: country, regional and global; trading, short- and medium-term horizons; statistical, fundamental and macroeconomic variants.
- Fixed income models: rates, credit, securitized debt, municipals, volatility, hybrid; plus the standalone Axioma Global Fixed Income Model.
- Multi-asset models with look-through across equities, fixed income and commodities, a Fund Allocation Model and a Private Fund Factor Risk Model; a Global Factor Research Library; custom models via Axioma Risk Model Machine.
- Trading Horizon equity model (announced 2026-01-07): 20-day forecast horizon, global, factor exposures and returns updated daily ([source](../../raw/sources/2026-12-11-axioma-snowflake-trading-horizon.md)).
- History depth and point-in-time availability: unverified.

## Delivery & access

- Axioma Risk platform (on SimCorp One), or standalone model licences ([source](../../raw/sources/2026-12-11-axioma-snowflake-trading-horizon.md)). A 2025-05 release reportedly also offers flat files (search summary only, unverified).
- [Snowflake Marketplace](snowflake-marketplace.md): equity model suite and global fixed income model listed from 2025-10-21; the equity suite updates daily.
- Pricing, free tier, redistribution terms: unverified.

## AI readiness

Unverified. No licence statement on LLM or agent use found. Snowflake delivery lets clients combine models with their own data in their own environment.

## Traction

- SimCorp states Axioma is used by more than 380 investment managers, core client base in North America (company claim, 2023-11-07).
- The 2026-01 Trading Horizon release lists hedge funds among target users but names no client. A related item says Innocap, a managed account platform, will continue using Axioma Risk.
- Named hedge-fund clients: unverified.

## Position

One of the established vendors of commercial factor risk models for portfolio construction, now inside Deutsche Börse's Investment Management Solutions segment with SimCorp. Competitors and alternatives are covered on the category page. Rated 4: scale and tenure are clear, but named hedge-fund adoption was not found.

## Flags

- Ownership chain sourced to the SimCorp announcement; this supersedes the scaffold map note.
- Per the seed sheet (2026-12-11): "merged into SimCorp 2024". The merger was announced 2023-11-07; a completion date was not found in opened sources. Unverified.
- Founding year, HQ and pricing not sourced.
- Open item in CLAUDE.md (Deutsche Börse buying General Atlantic's ISS STOXX stake) concerns STOXX, not Axioma; not resolved here.

## Sources

- [SimCorp–Axioma merger announcement and Deutsche Börse tender result](../../raw/sources/2026-12-11-axioma-simcorp-merger-announcement.md) (retrieved 2026-12-11)
- [Axioma factor risk models product page](../../raw/sources/2026-12-11-axioma-factor-risk-models.md) (retrieved 2026-12-11)
- [Snowflake listing and Trading Horizon model](../../raw/sources/2026-12-11-axioma-snowflake-trading-horizon.md) (retrieved 2026-12-11)

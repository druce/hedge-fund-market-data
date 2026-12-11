---
name: Haver Analytics
slug: haver-analytics
kind: vendor
aka: []
website: https://www.haver.com/
company: null
parent_page: null
categories: [macro-economic]
subcategory: null
listed: true
status: independent
ownership_note: "Haver Analytics, Inc.; no acquirer or investor found as of 2026-12-11; controlling owner unverified"
verify_after: null
founded: "1978 (registered 1978-10-26 per federal contractor profile)"
hq: New York, NY
funding: unverified
hf_traction: unverified
asset_classes: [unverified]
data_types: [macro-economic, estimates]
delivery: [api, excel-add-in, web-app]
history_depth: "U.S. databases from the early 1900s (company claim, 2026-12-11)"
latency: [unverified]
point_in_time: partial
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: Four-decade macro time-series specialist, 250+ databases; no named buy-side or hedge-fund clients found, so held at 3.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Macro and economic time-series database service for strategy, research and quant teams, sold as DLX software plus 250+ databases. Haver Analytics, Inc. is a New York-based data firm that describes data as its "sole focus for four decades", with offices in New York, London, Tokyo and Singapore. It competes most directly with [Macrobond](macrobond.md) and [CEIC](ceic-data.md).

## Data & coverage

- Company-claimed scale: "250+ databases" on the data page; the home page says "290+ databases from 2500 government and private sources" (the two pages disagree; both are company claims, 2026-12-11).
- U.S. history from the early 1900s; frequencies from daily market data to annual statistics. Groups include U.S. core, Financial Indicators, Industry, Advanced and Emerging Markets, International Organizations, U.S. Regional, and Forecasts.
- Point-in-time: a "Forecasts & As Reported Data" group stores data as reported at a given date (pre-revision values). Whether this extends to all series is not stated, so `partial`.
- Time-sensitive series are updated "within minutes of release from the source" (company claim); updates run Monday (New Zealand) to Friday (North America close).
- Third-party content: partnership with Wolters Kluwer's Blue Chip forecasts (announced 2018-09-13).

## Delivery & access

- DLX software with databases installed on client network locations; the home page also lists direct database feeds, client-server or cloud delivery, a RESTful API, the HaverView website, and integration with Microsoft Office and statistical packages.
- Sold direct. No aggregator channel found in sources as of 2026-12-11 (`available_via` left empty).
- Pricing and free tier: unverified (contact sales; no public price list found).

## AI readiness

- RESTful API exists; a community-maintained PyPI wrapper wraps it (not an official SDK).
- No MCP server or LLM/agent licence terms found on Haver's site as of 2026-12-11; `ai_use_terms` unverified. The home page says the archive databases "drive machine learning for big data applications".

## Traction

- Named hedge-fund or asset-manager customers: none found in cached sources. `hf_traction` unverified.
- Government use: federal contractor profile shows U.S. federal contract awards, the most recent dated 2026-10-01.
- Funding: unverified.

## Position

Established specialist for macro series, aimed at the same economists and strategists as [Macrobond](macrobond.md) and [CEIC](ceic-data.md). The as-reported (vintage) databases are the relevant feature for backtests that need point-in-time macro. Buy direct; no evidence of resale through the big aggregators.

## Flags

- Ownership: no acquirer or investor found. A Form 5500 listing for a Haver Analytics employee stock ownership 401(k) plan (plan year 2024) hints at employee participation but does not show who controls the company. The seed sheet's "Independent (ownership unverified)" stands.
- Database count differs between Haver pages (250+ vs 290+).
- Buy-side adoption evidence not found; rating held at 3 on that basis.

## Sources

- [Haver company site](../../raw/sources/2026-12-11-haver-analytics-company-site.md) (retrieved 2026-12-11)
- [Haver data page](../../raw/sources/2026-12-11-haver-analytics-our-data.md) (retrieved 2026-12-11)
- [Registry profile, Wolters Kluwer partnership, ownership search](../../raw/sources/2026-12-11-haver-analytics-registry-and-wk-partnership.md) (retrieved 2026-12-11)

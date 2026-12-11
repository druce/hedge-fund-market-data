---
name: Quiver Quantitative
slug: quiver-quantitative
kind: vendor
aka: []
website: https://www.quiverquant.com/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2020
hq: "Madison, Wisconsin, US"
funding: unverified
hf_traction: "Company-claimed, unnamed: API accessed by 'billion-dollar plus hedge funds' (Daily Cardinal, 2022-04); API serves 'hundreds of enterprises, institutions, and researchers' (Exabel release, 2022-07). No named funds found."
asset_classes: [equities]
data_types: [alternative-data, ownership-holdings, insider-transactions, short-interest, filings]
delivery: [api, mcp-server, web-app]
history_depth: "Varies by dataset: lobbying from 1999, patents from 2010, congressional trades and daily prices from 2014, insider trades from 2021 (API page, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: "Free Visitor web tier with a subset of datasets (2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: "Real API and MCP product, sold mostly to retail; hedge-fund use only company-claimed and unnamed"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Alternative-data platform and API for US equities that aggregates public datasets (congressional trades, insider and 13F filings, lobbying, government contracts, patents, WARN notices) into screens, backtests and a REST API. Run by Quiver Quantitative, Inc., founded 2020 in Madison, Wisconsin by James and Christopher Kardatzke ([source](../../raw/sources/2026-12-11-quiver-quantitative-traction.md)). Its primary audience is retail investors, with an institutional API business.

## Data & coverage

- About 20 API datasets mapped to US public-company tickers, including congressional trades, insider trades (Form 4), 13F activity, corporate lobbying, government contracts, PAC donations, off-exchange trading, patents, WARN layoffs and daily prices (as of 2026-12-11; [API page](../../raw/sources/2026-12-11-quiver-quantitative-api.md)).
- The web product also lists 13D filings, executive compensation, short interest, analyst ratings, app ratings, Google Trends and prediction-market trades ([homepage](../../raw/sources/2026-12-11-quiver-quantitative-homepage.md)).
- History varies: lobbying from 1999, patents from 2010, congressional trades and prices from 2014, insider trades from 2021.
- Point-in-time handling and update frequency are not stated on the pages retrieved: `unverified`.

## Delivery & access

REST API (key in the Authorization header), web app with screener, alerts, backtesters and data export, and an MCP server. API plans (2026-12-11): Hobbyist $30/month and Trader $75/month (personal use), Startup $250/month (commercial use, companies under $100K annual revenue), Enterprise (commercial use; terms not published). Web Premium is $25/month or $300/year; a free Visitor tier exists. Not seen on any aggregator listing in the sources cached.

## AI readiness

An MCP server at mcp.quiverquant.com is advertised for Claude, ChatGPT, Cursor and VS Code ([API page](../../raw/sources/2026-12-11-quiver-quantitative-api.md)). Licence terms on AI use, training and redistribution are `unverified`: the terms-of-service URL tried returned 404.

## Traction

- Company claims, 2022: over 300,000 registered web users; API serves "hundreds of enterprises, institutions, and researchers"; "billion-dollar plus hedge funds" use the API, none named ([source](../../raw/sources/2026-12-11-quiver-quantitative-traction.md)).
- 2022-07: Exabel launched a Quiver Quant Insights Platform for Quiver's investment clients (same source); see [Exabel](exabel.md).
- The homepage customer logos are media outlets, not funds. Current (2026) client figures: `unverified`.

## Position

A low-cost, retail-led alternative-data API focused on US political and filing-derived datasets. Relevant to a fund mainly as a cheap signal source or prototyping feed; the published institutional terms are thin, and datasets largely repackage public filings. Compare [Exabel](exabel.md) for the institutional analytics layer.

## Flags

- Category fit: listed under [Fundamentals & Estimates](../categories/fundamentals-estimates.md) in the register, but the content is alternative and filings-derived data; curator may wish to move it to alternative-data.
- Per the seed sheet (2026-12-11): "Independent". Consistent with the sourced pages (privately held company, no parent seen), but ownership and funding were not confirmed in a primary source; `funding` stays `unverified`.
- Terms of service not retrieved; redistribution and AI-use terms unverified.
- The homepage says Quiver earns a share of fees Quantbase charges on Quiver strategies.

## Sources

- [Quiver homepage](../../raw/sources/2026-12-11-quiver-quantitative-homepage.md) (retrieved 2026-12-11)
- [Quiver API page](../../raw/sources/2026-12-11-quiver-quantitative-api.md) (retrieved 2026-12-11)
- [Founders, Exabel release, traction claims](../../raw/sources/2026-12-11-quiver-quantitative-traction.md) (retrieved 2026-12-11)

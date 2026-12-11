---
name: S&P Global Securities Finance
slug: sp-global-securities-finance
kind: product
aka: [S&P Global Securities Finance (ex-IHS Markit), Securities Finance Short Interest Data]
website: https://www.spglobal.com/market-intelligence/en/solutions/products/securities-finance
company: S&P Global
parent_page: sp-global
categories: [securities-lending-flows]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Division of S&P Global Market Intelligence within S&P Global (NYSE: SPGI); the Markit-origin business came with the IHS Markit merger, completed 2022-02-28"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Hedge funds listed as a customer segment and as borrow-rate contributors in company factsheets (2020, 2022); no named funds found, 2026-12-11"
asset_classes: [equities, corporate-bonds]
data_types: [securities-lending, short-interest]
delivery: [flat-files-sftp, api, excel-add-in, web-app]
history_depth: "Daily back to 2006 (instrument and analytics feeds); transaction-level feed back to 2012-09; public short interest back to 2015 (company factsheet, 2020)"
latency: [intraday, periodic]
point_in_time: partial
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: "S&P-scale securities-lending dataset from 20,000+ funds (company claim); named hedge-fund customers unverified, so tier 4."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Securities-lending and short-interest dataset covering equity and fixed income lending flow: supply, demand, utilization, borrow cost and exchange-reported short interest. It is sold by S&P Global Market Intelligence to hedge funds, asset managers, banks and insurers (customer segments per the company factsheet; no names given). The business came from the Markit side of S&P Global's merger with IHS Markit.

## Data & coverage

Per the company factsheets (2020 and 2022; figures are company claims and differ between documents):

- Source: "directly from industry participants"; the 2022 factsheet cites lending programmes of over 20,000 institutional funds holding more than $36 trillion, with 3 million daily transactions and 222,000+ equity and fixed income instruments.
- Datasets: buyside instrument feed and buyside analytics feed (daily history back to 2006), a transaction-level feed (loans and inventory, back to 2012-09), and a public datafeed of exchange-reported short interest (US, Australia, Hong Kong, Taiwan, South Korea, Singapore; back to 2015) plus individual fund short positions in Europe and Japan.
- Fields include utilization, days to cover, a proprietary short-squeeze model, and average fee/rebate. Borrow cost, including hedge-fund borrow rates in basis points, is available to contributing clients only.
- The analytics feed keeps "history maintained to reflect data corrections"; the instrument feed is described as "point in time". `point_in_time: partial` reflects that mixed wording.

## Delivery & access

Sold direct by S&P Global Market Intelligence ([S&P Global](sp-global.md)). Factsheets list SFTP/FTP, API, Excel toolkit, a web portal and "3rd party platforms"; the file feeds are delivered twice daily (analytics and transaction feeds) via SFTP. Backtests and sample files are offered. Pricing, free tier and licence terms: unverified (not found in cached sources). The S&P Global product page returned 403 to the fetcher on 2026-12-11.

## AI readiness

Unverified. No API documentation, MCP server or LLM/RAG licence terms were found in cached sources.

## Traction

Hedge funds, asset managers, investment banks and insurers are listed as customer segments in the 2022 factsheet, and hedge funds are described as contributors of borrow-rate data. No named customers found (2026-12-11). Funding: n/a (division of a public company).

## Position

One of the established securities-lending data sources, alongside [EquiLend DataLend](equilend-datalend.md), [S3 Partners](s3-partners.md) and [ORTEX](ortex.md). Differentiators per the vendor are contributor-sourced coverage and borrow-cost data restricted to contributing clients; buyers should test that restriction and the history claims during the trial or backtest the vendor offers.

## Flags

- Company figures conflict across documents: history "more than 15 years" (2020) vs "more than 16 years" (2022); assets in lending programmes $36 trillion in both. Search snippets of later S&P pages cite higher figures ($39 trillion+, history to 2002) but those pages were not fetchable, so they are not used here.
- Factsheets are 2020 and 2022; product line and scale may have changed. Re-verify with a current S&P page.
- Per the seed sheet (2026-12-11): "Product of S&P Global (NYSE: SPGI)". Ownership of the Markit-origin business rests on the merger completion release cached for another page; the Securities Finance product is not named in it.
- No CLAUDE.md open item names this vendor.

## Sources

- [Securities Finance for the buyside factsheet](../../raw/sources/2026-12-11-sp-global-securities-finance-buyside-factsheet.md) (retrieved 2026-12-11)
- [Securities Finance data feeds factsheet](../../raw/sources/2026-12-11-sp-global-securities-finance-datafeed-factsheet.md) (retrieved 2026-12-11)
- [S&P Global / IHS Markit merger completion release](../../raw/sources/2026-12-11-sp-global-cds-pricing-ihs-markit-merger-release.md) (retrieved 2026-12-11)

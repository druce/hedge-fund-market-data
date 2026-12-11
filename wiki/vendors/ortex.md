---
name: ORTEX
slug: ortex
kind: vendor
aka: []
website: https://public.ortex.com/
company: null
parent_page: null
categories: [securities-lending-flows]
subcategory: null
listed: true
status: independent
ownership_note: "ORTEX Technologies Ltd, registered in England & Wales (company no. 11033216); investors unverified"
verify_after: null
founded: "data since 2012 (company); incorporation date unverified"
hq: "London (registered office, fact sheet 2026-07); footer lists London and New York"
funding: unverified
hf_traction: "No named funds; company says institutions and quant funds use it and Reuters/Bloomberg quote its estimates (fact sheet, 2026-07)"
asset_classes: [equities, options, funds-etfs]
data_types: [short-interest, securities-lending, options-analytics, ownership-holdings, insider-transactions, news, alternative-data, fundamentals]
delivery: [api, python-sdk, excel-add-in, flat-files-sftp, cloud-share, mcp-server, web-app]
history_depth: "short interest estimates back to 2018 per EDI listing; options since 2012; prices from 1964 (company, 2026-12-11)"
latency: [intraday, eod]
point_in_time: unverified
pricing_model: [freemium, subscription, usage, enterprise]
free_tier: "free account and free API TEST key (company site, 2026-12-11)"
redistribution: display-only
ai_use_terms: "restricted: consumer terms bar AI/ML training and benchmarking on API data (6.4(c)); institutional terms unseen"
available_via: [nasdaq-data-link]
direct: "true"
rating: 3
rating_note: "Widely quoted short-interest estimator, 2012 data, multi-channel delivery; no named fund customers, so held at 3"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Short-interest and securities-lending analytics provider, with options, signals, fundamentals and news layered on. ORTEX Technologies Ltd is registered in England & Wales and says its data goes back to 2012. Its short interest and cost-to-borrow figures are model estimates built from securities-lending data, not exchange or regulatory filings ([source](../../raw/sources/2026-12-11-ortex-company-and-products.md)).

## Data & coverage

Per the company (2026-12-11): short interest estimates for 52,700+ securities, index-rebalance forecasts for 131 indices, stock scores, US options records since 2012, insider and government trades, ownership, fundamentals, ETFs, and 134 alternative datasets. The Exchange Data International listing describes a machine-learning model on agent-lender, prime-broker and broker-dealer securities-lending data, confidence intervals, 70,000+ securities and history back to 2018 ([source](../../raw/sources/2026-12-11-ortex-terms-and-edi-listing.md)). Accuracy claims (95% within one point of free float; 97% in the EDI listing) are self-reported and unaudited. Point-in-time treatment: unverified.

## Delivery & access

REST API (JSON/CSV), Python SDK, Excel add-in, web/mobile platform and an MCP; whole-market daily files over SFTP or S3 (company site). Carried by [Nasdaq Data Link](nasdaq-data-link.md); the company also names Benzinga Data Marketplace, [Exchange Data International](exchange-data-international.md) and [Smartkarma](smartkarma.md) as distributors. Listed tiers: Basic $49/month, Advanced (price not listed), Index Rebalance add-on $99/month, free TEST API key; institutional data licences are custom-priced. Latency: estimates are "updated through the trading day" per the fact sheet; the EDI listing shows daily frequency. Compare [S3 Partners](s3-partners.md) and [EquiLend DataLend](equilend-datalend.md).

## AI readiness

The company offers an MCP for AI assistants and its own ORTEX AI. The public consumer terms prohibit using API data to train, develop or benchmark AI/ML models (clause 6.4(c)) and bar redistribution; they do not address prompting an LLM directly. Institutional licence terms were not seen, so these may differ ([source](../../raw/sources/2026-12-11-ortex-terms-and-edi-listing.md)).

## Traction

No hedge fund or asset manager is named on the sources seen. The company says institutions, quant funds and professional traders use it and that Reuters and Bloomberg quote its estimates (fact sheet, July 2026); it markets to hedge funds and asset managers. hf_traction therefore stays unnamed ([source](../../raw/sources/2026-12-11-ortex-company-and-products.md)).

## Position

Independent estimator in [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md), distinct from the lender-sourced services at S3 Partners and EquiLend: ORTEX publishes modelled estimates and sells to retail and institutional users alike. Rated 3: a 2012-vintage product with press citation and several distribution partners, but no named buy-side customers.

## Flags

- Per the seed sheet (2026-12-11): "Independent (investors unverified)". Funding and investors remain unsourced.
- Pricing sources disagree in the search results (tier names Trader/Quant vs Basic/Advanced; a $149 tier appears only in a snippet); confirm with the vendor.
- Terms seen are consumer terms; professional/data-licence terms not found.
- Founding year and founders not found.

## Sources

- [Company site, fact sheet, API page](../../raw/sources/2026-12-11-ortex-company-and-products.md) (retrieved 2026-12-11)
- [Terms and EDI listing](../../raw/sources/2026-12-11-ortex-terms-and-edi-listing.md) (retrieved 2026-12-11)

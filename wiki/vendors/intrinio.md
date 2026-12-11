---
name: Intrinio
slug: intrinio
kind: vendor
aka: []
website: https://intrinio.com/
company: null
parent_page: null
categories: [developer-apis]
subcategory: multi-asset-rest-apis
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: $5M Series A (2019-04), per FA Magazine; total unverified
hf_traction: unverified; company-claimed customers Vanguard, Robinhood, RBC, ARK Invest, Broadridge (blog, 2026-06-25)
asset_classes: [equities, options, funds-etfs]
data_types: [prices-realtime, prices-delayed, prices-historical, options-analytics, fundamentals, estimates, index-data, news, corporate-actions]
delivery: [api, streaming-feed, flat-files-sftp, cloud-share, mcp-server, python-sdk]
history_depth: US fundamentals back to 2006; EOD prices 50+ years (pricing page, 2026-12-11)
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: No free tier; free trials on Individual and Startup plans (2026-12-11)
redistribution: 'display-only: Individual plan no redistribution or display; Startup includes commercial use and display rights; Enterprise unverified'
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Decade-plus developer data API, self-serve pricing, claimed institutional customers; no sourced hedge-fund use.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Developer-oriented US market-data platform selling equities, options, fundamentals, ETF, estimates and index data by API, WebSocket, files and cloud share, with self-serve plans from $150/month. It targets fintech developers and smaller institutions; larger firms go to a custom Enterprise plan ([pricing](../../raw/sources/2026-12-11-intrinio-pricing.md)).

## Data & coverage

US-centred. Per the pricing page (2026-12-11): US fundamentals back to 2006, EOD prices 50+ years, tick history, real-time and delayed equities (EquitiesEdge, IEX, Nasdaq Basic, SIP), real-time and historical options, ETF holdings and analytics, analyst estimates and ratings, corporate events, index levels and constituents, 450+ global real-time indices, ESG and mutual fund data. Point-in-time treatment of fundamentals: unverified.

## Delivery & access

Sold direct; no aggregator channel is sourced. Delivery by API, WebSocket, CSV, S3 and Snowflake depending on product; SDKs in Python, Ruby and JavaScript ([blog](../../raw/sources/2026-12-11-intrinio-mcp-ai.md)). Pricing (2026-12-11): Individual $150/mo (personal use, no redistribution or display); Startup from $333/mo billed quarterly, rising to $999 after 12 months, with commercial use and display rights; Enterprise custom from $1,250/mo. No free tier; free trials on Individual and Startup. Real-time feeds on Individual and Startup plans without separate exchange agreements, per the vendor.

## AI readiness

Intrinio hosts an official MCP server (intrinio.com/mcp) using OAuth 2.0, scoped to the account's entitlements. Per the help centre it is for dataset discovery, endpoint recommendations and generated API calls; the blog also shows data answers in AI clients. Neither page states licence terms for LLM, agent, RAG or training use, so `ai_use_terms` is unverified.

## Traction

Company claims (blog, 2026-06-25): customers include Vanguard, Robinhood, Royal Bank of Canada, ARK Invest and Broadridge, plus thousands of development teams. No hedge-fund use was found in a cached source. Funding: $5M Series A led by Nyca Partners, 2019-04 ([FA Magazine](../../raw/sources/2026-12-11-intrinio-seriesa.md)); recorded, not scored.

## Position

A low-cost, transparent-priced alternative to enterprise vendors for US equities, options and fundamentals, closer to [Databento](databento.md) on price transparency than to terminal vendors. Likely fit: prototyping, apps and smaller quant shops; multi-asset or global-depth needs point elsewhere. Latency and entitlement detail beyond the pricing page is unverified.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Not contradicted by Intrinio's own pages, but no ownership source was cached.
- CB Insights lists Intrinio as "Acquired" (2023-12) per a search snippet; no primary source found and the company's own pages do not mention it. Unverified; status kept independent.
- Founding year (2010 vs 2012) and HQ (St. Petersburg, Florida) appear only in secondary snippets; left unverified.
- Customer names are company claims. Search summaries conflict on whether MCP uses OAuth or an API key; help centre says OAuth.

## Sources

- [Pricing page](../../raw/sources/2026-12-11-intrinio-pricing.md) (retrieved 2026-12-11)
- [MCP help page and AI-era blog](../../raw/sources/2026-12-11-intrinio-mcp-ai.md) (retrieved 2026-12-11)
- [Series A and company notes](../../raw/sources/2026-12-11-intrinio-seriesa.md) (retrieved 2026-12-11)

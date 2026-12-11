---
name: sec-api.io
slug: sec-api-io
kind: vendor
aka: []
website: https://sec-api.io
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: independent
ownership_note: "Operated by Data2Value GmbH per site copyright line (2026-12-11); describes itself as independent"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Homepage logo wall (company claim, 2026-12-11) lists BlackRock, Citi, RBC, Euronext among 1,000+ customers; use cases not described"
asset_classes: [equities, funds-etfs]
data_types: [filings, ownership-holdings, insider-transactions, fundamentals, entity-data, reference-data]
delivery: [api, streaming-feed, flat-files-sftp, python-sdk, mcp-server]
history_depth: "Filings from 1993; full-text search from 2001; insider trades from 2003 (company claims)"
latency: [real-time]
point_in_time: unverified
pricing_model: [freemium, subscription, enterprise]
free_tier: "100 API calls total, all endpoints; extended institutional trial up to 3 months on request"
redistribution: "redistribution-licensed: Enterprise tier only; Personal and Business plans are internal use only"
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Real commercial EDGAR API with 1,000+ claimed customers and logo-wall asset managers; no sourced fund-level use
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Commercial API and data service that parses and serves SEC EDGAR filings and ownership data as structured JSON, operated by Data2Value GmbH.

## Data & coverage

Company claims (2026-12-11): about 20 million filings and 100 million+ exhibits across 500+ EDGAR form types, 1993 to present; full-text search since 2001; Forms 3/4/5 insider trades from 2003 (11.4M transactions); executive compensation from 2007; N-PORT since 2019. Endpoints cover filing search, section extraction (10-K, 10-Q, 8-K items), XBRL-to-JSON financial statements, 13F, 13D/13G, Form 144, N-PORT/N-CEN/N-PX, Form ADV, offerings (S-1, Form C/D, Reg A), enforcement releases and CIK/CUSIP/ticker mapping. All of it derives from public EDGAR data: the value is parsing, search and speed, not exclusive content. Point-in-time treatment is unverified. See [source](../../raw/sources/2026-12-11-sec-api-io-homepage.md).

## Delivery & access

- REST API (JSON, XML, text, PDF), websocket real-time filing stream (company claims 300 ms after publication), Python and TypeScript SDKs, bulk JSONL.GZ/ZIP archives refreshed daily, and a remote MCP server.
- Sold direct. No aggregator channel was found in the cached sources.
- Plans ([pricing](../../raw/sources/2026-12-11-sec-api-io-pricing.md)): Free (100 calls total), Personal $49/month, Business $199/month (internal use only), Enterprise custom (redistribution and resale). Paid plans include 50 or 100 GB/month, then $0.30/GB.

## AI readiness

A hosted MCP server (works with Claude, ChatGPT, Claude Code, Codex, Gemini CLI per the vendor docs) and JSON-structured section extraction suit LLM pipelines. Licence terms on AI/LLM use, training and RAG: unverified (terms page returned 404 on 2026-12-11). Compare the free government source [SEC EDGAR APIs](sec-edgar-apis.md).

## Traction

Company claims 1,000+ customers; logo wall includes BlackRock, Citi, RBC, Euronext, S&P Global, Broadridge and the Big Four, plus AI labs. Logos are undated and use cases are not described, so hedge-fund adoption is unverified.

## Position

A developer-oriented, low-priced layer over free EDGAR data, in the [SEC Filings, Ownership](../categories/sec-filings-ownership.md) category. Buyers pay for parsed structure, full-text search and a push stream rather than for new data.

## Flags

- Ownership: operated by Data2Value GmbH; shareholders, funding, founding year and HQ not sourced.
- Per the seed sheet (2026-12-11): "Independent (ownership unverified)". Consistent with the site's self-description; no ownership source found.
- Terms of service not retrieved; redistribution and AI-use rights beyond the pricing page unverified.

## Sources

- [homepage and docs](../../raw/sources/2026-12-11-sec-api-io-homepage.md) (retrieved 2026-12-11)
- [pricing](../../raw/sources/2026-12-11-sec-api-io-pricing.md) (retrieved 2026-12-11)

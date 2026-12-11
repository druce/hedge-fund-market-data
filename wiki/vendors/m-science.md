---
name: M Science
slug: m-science
kind: vendor
aka: ["Majestic Research", "ITG Investment Research"]
website: https://www.mscience.com/
company: "Jefferies Financial Group"
parent_page: null
categories: [alternative-data]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Subsidiary of Jefferies Financial Group Inc. (NYSE: JEF) per its homepage, 2026-12-11; bought from ITG by Leucadia in 2016 per secondary sources"
verify_after: null
founded: "2002 (as Majestic Research; secondary sources)"
hq: "New York, NY (offices in New York and Hong Kong)"
funding: n/a (subsidiary)
hf_traction: "HFM US Technology Award, Best Alternative Data Provider, 2022 (Business Wire headline via search, 2022-02); no named funds found"
asset_classes: [equities]
data_types: [alternative-data, kpis, independent-research, ai-research]
delivery: [api, flat-files-sftp, cloud-share, mcp-server, web-app]
history_depth: "unverified (release cites a historical archive, no depth given)"
latency: [periodic]
point_in_time: "yes"
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: "Long-running alt-data research unit of Jefferies; award-winning, no named funds found; sells to hedge funds per company."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Alternative-data research and analytics provider that sells analyst-curated datasets, written research and an AI copilot to hedge funds, asset managers, private equity and corporates. It is a subsidiary of Jefferies Financial Group (as of 2026-12-11) and began as Majestic Research in 2002, per secondary sources. Its pitch is curated, analyst-annotated company KPIs rather than raw feeds.

## Data & coverage

- Per the homepage (2026-12-11): 550+ analyst-curated feeds in a consistent schema, 35+ proprietary first-party and third-party licensed datasets, 1,600+ public and private companies, 259 tickers. Figures are company-stated and differ by page (the 2026-06-02 release cites 1,440+ KPIs and daily or weekly data on 1,400+ companies).
- The Unified Data Model uses change data capture and, per the company, supports point-in-time analysis and back-testing. Stated frequency: daily or weekly for the release's company set; written research 2-3 times a quarter (older homepage capture, 2026-07-20).
- Data types named in older sources: anonymized consumer transactions, web traffic, digital purchase, technographic data (Databricks blog, 2024-01-31, company claim).
- Equity-focused (listed and private companies); other asset classes not stated.

## Delivery & access

- Direct from M Science; no aggregator listing found. Delivery per the 2026-06-02 release: Snowflake Share, Databricks Delta Sharing, S3, API, plus the M Science Portal. Dashboards and written research also offered.
- Pricing: not published. Secondary snippet (unsourced trade press, per the imported history file) reports price increases in late 2024; treat as unverified. Free tier: unverified.

## AI readiness

- MCP server launched 2026-06-02, usable from Claude, ChatGPT and other AI tools, and built on the same infrastructure as Maddie, its AI copilot (255 public companies covered per the Maddie page, 2026-07-20).
- Licence terms for LLM use, training or RAG: not published; `ai_use_terms` unverified. Access is presumably contract-based.

## Traction

- Named customers: none found. Homepage lists client types only (hedge funds, asset managers, private equity, corporations).
- Won Best Alternative Data Provider at the HFM US Technology Awards in 2022 (headline surfaced via search; Business Wire release dated 2022-02, page not fetched; the 2020 award headline also appeared).
- A 2020 Business Insider report described a reorganisation and said quant funds found its black-box product a tougher sell (search summary only).
- Funding: n/a, subsidiary.

## Position

Among the earliest alt-data research houses, positioned as insight-first (curated analyst output) versus raw-data vendors. Competes with YipitData-style providers (per aggregated secondary snippets). Backing by Jefferies gives stability but no financial-data-terminal distribution. Buy direct; no aggregator route found.

## Flags

- Seed sheet claim (Leucadia acquired ITG Investment Research in May 2016, rebranded M Science) is supported only by secondary snippets (a Stockhouse-archived release dated 2016-05-10 announcing a "definitive agreement"; close date from Dealroom). Close not confirmed from a primary source.
- Seed/imported claims on TickerTags acquisition, headcount (~120) and the late-2024 price increases are unsourced snippets; not relied on.
- No named hedge-fund customers; rating reflects scale and award evidence only.
- Coverage figures differ across pages and dates (200+ / 255 / 259 / 1,400+ / 1,600+ companies).
- Ownership flag from the curator's parent map: Jefferies has no wiki page; `parent_page` left null.

## Sources

- [Homepage, 2026-12-11 capture](../../raw/sources/2026-12-11-m-science-homepage-mcp.md) (retrieved 2026-12-11)
- [UDM and MCP release, 2026-06-02](../../raw/sources/2026-12-11-m-science-udm-mcp-release.md) (retrieved 2026-12-11)
- [Databricks blog, 2024-01-31](../../raw/sources/2026-12-11-m-science-databricks-blog.md) (retrieved 2026-12-11)
- [History and ownership](../../raw/sources/2026-07-20-m-science-history-ownership.md) (retrieved 2026-07-20; imported, secondary snippets)
- [Homepage and product](../../raw/sources/2026-07-20-m-science-homepage-product.md) (retrieved 2026-07-20; imported)
- [Maddie product page](../../raw/sources/2026-07-20-m-science-maddie-product.md) (retrieved 2026-07-20; imported)

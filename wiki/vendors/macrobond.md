---
name: Macrobond
slug: macrobond
kind: vendor
aka: []
website: https://www.macrobond.com/
company: "Francisco Partners"
parent_page: null
categories: [macro-economic]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Francisco Partners agreed to acquire Macrobond from Nordic Capital (announced 2023-07-10); close date not found in a primary source"
verify_after: null
founded: 2008
hq: "London, UK (started in Malmo, 2008)"
funding: unverified
hf_traction: "Company release 2023-07 says 800+ organizations incl. hedge funds, asset managers; named customers on homepage (AP7, Australian Super, UBS Asset Management) are asset owners/managers, no named hedge fund"
asset_classes: [multi-asset]
data_types: [macro-economic]
delivery: [api, cloud-share, flat-files-sftp, excel-add-in, python-sdk, mcp-server, terminal-desktop]
history_depth: unverified
latency: [unverified]
point_in_time: partial
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: "permitted: separate AI Data Feed licence entitlement required; Acceptable AI Use Policy applies (terms not seen)"
available_via: []
direct: "true"
rating: 4
rating_note: "Multi-year macro data platform, 800+ orgs per 2023 release, named asset-manager customers; hedge-fund use only company-claimed"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Macro and economic time-series platform that aggregates data from roughly 2,000 sources into one database with charting, modelling and Excel/Python delivery. Started in Malmo in 2008; headquartered in London as of 2026-12-11 ([source](../../raw/sources/2026-12-11-macrobond-platform-data.md)).

## Data & coverage

- 290M+ time series across 13,000 datasets from about 2,000 sources (1,300 public and institutional, 750+ private), per the company's data page, 2026-12-11. The homepage cites 300M+ series and 150M+ point-in-time series; the two figures differ slightly.
- "More than half" of series offer point-in-time data; more than 99% update automatically. Frequency mix: 25M+ daily, 8M+ high-frequency, 110M+ monthly series ([source](../../raw/sources/2026-12-11-macrobond-platform-data.md)).
- Asset-class tags are not given by the vendor; `multi-asset` is a loose label. History depth and latency: unverified.

## Delivery & access

Macrobond Analysis desktop app with Excel/PowerPoint/Word add-in; Python and R packages (Windows, alongside the app), Matlab API, EViews add-in; Data Web API (REST); SFTP feed; SQL connector; Snowflake and Databricks data feeds; Bloomberg Connector (converts `=BDH` queries) and FactSet integration ([source](../../raw/sources/2026-12-11-macrobond-platform-data.md)). It is sold directly; whether it is listed on [Snowflake Marketplace](snowflake-marketplace.md) was not checked. Pricing: unverified (no public price page found).

## AI readiness

AI Data Feed Service reached general availability on 2026-06-10 with MCP (for Claude, ChatGPT and similar), Skill and API components. It needs a separate licence entitlement with generative-AI rights; the customer's LLM runs in its own environment and Macrobond says it does not receive or store the original prompt. Data Feed products are said to be governed by an Acceptable AI Use Policy; the policy text and any training restriction were not found ([source](../../raw/sources/2026-12-11-macrobond-ai-data-feed.md)).

## Traction

Company release (2023-07-10): 800+ organizations, "including large banks, asset managers, hedge funds, central banks, and research firms"; 230 employees ([source](../../raw/sources/2026-12-11-macrobond-francisco-partners-deal.md)). Homepage testimonials name AP7, Australian Super, Mizuho, ING and UBS Asset Management; no named hedge fund found. Hedge Funds is one of six industry-solution pages.

## Position

Specialist macro data aggregator that competes with terminals' macro modules and with [CEIC](ceic-data.md) and Haver-type databases; the pitch is one normalised, revision-aware store reachable from Excel, code and now LLMs. See the [Macro & Economic Data](../categories/macro-economic.md) category.

## Flags

- Ownership: the seed sheet says "PE-backed (Nordic Capital)". Superseded: Nordic Capital bought it in 2018 and agreed to sell it to Francisco Partners (release 2023-07-10, "subject to customary closing conditions"). No primary close announcement was found; a Francisco Partners partner's team page lists a Macrobond board seat (2026-12-11), and aggregators list the deal as completed. A Nordic Capital Swedish case-study page reportedly says it remains a minority owner (unverified). Treated as `pe-owned` by Francisco Partners.
- Founding and HQ: seed/older sources say Malmo; the company site lists London as HQ.
- Hedge-fund use is company-claimed only.

## Sources

- [platform, about, help pages](../../raw/sources/2026-12-11-macrobond-platform-data.md) (retrieved 2026-12-11)
- [Francisco Partners deal](../../raw/sources/2026-12-11-macrobond-francisco-partners-deal.md) (retrieved 2026-12-11)
- [AI Data Feed](../../raw/sources/2026-12-11-macrobond-ai-data-feed.md) (retrieved 2026-12-11)

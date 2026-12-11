---
name: Exabel
slug: exabel
kind: vendor
aka: []
website: https://www.exabel.com/
company: "BattleFin Group"
parent_page: null
categories: [alternative-data]
subcategory: null
listed: true
status: acquired
ownership_note: "Acquired by BattleFin Group, announced 2024-12-17 per Exabel blog; Exabel About page (retrieved 2026-07-20) says December 2024 and lists a shared CEO."
verify_after: null
founded: 2016
hq: "Oslo, Norway (offices in New York and London)"
funding: "Over $21M invested pre-acquisition plus $4M round led by AWC and Jefferies, with prior LSEG investment (2024-12-17)"
hf_traction: "Anonymized case studies only (hedge fund $100-500M AUM, APAC hedge fund $5-10B AUM, pension and asset owner), Exabel homepage 2026-07-20; no named funds"
asset_classes: [equities]
data_types: [alternative-data, kpis]
delivery: [web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Alt-data analytics platform since 2016, LSEG-backed, now BattleFin-owned; only anonymized buy-side case studies.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Alternative-data discovery, integration and analytics platform that maps third-party datasets to listed companies and fundamental KPIs for investment teams.

## Data & coverage

- Catalog of 60+ pre-mapped datasets at the BattleFin acquisition (2024-12-17); the homepage (retrieved 2026-07-20) says 75+ datasets integrated with fundamental KPIs from FactSet and Visible Alpha. These are company-stated figures.
- Users can onboard proprietary data; the platform adds models, dashboards and KPI prediction built by Exabel's data science team.
- Datasets are mapped down to ticker level per the company. Per-dataset history depth and point-in-time handling: unverified.

## Delivery & access

- Web platform. An "Import Jobs" feature (announced 2022-07-18) connects to a customer's Snowflake warehouse to schedule dataset imports.
- Whether an API or Python SDK is offered: unverified (not found in cached sources). Pricing page returned 404 on 2026-12-11; search snippets mention "Plans" and a subscription model, so pricing_model is only partly sourced (the homepage lists customizable Plans).

## AI readiness

Company describes AI-driven KPI prediction (2024-12-17 release). MCP server, LLM licence terms and redistribution terms: unverified.

## Traction

Four anonymized case studies on the homepage (hedge fund $100-500M AUM; European pension fund $500B+; APAC hedge fund $5-10B; global asset owner $300B+), retrieved 2026-07-20. BattleFin claims 300+ customers combined across both businesses. No named fund found.

## Position

Positioned as the analytics layer for alt-data buyers and a pre-sales visualization tool for data vendors, now paired with BattleFin's discovery and events business. It is a platform rather than a primary data source: the datasets come from third-party vendors. Compare with other entries in [Alternative Data](../categories/alternative-data.md).

## Flags

- Acquisition by BattleFin Group is sourced to Exabel's own blog and About page (both company sources); seed sheet claim confirmed by those, with coverage by Hedge Fund Alpha and DBTA reported in the cached traction note. Terms undisclosed.
- Dataset counts differ by source (60+ in 2024-12, 75+ on 2026-07 homepage); treat as company claims.

## Sources

- [exabel-battlefin-release](../../raw/sources/2026-12-11-exabel-battlefin-release.md) (retrieved 2026-12-11)
- [exabel-snowflake-import](../../raw/sources/2026-12-11-exabel-snowflake-import.md) (retrieved 2026-12-11)
- [exabel-battlefin-acquisition](../../raw/sources/2026-07-20-exabel-battlefin-acquisition.md) (retrieved 2026-07-20; imported 2026-12-11)
- [exabel-homepage](../../raw/sources/2026-07-20-exabel-homepage.md) (retrieved 2026-07-20; imported 2026-12-11)
- [exabel-traction](../../raw/sources/2026-07-28-exabel-traction.md) (retrieved 2026-07-28; imported 2026-12-11)

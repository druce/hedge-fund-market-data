---
name: S3 Partners
slug: s3-partners
kind: vendor
aka: []
website: https://s3partners.com/
company: null
parent_page: null
categories: [securities-lending-flows]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: unverified
hq: "New York, NY (590 Madison Ave)"
funding: unverified
hf_traction: "Company claim: 500+ financial firms incl. hedge funds, asset managers, pensions, banks; no named customers (s3partners.com, 2026-12-11)"
asset_classes: [equities]
data_types: [short-interest, securities-lending, positioning, alternative-data]
delivery: [api, flat-files-sftp, terminal-desktop, web-app, excel-add-in, cloud-share]
history_depth: unverified
latency: [eod]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [bloomberg, factset, lseg, snowflake-marketplace]
direct: "true"
rating: 4
rating_note: Bloomberg Data License source plus FactSet/LSEG channels; 500+ firms claimed, no named customers
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Short interest, securities-finance and long/short positioning data provider, with web analytics and securities-finance workflow tools. S3 Partners is based in New York; Bob Sloan is named as founder and managing partner ([source](../../raw/sources/2026-12-11-s3-partners-sft-interview.md)).

## Data & coverage

Per the vendor's site (company claims, 2026-12-11; [source](../../raw/sources/2026-12-11-s3-partners-homepage.md)):

- Short Interest: daily, 65K+ securities globally, built from regulatory and exchange feeds from 100+ countries.
- Long Interest: weekly projections, 37K+ equities. MAP: daily cohort-level long positioning, 47K+ equities, holdings segmented across 2,500+ hedge fund managers in 11 cohorts.
- Disclosures: regulatory short-position filings.
- Analytics: Crowded Score and Squeeze Risk, financing rates, utilization, days-to-cover. The Bloomberg release cites 62,000+ securities and point-in-time and revised data feeds ([source](../../raw/sources/2026-12-11-bloomberg-s3-data-license.md)).

History depth: unverified (a FactSet page reportedly says 2015; not opened).

## Delivery & access

SFTP, REST API, and the Black Pro web app. Channels named on the vendor site: Bloomberg (Terminal, Yellow Key functions, BQL), Snowflake, AWS, Goldman Sachs Marquee, FactSet, LSEG, SS&C Eze, Omega Point. Bloomberg Data License (Per Security), BQL in Excel and BQuant were announced 2025-09-16. Workflow platforms: Blacklight, Blackwire, Blackline, Locates. Pricing is not published; enterprise pricing via sales. Redistribution terms unverified.

## AI readiness

Unverified. No MCP server or LLM-use terms found.

## Traction

The site claims 500+ financial firms across buy-side and sell-side; no customers are named. Bloomberg's decision to carry the data via Data License (2025-09) is the strongest external evidence found. Press (e.g. Reuters, per a search summary) has quoted S3 on short interest in 2021; not opened.

## Position

Independent short-interest and securities-finance data provider, sold direct and through several aggregators ([Bloomberg](bloomberg.md), [FactSet](factset.md), [LSEG](lseg.md), Snowflake Marketplace). Competes in [Securities Lending, Short Interest & Fund Flows](../categories/securities-lending-flows.md) with [S&P Global Securities Finance](sp-global-securities-finance.md), [EquiLend DataLend](equilend-datalend.md) and [ORTEX](ortex.md).

## Flags

- Ownership: seed sheet says "Independent (private)"; no ownership source found. Status `independent` rests on that seed note and the absence of an acquirer in sources.
- Founding year not stated in any cached source ("20+ years of experience" on the site).
- No named hedge-fund customers.
- FactSet history-depth claim seen only in a search snippet.

## Sources

- [S3 Partners homepage](../../raw/sources/2026-12-11-s3-partners-homepage.md) (retrieved 2026-12-11)
- [Securities Finance Times on Bloomberg Data License](../../raw/sources/2026-12-11-s3-partners-sft-interview.md) (retrieved 2026-12-11)
- [S3 on Bloomberg Data License release](../../raw/sources/2026-12-11-bloomberg-s3-data-license.md) (retrieved 2026-12-11)

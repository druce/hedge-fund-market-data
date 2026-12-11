---
name: Dataminr
slug: dataminr
kind: vendor
aka: []
website: https://www.dataminr.com/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: institutional-newswires
listed: true
status: independent
ownership_note: Private. Agreed to acquire ThreatConnect (announced 2025-10-21, $290M); close not confirmed from a primary source
verify_after: null
founded: 2009 (Wikipedia)
hq: New York, NY
funding: '2025: $85M (Mar), $100M convertible debt (Apr), $300M financing led by Fortress and NightDragon (Sep); valuation undisclosed'
hf_traction: 'IBTimes 2016-08: unnamed finance clients receive alerts (Chipotle example); no named funds found'
asset_classes: [multi-asset]
data_types: [news, event-calendar]
delivery: [api, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Established real-time event-alert vendor with large enterprise/government base; named hedge-fund use not found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Real-time event-detection and alerting service that scans public data (social posts, news, images, video, sensor data) and pushes AI-generated alerts on breaking events, sold to government, corporate security, newsrooms and financial services. Per its press release (2025-10-21) it is a private New York company; it also sells a cyber-defense line and agreed to acquire ThreatConnect (see Flags).

## Data & coverage

Company says it processes over 1M public data sources, text in 150+ languages plus images, video, sound and sensor data. The financial-services page lists three uses: market-moving events, commodities and supply-chain disruption, and corporate risk/cyber events. It states it does not provide a sentiment score (IBTimes, 2016-17). History depth and point-in-time: unverified. See [sources](../../raw/sources/2026-12-11-dataminr-financial-services.md).

## Delivery & access

Vendor describes API integration: filter by topic, event type, company, entity or geography, or ingest the full stream. Alerts carry entity tags and locations that clients can join to tickers, LEIs/ISINs and contract codes. Customer portfolios stay in the client's environment. Dataminr Pulse is listed on AWS Marketplace (announced 2022-09) ([source](../../raw/sources/2026-12-11-dataminr-buyside-and-marketplace.md)). No Bloomberg, FactSet, LSEG or Snowflake distribution found, so `available_via` is empty. Pricing is by contract; no public price. No quantified latency published, so `latency` is unverified.

## AI readiness

Company cites 50+ proprietary LLMs and multi-modal, generative and agentic AI in its own pipeline. Licence terms on customer use of alerts in LLMs or training: unverified. No MCP server found.

## Traction

- Company claim: 100+ US government agencies, 20+ international governments, two-thirds of the Fortune 50 (2025-10-21 release). Not finance-specific.
- IBTimes (2016-08, updated 2017-07): finance clients receive alerts; none named. Financial-services page names no customers (2026-12-11).
- Funding in 2025 recorded, not scored: $85M (March), $100M convertible debt (April), $300M (September), per [company and press sources](../../raw/sources/2026-12-11-dataminr-company-funding-ma.md).

## Position

Event-intelligence feed rather than a sentiment or news-analytics product: it competes with newswires and social-signal vendors in the [News & Sentiment](../categories/news-sentiment.md) category on speed of detection, and increasingly sells to security and cyber buyers. Finance is one segment of several.

## Flags

- ThreatConnect: Dataminr announced intent to acquire on 2025-10-21 ($290M). A GovConWire headline says it closed, but no primary close source was opened. Does not change Dataminr's own status; verify close date.
- Seed sheet (2026-12-11) said "Independent (private)": consistent with the press release.
- Named hedge-fund customers not found; the traction evidence is old (2016-17).
- Latency, history depth, redistribution and AI terms not published on pages reached.

## Sources

- [Financial services offering and product pages](../../raw/sources/2026-12-11-dataminr-financial-services.md) (retrieved 2026-12-11)
- [Company, funding and ThreatConnect](../../raw/sources/2026-12-11-dataminr-company-funding-ma.md) (retrieved 2026-12-11)
- [Finance-client evidence and AWS Marketplace](../../raw/sources/2026-12-11-dataminr-buyside-and-marketplace.md) (retrieved 2026-12-11)

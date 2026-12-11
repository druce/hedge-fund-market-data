---
name: SEC EDGAR APIs
slug: sec-edgar-apis
kind: vendor
aka: [SEC EDGAR APIs (data.sec.gov)]
website: https://www.sec.gov/page/sec-api-documentation
company: "U.S. Securities and Exchange Commission"
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: unverified
hq: "Washington, DC, USA"
funding: public-good
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, fundamentals, ownership-holdings, insider-transactions]
delivery: [api, flat-files-sftp]
history_depth: "Submissions API: at least one year or 1,000 most recent filings per entity, older in extra files; XBRL depth unverified"
latency: [real-time]
point_in_time: partial
pricing_model: [free]
free_tier: "Fully free; no API key; about 10 requests per second per user"
redistribution: "derived-data-permitted: sec.gov information may be copied or redistributed without SEC permission; attribution asked; SEC marks protected"
ai_use_terms: "unverified: SEC pages cached are silent on AI use"
available_via: []
direct: "true"
rating: 4
rating_note: Primary source of record for US filings with free real-time XBRL JSON APIs; named fund use not sourced
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Free JSON and bulk-file APIs on data.sec.gov that expose US public-company filing history and XBRL financial facts from the SEC's EDGAR system. Four endpoints are documented: Submissions (filing history per company), companyconcept, companyfacts and frames ([source](../../raw/sources/2026-12-11-sec-edgar-apis-api-docs.md)).

## Data & coverage

- Submissions: filing metadata per entity; holds at least one year or the 1,000 most recent filings, with older filings split into additional files.
- XBRL companyfacts / companyconcept: reported financial facts per company; frames: one fact per entity for a calendar period.
- Which form types, share of filers and XBRL history depth are not stated in the cached sources. Full-text filing retrieval and ownership forms (13F, Forms 3/4/5) live in the wider EDGAR system and are not documented in the cached pages; `data_types` lists them as coverage of EDGAR generally and should be read with that caveat.
- Point in time: filing dates are carried, so as-filed values can be reconstructed; the sources do not describe restatement handling, hence `partial`.

## Delivery & access

- REST JSON APIs on data.sec.gov; no authentication or API key ([source](../../raw/sources/2026-12-11-sec-edgar-apis-api-docs.md)).
- Nightly bulk ZIPs (`companyfacts.zip`, `submissions.zip`, recompiled about 3:00 a.m. ET), recommended by the SEC for large pulls.
- Fair-access guideline of no more than 10 requests per second per user across all machines; unclassified crawlers not allowed and IPs may be blocked ([source](../../raw/sources/2026-12-11-sec-edgar-apis-access-terms.md)).
- No SEC technical support for scripted downloads. No aggregator carriage was examined; many commercial vendors repackage EDGAR (see [SEC Filings & Ownership](../categories/sec-filings-ownership.md)).

## AI readiness

Machine-readable JSON with no key, which suits agent and RAG pipelines. The cached SEC pages say nothing about AI use or training; they say sec.gov information may be copied or redistributed without permission, with attribution requested and SEC marks protected ([source](../../raw/sources/2026-12-11-sec-edgar-apis-access-terms.md)). No official MCP server was found in the sources.

## Traction

Unverified. No named hedge-fund or asset-manager use is in the cached sources. A search surfaced a 2018 preliminary academic paper mapping hedge-fund IP addresses to EDGAR downloads; it was seen only as a snippet and is not cited.

## Position

The free source of record for US filings; commercial vendors in the category add normalization, search, alerts and history on top of it. Latency is stated as under a second for Submissions and under a minute for XBRL, with possible delays at peak filing times (SEC statement, as of 2026-12-11).

## Flags

- Rating 4 rests on source-of-record status and universal use as an upstream; buy-side use itself is unverified (judgment, 2026-12-11).
- `data_types` beyond filings and XBRL fundamentals reflect EDGAR generally, not the API pages cached; ownership-form and 13F access via these APIs is unverified.
- Seed sheet said "Government (free)"; consistent with sources.
- Rate-limit and policy text "may change" per the SEC.

## Sources

- [EDGAR APIs documentation](../../raw/sources/2026-12-11-sec-edgar-apis-api-docs.md) (retrieved 2026-12-11)
- [Fair access and reuse terms](../../raw/sources/2026-12-11-sec-edgar-apis-access-terms.md) (retrieved 2026-12-11)

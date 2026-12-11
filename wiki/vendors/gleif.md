---
name: GLEIF
slug: gleif
kind: vendor
aka: [GLEIF (LEI)]
website: https://www.gleif.org/
company: null
parent_page: null
categories: [reference-data]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: 2014
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [entity-data, reference-data]
delivery: [api, flat-files-sftp, mcp-server, web-app]
history_depth: "daily concatenated files archived; depth beyond 2026-12-05 not checked"
latency: [periodic]
point_in_time: unverified
pricing_model: [free]
free_tier: "All data and API access free (LEI Data Terms of Use, 2026-12-11)"
redistribution: derived-data-permitted
ai_use_terms: "permitted: data is CC0; restricted: chatbot outputs may not train AI/ML without written permission"
available_via: []
direct: "true"
rating: 4
rating_note: "Global source of record for LEIs, 3.1M+ active; free CC0; used for fund and counterparty identification; direct HF use not sourced"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Non-profit operator of the Global LEI System: a free, open directory of Legal Entity Identifiers (LEIs) and the reference data behind them (who is who, and who owns whom). GLEIF was established by the Financial Stability Board in June 2014 and is overseen by the Regulatory Oversight Committee of regulators from more than 50 countries ([source](../../raw/sources/2026-12-11-gleif-about-and-access.md)).

## Data & coverage

- Level 1 ("who is who"): entity reference data per LEI. Level 2 ("who owns whom"): parent/child relationship records and reporting exceptions ([source](../../raw/sources/2026-12-11-gleif-about-and-access.md)).
- Scale: over 3.1 million active LEIs and over 3.35 million in total including retired, as of the Q2 2026 report (2026-07-23). Over 159,000 legal entities report fund relationships (funds, sub-funds, feeders) ([source](../../raw/sources/2026-12-11-gleif-lei-numbers-q2-2026.md)).
- The API exposes mapped identifiers such as BIC and ISIN ([source](../../raw/sources/2026-12-11-gleif-about-and-access.md)). Whether the mapping covers all securities: unverified.
- Not a pricing, fundamentals or ownership-holdings source. It identifies entities and their accounting-consolidation parents only.

## Delivery & access

- Web search, a REST API with full-text and fuzzy search, and daily concatenated ZIP files (Level 1, Level 2 relationships, reporting exceptions) ([source](../../raw/sources/2026-12-11-gleif-about-and-access.md)).
- Cost: free. Data is CC0 per the LEI Data Terms of Use ([source](../../raw/sources/2026-12-11-gleif-terms-and-ai.md)).
- API rate limits and authentication: unverified (not shown in the fetched text).
- Commercial vendors repackage LEI data inside their own reference-data products; which ones, and how: unverified. No `available_via` channel is claimed.
- Terms bar access through anything other than the official Access Service and carry a CHF 100,000 liquidated-damages clause for non-compliance; Swiss law, Basel courts.

## AI readiness

- Data is CC0, so there is no licence barrier to LLM or RAG use of the LEI records themselves.
- GLEIF AI Terms of Use cover its chatbot and "GLEIF Model Context Protocol (MCP) servers". Section 6.2 bars using chatbot outputs to develop, train or improve AI/ML systems without written permission. This clause is about chatbot outputs, not the CC0 data ([source](../../raw/sources/2026-12-11-gleif-terms-and-ai.md)).
- A search summary says GLEIF publishes two MCP servers (API connector, LEI statistics connector); the vendor page itself could not be fetched, so treat as a lead. Community MCP wrappers around the API also exist (third party, not GLEIF).

## Traction

- Adoption is regulatory: for example India's March 2026 RBI direction making LEI compulsory for regulated participants, Chilean FX and derivatives reporting, and EU DORA-driven growth in the Baltics (Q2 2026 report) ([source](../../raw/sources/2026-12-11-gleif-lei-numbers-q2-2026.md)).
- Named hedge-fund or asset-manager users of GLEIF data directly: unverified.

## Position

A source of record rather than a vendor. For a hedge fund the practical use is entity matching, counterparty and fund identification, and parent/child roll-ups, usually consumed free from GLEIF or through a reference-data vendor's cleaned copy. Category peers are in [Reference Data](../categories/reference-data.md).

## Flags

- Per the seed sheet (2026-12-11): "Non-profit (free)". Confirmed as not-for-profit and free ([source](../../raw/sources/2026-12-11-gleif-terms-and-ai.md)).
- HQ, legal form and funding model were not stated on the pages fetched; left `unverified`. The terms name Basel courts as jurisdiction, which is not proof of HQ.
- The 2025 annual report PDF could not be text-extracted; funding and financials are unsourced.
- `hf_traction` unverified; rating rests on source-of-record status and scale.

## Sources

- [About, access and API](../../raw/sources/2026-12-11-gleif-about-and-access.md) (retrieved 2026-12-11)
- [LEI Data and AI Terms of Use](../../raw/sources/2026-12-11-gleif-terms-and-ai.md) (retrieved 2026-12-11)
- [LEI in Numbers, Q2 2026](../../raw/sources/2026-12-11-gleif-lei-numbers-q2-2026.md) (retrieved 2026-12-11)

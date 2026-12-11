---
name: Captide
slug: captide
kind: vendor
aka: [Captide (ModelML)]
website: https://www.captide.ai/
company: "Model ML"
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: acquired-pending
ownership_note: "Model ML announced the acquisition 2026-02-12; terms undisclosed; no closing date stated in the release."
verify_after: 2027-03-11
founded: "2024 (per Business Wire release, 2026-02-12)"
hq: unverified
funding: "none found for Captide as a standalone company; acquirer Model ML raised a $75m Series A (2025-11 per release)"
hf_traction: "Homepage cites analysts at J.P. Morgan, UBS, Deutsche Bank, Amundi, Goldman Sachs, HSBC (testimonials/logos, company claim, 2026-12-11); no named hedge funds"
asset_classes: [equities]
data_types: [filings, transcripts, research-search, ai-research]
delivery: [api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: "Usage data not used to train or fine-tune models (company statement, 2026-12-11)"
available_via: []
direct: unverified
rating: 2
rating_note: "Real filings-to-LLM API, bought by Model ML 2026-02; only bank/consultancy names cited, no named hedge funds, no public pricing."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

API platform that converts global corporate filings, transcripts and disclosures into LLM-ready Markdown and answers natural-language queries over them with source traceability. Founded 2024 by Maurits Brinkman and Miquel Trafi Ruiz; Model ML, a London-born AI workflow builder for financial services, announced the acquisition on 2026-02-12 ([press release](../../raw/sources/2026-12-11-captide-press-release.md)).

## Data & coverage

Company claims as of 2026-12-11: 25K+ tickers, 60+ countries, 7.5M+ files, covering 10-K, 10-Q, 8-K, 20-F, 6-K, DEF 14A, earnings transcripts, press releases and merger notices ([homepage](../../raw/sources/2026-12-11-captide-homepage.md)). Earlier figures differ: 2.5M+ documents and 1 billion embeddings in the 2026-02-12 release; 2.5M+ filings across 14K+ tickers and 25+ markets on the 2026-07-20 homepage ([homepage snapshot](../../raw/sources/2026-07-20-captide-homepage.md)). History depth, point-in-time handling and latency are unverified.

## Delivery & access

Documents API (filings as structured Markdown), agent-response API, structured JSON output with source links, streaming of Markdown chunks and an SDK (company statement, 2026-12-11). A `captidejs` package exists on GitHub per a search snapshot ([search snapshot](../../raw/sources/2026-07-20-captide-search-snapshot.md)). Dedicated single-tenant and self-hosted deployments are offered. Pricing and free tier are not published (demo and API-key request only). No aggregator channel found.

## AI readiness

The product is built for LLM and agent consumption. Company statement: usage data is never used to train or fine-tune models. Licence terms on redistribution and downstream AI use are unverified.

## Traction

Homepage testimonials and logos cite analysts at J.P. Morgan, UBS, Deutsche Bank, Amundi, Goldman Sachs, HSBC, BCG, Chicago Booth and NYU (company claim, 2026-12-11). The press release names client types only: Big 4 firms, consultancies and top-tier financial institutions. No named hedge-fund customers found.

## Position

Small, young entrant in the filings-to-LLM niche, now part of Model ML's agent/workflow product. Overlaps with [Daloopa](daloopa.md) and [Financial Datasets](financial-datasets.md) on AI-ready fundamentals and filings; see [SEC Filings & Ownership](../categories/sec-filings-ownership.md). Whether it remains sold as a standalone API after the acquisition is unverified.

## Flags

- Announced, not confirmed closed: the 2026-02-12 release says Model ML "announced the acquisition" and gives no closing date or terms, so status is `acquired-pending` until a close is sourced. A seed-sheet note ("Acquired by Model ML (2026-02)") is consistent with the release.
- Date discrepancy: a pulse2.com article dates the announcement 2026-02-17; the Business Wire release is dated 2026-02-12 (used here) ([acquisition article](../../raw/sources/2026-07-20-captide-acquisition.md)).
- Coverage figures differ across dates (see Data & coverage); all are company claims.
- HQ unverified.

## Sources

- [press release](../../raw/sources/2026-12-11-captide-press-release.md) (retrieved 2026-12-11)
- [homepage](../../raw/sources/2026-12-11-captide-homepage.md) (retrieved 2026-12-11)
- [captide-acquisition](../../raw/sources/2026-07-20-captide-acquisition.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [captide-homepage](../../raw/sources/2026-07-20-captide-homepage.md) (retrieved 2026-07-20; imported)
- [captide-search-snapshot](../../raw/sources/2026-07-20-captide-search-snapshot.md) (retrieved 2026-07-20; imported)

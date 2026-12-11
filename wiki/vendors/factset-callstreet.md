---
name: FactSet CallStreet
slug: factset-callstreet
kind: product
aka: [FactSet CallStreet (transcripts)]
website: https://www.factset.com
company: FactSet
parent_page: factset
categories: [transcripts-research-search]
subcategory: null
listed: true
status: subsidiary
ownership_note: null
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [unverified]
data_types: [unverified]
delivery: [api]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: FactSet-owned transcript and events feeds; scale and buy-side use not documented in opened sources, so mid tier
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Corporate events and earnings-call transcript content sold by [FactSet](factset.md) under the CallStreet name, delivered through FactSet's Documents Distributor feeds and platform. It includes a near-real-time transcripts API for earnings calls and company events ([source](../../raw/sources/2026-12-11-factset-callstreet-near-real-time-transcripts.md)). Search-result leads (not opened) say FactSet bought CallStreet in 2004 and that coverage began in 2000 for events and 2003 for transcripts; see Flags.

## Data & coverage

Transcripts and event data for earnings calls and company events ([source](../../raw/sources/2026-12-11-factset-callstreet-near-real-time-transcripts.md)). Number of companies, languages and history depth: unverified. Search summaries cite history from 2000 (events) and 2003 (transcripts) and about 10,000 companies with transcripts; these are not confirmed from an opened page ([leads](../../raw/sources/2026-12-11-factset-callstreet-search-leads.md)).

## Delivery & access

- Near-real-time Transcripts API: a live feed of XML messages ([source](../../raw/sources/2026-12-11-factset-callstreet-near-real-time-transcripts.md)).
- Other Documents Distributor feeds (historical XML, audio) appear in search results only; unverified.
- Also reachable through the FactSet platform; see [FactSet](factset.md).

## AI readiness

FactSet states the near-real-time API processes speech "within seconds of the words leaving the speaker's mouth" and the XML output can be analyzed for sentiment (company claim, retrieved 2026-12-11). Licence terms for LLM use, training or RAG: unverified. A "Transcript Assistant" using generative AI is mentioned in search results only.

## Traction

Unverified. No named buy-side customers found in opened sources. Parent-level evidence of hedge-fund clients is on the [FactSet](factset.md) page.

## Position

Transcript source owned by a platform vendor, so it competes with transcript offerings from [Bloomberg](bloomberg.md) and other aggregators; no comparison could be sourced. Whether CallStreet is sold standalone or only with FactSet: unverified.

## Flags

- Ownership (`company`, `parent_page`) still from the curator's parent map: no opened primary source confirms FactSet owns CallStreet today. A CB Insights summary (not opened) says FactSet acquired CallStreet in May 2004; no FactSet primary release found. Status `subsidiary` rests on the near-real-time API being listed under FactSet's Documents Distributor "CallStreet Events" catalog.
- Per the seed sheet (2026-12-11): "Product of FactSet (NYSE: FDS)". Parent listing confirmed on the [FactSet](factset.md) page.
- Coverage counts and history dates are search-summary leads only; primary FactSet pages returned 403/404.
- Pricing, free tier, redistribution terms and customers: unverified.

## Sources

- [Near-real-time transcripts API listing](../../raw/sources/2026-12-11-factset-callstreet-near-real-time-transcripts.md) (retrieved 2026-12-11)
- [Search-result leads (unverified)](../../raw/sources/2026-12-11-factset-callstreet-search-leads.md) (retrieved 2026-12-11)

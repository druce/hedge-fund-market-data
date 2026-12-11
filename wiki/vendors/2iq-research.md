---
name: 2iQ Research
slug: 2iq-research
kind: vendor
aka: []
website: https://www.2iqresearch.com
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: independent
ownership_note: "Ownership unverified; no parent or acquirer found as of 2026-12-11."
verify_after: null
founded: 2002
hq: "Frankfurt am Main, Germany (per search-result company profile; not on the vendor site)"
funding: unverified
hf_traction: "Company claim, unnamed: top hedge funds, quant PMs and asset managers (vendor site, 2026-12-11); no named funds found"
asset_classes: [equities]
data_types: [insider-transactions]
delivery: [api, flat-files-sftp, cloud-share]
history_depth: "Trade dates from 1988-08-08 on WRDS; AWS listing: avg 12 years, origination 2013-09-02"
latency: [intraday]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: "3-month evaluation subscription on AWS Data Exchange (listing also says free of charge; conflicting)"
redistribution: unverified
ai_use_terms: unverified
available_via: [crsp-wrds]
direct: "true"
rating: 2
rating_note: Niche insider-transaction feed, 60k+ stocks, on WRDS and AWS; buy-side use claimed but no named funds.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Global insider-transaction data feed and analytics provider, founded in 2002 in Frankfurt (company claim). It sells a data feed and an insider-transaction model with predictive scores to quantitative investors, plus customized research and watchlist alerts to fundamental investors ([website](../../raw/sources/2026-12-11-2iq-research-website.md)).

## Data & coverage

- Insider transactions only. Vendor claim: over 60,000 stocks; the AWS listing says 60,000+ stocks across 50 countries and over 10 million transactions by over 500,000 executives and directors ([AWS listing](../../raw/sources/2026-12-11-2iq-research-aws-marketplace.md)).
- Record fields on WRDS: insider name, position, transaction date and type, shares, price. WRDS coverage starts at trade date 1988-08-08 ([WRDS](../../raw/sources/2026-12-11-2iq-research-wrds.md)); the AWS listing gives an average history of 12 years and a data origination date of 2013-09-02. These differ, so early years should be assumed thin until tested.
- Point-in-time status: the AWS listing says data sets include all historical revisions, but no source states point-in-time handling, so `unverified`.

## Delivery & access

- Direct: data feed and API per the vendor site; annual-refresh extract on WRDS (as of 2026-05-29); AWS Data Exchange as .csv in S3 objects, listed as intraday update, sold via BattleFin.
- The vendor lists Bloomberg, FactSet, Liquidnet, FIS, Verus and WRDS as partners; only WRDS and AWS/BattleFin distribution are evidenced in cached sources. See [CRSP / WRDS](crsp-wrds.md).
- Pricing: production access is customized per client; evaluation subscription offered on AWS (conflicting wording on whether free indefinitely).

## AI readiness

Unverified. No licence or terms page on LLM, RAG or training use found. Delivered as structured files and API, which suits programmatic use, but terms are unknown.

## Traction

- Vendor claims top hedge funds, quant portfolio managers and asset managers as customers, with no names (2026-12-11).
- Distribution through WRDS (academic) and AWS Data Exchange is documented. No named hedge-fund customers found.

## Position

Specialist alternative to filings-derived insider data in [SEC Filings, Ownership & Regulatory Data](../categories/sec-filings-ownership.md); differentiator is global (non-US) coverage and a predictive-score model. Scale and buy-side use are only partly evidenced, hence a tier 2 rating.

## Flags

- Per the seed sheet (2026-12-11): "Independent (ownership unverified); URL unverified". URL now confirmed (vendor site fetched 2026-12-11); ownership still unsourced.
- HQ (Frankfurt) comes from a search-result company profile, not a cached primary source; treat as unverified.
- Contradiction: WRDS coverage from 1988 vs AWS listing average 12 years / origination 2013; AWS pricing text internally inconsistent.
- Vendor site subpages (about, data-feed) returned 404; no pricing, terms or named customers found.

## Sources

- [Vendor website](../../raw/sources/2026-12-11-2iq-research-website.md) (retrieved 2026-12-11)
- [WRDS vendor page](../../raw/sources/2026-12-11-2iq-research-wrds.md) (retrieved 2026-12-11)
- [AWS Marketplace listing](../../raw/sources/2026-12-11-2iq-research-aws-marketplace.md) (retrieved 2026-12-11)

---
name: FINRA TRACE
slug: finra-trace
kind: vendor
aka: []
website: https://www.finra.org/filing-reporting/trace
company: null
parent_page: null
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: public-good
ownership_note: null
verify_after: null
founded: "unverified"
hq: unverified
funding: n/a (public-good)
hf_traction: unverified
asset_classes: [corporate-bonds, govt-bonds, structured-credit]
data_types: [trade-reporting, prices-realtime, prices-historical]
delivery: [streaming-feed, flat-files-sftp, api, web-app]
history_depth: "Corporate bond trades from TRACE's July 2002 launch (per WRDS); public historic files delayed 6 months (corporate/agency), 18 months (securitized), 36 months (academic) under Rule 7730"
latency: [real-time, delayed, eod]
point_in_time: unverified
pricing_model: [subscription, free]
free_tier: "Delayed display and aggregate statistics no charge; non-professional real-time no charge (Rule 7730); personal non-commercial display no charge (per pricing page, undated)"
redistribution: "redistribution-licensed: vendor agreement required; retransmission vendor feed $1,500 per month per data set; enhanced historic redistribution $1 per CUSIP per year capped $1,000 (pricing page) though Rule 7730 text says bulk redistribution of standard historic data is not permitted; academic data not redistributable"
ai_use_terms: "unverified: no AI/LLM clause found in the fee schedule or rules; agreements not reviewed"
available_via: [crsp-wrds]
direct: "true"
rating: 3
rating_note: "SRO source of record for US bond trades, but no named hedge-fund users in cached sources, so hf_traction unverified caps at 3."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Post-trade reporting and dissemination system for over-the-counter US bond trades, run by FINRA, the self-regulatory organization for broker-dealers. Member firms must report trades in eligible fixed income securities, and FINRA sells and disseminates the resulting transaction data to vendors, terminals, institutions and academics. It is the public source of record for US corporate bond prints that evaluated-pricing vendors and TCA providers build on.

## Data & coverage

- **Securities reported:** corporate bonds; US Treasuries, agency debt and agency MBS; asset-backed and securitized products (CMOs, specified pools, SBA-backed ABS); USD-denominated foreign sovereign debt (reporting adopted 2022); Rule 144A and hybrid securities ([data products](../../raw/sources/2026-12-11-finra-trace-data-products.md)).
- **What is disseminated differs from what is reported** ([Rule 6750](../../raw/sources/2026-12-11-finra-trace-rules-7730-6750.md)): transactions in TRACE-eligible securities are disseminated "immediately upon receipt of the transaction report", including 144A trades. Exceptions: CMBS and CDOs are not disseminated; certain CMOs appear only in weekly/monthly aggregates; for Treasuries only on-the-run nominal coupons are disseminated, end of day, and other Treasuries appear only as aggregate statistics.
- **Fields and size caps:** not covered by the cached sources (dissemination caps on large corporate trades are not stated there): unverified.
- **History:** historic files are delayed at least six months (corporate, agency), 18 months (securitized) and 36 months (academic) per Rule 7730. WRDS describes TRACE as introduced July 2002, with over 30,000 securities and over 99% of US corporate bond activity (WRDS's own description).
- **Point in time:** unverified.

## Delivery & access

Direct from FINRA under written agreements; fee schedule per the [pricing page](../../raw/sources/2026-12-11-finra-trace-pricing.md) (undated; monthly charges subject to change; charges per data set):

| Product | Fee |
|---|---|
| Real-time data feed / retransmission vendor feed | $1,500 per month (vendor agreement required); delayed vendor feed no charge |
| Real-time display | $60 per professional user; $7,500 enterprise license (unlimited internal use, multiple vendors); non-commercial personal use free |
| Enhanced Historic TRACE (delayed) | $2,000 set-up, $2,000 per year; redistribution $1 per CUSIP per year, capped $1,000 |
| Academic Corporate Bond TRACE (36-month delay) | $500 set-up, $500 per year; no redistribution; higher-education institutions only |
| End-of-day transaction file / activity report | $750 each |
| Snapshot | $250 real-time (one price per security per day) |
| Aggregate statistics, FINRA-Bloomberg active bond indices | free, end of day |

"Delayed" means use more than four hours after FINRA disseminates. Delivery is by feed/FTP, files, and display applications; FINRA's data page says market reports and statistics are also available via API at developer.finra.org. A web [Fixed Income Data](../../raw/sources/2026-12-11-finra-trace-data-products.md) site offers search and aggregate reports under a user agreement. The cached sources do not describe the API's endpoints or whether transaction-level data is available through it: unverified.

Via aggregators: WRDS (see [CRSP / WRDS](crsp-wrds.md)) carries the standard and Enhanced TRACE datasets, updated quarterly (WRDS listing). Most buyers consume TRACE through terminals and pricing vendors that hold retransmission agreements; FINRA publishes a vendor list, not cached here.

## AI readiness

No AI or LLM clause was found in the fee schedule or Rule 7730; vendor, historic and academic agreements were not reviewed. Rule 7730 restricts redistribution (academic data cannot be redistributed; vendor feeds may not drive displays that let users see individual transaction prices), which would constrain feeding raw prints into a shared or external AI product. Legal review of the agreement is needed before use in agents or model training. Unverified.

## Traction

TRACE is mandatory reporting, so coverage of reportable US bond trades is by regulation. WRDS carries it for academic research. No named hedge-fund or asset-manager subscribers appear in the cached sources: `hf_traction` stays unverified. FINRA publishes a list of retransmission vendors (not cached).

## Position

The authoritative public source for US corporate bond trade prints, and cheap relative to terminals ($1,500 per month feed, $60 per display user, or $7,500 enterprise license). Limits for a fund: Treasuries are mostly aggregate or end-of-day only, CMBS/CDO and many CMO prints are not disseminated, redistribution is restricted, and you must build normalisation, cleaning and matching to reference data yourself. Most funds will take TRACE embedded in [Bloomberg](bloomberg.md) or another vendor's service and buy direct for custom research, TCA or academic use. Compare with the other vendors in [Fixed Income Pricing](../categories/fixed-income-pricing.md).

## Flags

- Per the seed sheet (2026-12-11): "Non-profit / SRO (free and fee-based feeds)". Consistent with the pricing page: some products free, others fee-based.
- **Contradiction:** the pricing page lists a $1 per CUSIP redistribution fee for Enhanced Historic data, while Rule 7730 text states bulk redistribution of standard historic data is not permitted (qualifying tax-exempt organizations may). Possibly different tiers; confirm with FINRA.
- The pricing page is undated; fees may have changed.
- Rating held at 3 by the `hf_traction: unverified` rule; on market-structure salience it would otherwise rank at the top of the category. Curator may wish to source named buy-side users.
- Treasury dissemination rules and any 2026 changes (for example the new Allocations field effective 2026-06-08, per a FINRA technical notice seen in search only) were not cached.

## Sources

- [Pricing page](../../raw/sources/2026-12-11-finra-trace-pricing.md) (retrieved 2026-12-11)
- [Rules 7730 and 6750](../../raw/sources/2026-12-11-finra-trace-rules-7730-6750.md) (retrieved 2026-12-11)
- [Data products and coverage](../../raw/sources/2026-12-11-finra-trace-data-products.md) (retrieved 2026-12-11)

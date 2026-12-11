---
name: Verity
slug: verity
kind: vendor
aka: [Verity (VerityData / InsiderScore / VerityRMS)]
website: https://www.verityplatform.com
company: "TMX Group"
parent_page: tmx-group
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: acquired
ownership_note: "TMX Group (via TMX Datalinx) announced 2025-10-01 it has acquired Verity from Resurgens Technology Partners; terms undisclosed; no separate close date given"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Clients described as institutional investors incl. top investment firms, unnamed, per TMX release 2025-10-01"
asset_classes: [equities]
data_types: [insider-transactions, ownership-holdings]
delivery: [flat-files-sftp, web-app]
history_depth: "Insider feed from 2003-12; point-in-time samples from 2009 (per feed docs)"
latency: [periodic]
point_in_time: partial
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Established insider-transaction dataset and buy-side RMS, now TMX-owned; named hedge-fund clients not found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Insider-transaction and ownership dataset plus buy-side research management system (VerityData and VerityRMS), owned by TMX Group through TMX Datalinx.

Verity is the combined business formed from MackeyRMS and InsiderScore (history per the web-search summary only; not in a cached source). Products named in the TMX release: VerityRMS, a research management system, and VerityData, datasets and insights focused mainly on public equity filings.

## Data & coverage

- Insider activity, buybacks, executive compensation and institutional holdings are named in the [TMX release](../../raw/sources/2026-12-11-verity-tmx-acquisition.md).
- Insider Transaction Feed ([feed docs](../../raw/sources/2026-12-11-verity-insider-transaction-feed-docs.md)): open-market purchases and sales and option exercise-and-sell; plain exercises excluded from the base file. Proprietary transaction score from +4 to -4; 10b5-1 trades not scored. History from December 2003; transaction fields reliable from 2009-01-01.
- Number of companies and insiders covered: unverified.

## Delivery & access

- Insider feed: daily files (inserts, and edits to earlier rows). Point-in-time delta file with an "as of" column; some fields (sector, market cap, score) are not point-in-time accurate, hence `partial`.
- The docs navigation lists an API and an MCP connector; neither is described on the page read. Unverified.
- Sold directly by Verity/TMX Datalinx; no aggregator channel sourced. Pricing and licence terms: unverified (verityplatform.com returned 403 to fetchers).

## AI readiness

TMX said it will advance AI capabilities in both products. Licence terms on AI/LLM use: unverified. An MCP connector is listed in the feed docs navigation but not confirmed.

## Traction

- Clients described as institutional investors, including top investment firms, unnamed (TMX release, 2025-10-01).
- The 5,000+ client figure is TMX Datalinx's, not Verity's. One web-search summary cited 300+ institutional investors for Verity; not confirmed in a cached source.
- No named hedge-fund customers found.

## Position

Insider-transaction data overlaps with SEC Form 4 data resold by [Financial Datasets](financial-datasets.md) and others, and the free EDGAR filings; Verity's value-add is the scoring, edit tracking and point-in-time files. Part of the TMX Datalinx group alongside [TMX Group](tmx-group.md) products.

## Flags

- Per the seed sheet (2026-12-11): "Acq. by TMX Group (TSX: X) (2025-10)". Confirmed by the TMX release dated 2025-10-01, which says "has acquired"; no separate closing date is given, so `acquired` rests on that wording. Re-check for a closing notice if needed.
- `kind` is vendor but `parent_page` is set to tmx-group; the curator's parent map had deliberately left Verity unmapped. Confirm.
- Founded, HQ (only "US-based") and funding: unverified.

## Sources

- [TMX acquisition](../../raw/sources/2026-12-11-verity-tmx-acquisition.md) (retrieved 2026-12-11)
- [Insider transaction feed docs](../../raw/sources/2026-12-11-verity-insider-transaction-feed-docs.md) (retrieved 2026-12-11)

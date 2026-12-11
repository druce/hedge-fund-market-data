---
name: OpenFIGI
slug: openfigi
kind: vendor
aka: []
website: https://www.openfigi.com/
company: "Bloomberg L.P."
parent_page: null
categories: [reference-data]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Bloomberg is the FIGI Registration Authority; the standard is held by the Object Management Group (nonprofit) under an MIT licence, per OpenFIGI, 2026-12-11."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [multi-asset]
data_types: [reference-data]
delivery: [api, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [free]
free_tier: "Fully free API; free key raises rate limits (2026-12-11)"
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 4
rating_note: Open OMG identifier standard in ISO 20022 code set; ubiquitous symbology utility, but buy-side use not directly evidenced.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Free open-standard instrument identifier registry and mapping service for the Financial Instrument Global Identifier (FIGI), a 12-character ID that stays fixed once assigned. Bloomberg is the Registration Authority and the Object Management Group (OMG) is the standards body ([about and API](../../raw/sources/2026-12-11-openfigi-about-api.md)).

## Data & coverage

- FIGI covers "hundreds of millions" of active and inactive instruments across all asset classes, including loans, crypto, exchange pairs, futures and options, per OpenFIGI's own description (2026-12-11). Third-party counts differ (300M+ vs 1.4B); not reconciled ([OMG adoption](../../raw/sources/2026-12-11-openfigi-omg-adoption.md)).
- Content is identifiers plus Open Symbology metadata; it is not prices or fundamentals. Whether the metadata is point-in-time: unverified.

## Delivery & access

- REST API (v3): mapping of third-party identifiers to FIGI, keyword search, and filter; website lookup. Per-minute limits per key or IP: mapping 25 requests (10 jobs each) without a key, 250 (100 jobs) with a free key; search/filter 5 vs 20 requests ([documentation](../../raw/sources/2026-12-11-openfigi-about-api.md)).
- Bloomberg's own Terminal and [Data License](bloomberg.md) carry FIGI fields; not sourced here, so `available_via` is empty.

## AI readiness

Unverified. The standard is MIT-licensed (per OpenFIGI and WatersTechnology, 2015). The API Terms of Service were not read, so API-use terms for AI or bulk use are unverified.

## Traction

Hedge-fund use is not directly evidenced in cached sources. Institutional adoption signal: OMG adopted FIGI in 2015-12 and it was added to the extended ISO 20022 code set ([OMG adoption](../../raw/sources/2026-12-11-openfigi-omg-adoption.md)).

## Position

Free public-good-style utility within [Reference Data](../categories/reference-data.md) that competes with proprietary identifiers (CUSIP, ISIN, SEDOL) on openness rather than on data depth. Run by Bloomberg as registration authority, so identifier assignment sits with a commercial vendor even though the standard is open.

## Flags

- Per the seed sheet (2026-12-11): "Product of Bloomberg L.P. (private); free". Confirmed in part: Bloomberg is Registration Authority and the API is free; the product is not a Bloomberg subsidiary in the corporate sense. `status: subsidiary` is a closest-fit; curator may prefer `public-good`.
- Possible licence nuance: a secondary source says OMG copyrights the FIGI structure while also calling it unrestricted; not resolved.
- API Terms of Service not read; redistribution terms unverified.

## Sources

- [About and API documentation](../../raw/sources/2026-12-11-openfigi-about-api.md) (retrieved 2026-12-11)
- [OMG adoption of FIGI](../../raw/sources/2026-12-11-openfigi-omg-adoption.md) (retrieved 2026-12-11)

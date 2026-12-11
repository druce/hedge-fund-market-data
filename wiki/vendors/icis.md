---
name: ICIS
slug: icis
kind: product
aka: []
website: https://www.icis.com/
company: RELX
parent_page: relx
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Division of RELX per ICIS press release, 2020-07-13"
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [commodities, futures]
data_types: [commodity-prices, news]
delivery: [api, cloud-share, excel-add-in]
history_depth: unverified
latency: [periodic]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: RELX division; benchmark price reporter in chemicals/energy, ICE-distributed; no named hedge-fund users found
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Commodity price-reporting and market-intelligence service for chemicals, energy and fertilizers, run as a division of [RELX](relx.md). Per its 2020-07-13 press release, ICIS describes itself as "a trusted source of Independent Commodity Intelligence Services for the global energy, petrochemical and fertilizer industries" ([source](../../raw/sources/2026-12-11-icis-relx-ownership.md)). It sells to industrial buyers and sellers first; finance is one listed target sector.

## Data & coverage

- Price assessments, news and analytics for chemicals and energy markets; the DaaS page also lists fertilizers and sustainability areas ([source](../../raw/sources/2026-12-11-icis-daas.md)).
- ICE's catalogue describes the ICIS set as benchmark pricing, market news and analytics for European gas, power and petrochemical markets, geography "Europe | Global", frequency daily, weekly and monthly, history "since 2016" (that is the ICE listing, not ICIS's own history depth) ([source](../../raw/sources/2026-12-11-icis-ice-catalog.md)).
- A RELX fact sheet reportedly cites "over 330 commodity markets"; seen only in a search snippet, so unverified.

## Delivery & access

- Direct: ICIS Data as a Service via API, [Snowflake Marketplace](snowflake-marketplace.md) and an Excel plug-in ([source](../../raw/sources/2026-12-11-icis-daas.md)).
- Via ICE: ICE Connect, ICE Consolidated Feed and ICE Data API ([source](../../raw/sources/2026-12-11-icis-ice-catalog.md)).
- LSEG reportedly carries ICIS content (API, desktop, Excel, FTP/SFTP) per a search snippet; the page itself could not be read, so not recorded as `available_via`.
- Pricing and entitlement terms: unverified.

## AI readiness

Unverified. No licence clause on LLM, RAG or agent use was found. A search snippet mentions "Ask ICIS", a generative-AI assistant launched in 2024 over ICIS news and database content; not confirmed from a primary page.

## Traction

No named hedge-fund or asset-manager customers found (searched 2026-12-11). The DaaS page lists "finance" and "traders" as target sectors without naming customers. Industrial and trading-desk use is indicated by the ICE listing; buy-side adoption is unverified.

## Position

Established price reporting agency in petrochemicals, with a large parent and distribution through ICE and (reportedly) LSEG, which lifts it above a niche vendor. Direct competitors for energy and chemicals pricing include the PRAs that LSEG also carries (Platts, Argus). Buy-side salience is lower than its scale because evidence of fund use is missing.

## Flags

- Ownership: the parent map is now supported by a 2020 press release; a recent RELX document placing ICIS in a segment (the ICIS site reportedly says LexisNexis Risk Solutions) was not obtained. The RELX 2025 20-F text contained no "ICIS" string.
- ICIS pages are behind bot protection; several details come from fetch-tool extractions and search snippets and are marked as such.
- Per the seed sheet (2026-12-11): "Product of RELX (LSE: REL)". Consistent with the press release; `listed: true` kept from the seed (the listing is the parent's).
- Whether the Snowflake Marketplace listing is live was not independently opened; it is stated on the DaaS page.

## Sources

- [ICIS Data as a Service](../../raw/sources/2026-12-11-icis-daas.md) (retrieved 2026-12-11)
- [ICE data catalogue entry](../../raw/sources/2026-12-11-icis-ice-catalog.md) (retrieved 2026-12-11)
- [ICIS/RELX press release](../../raw/sources/2026-12-11-icis-relx-ownership.md) (retrieved 2026-12-11)

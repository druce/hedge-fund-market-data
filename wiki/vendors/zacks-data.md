---
name: Zacks Data
slug: zacks-data
kind: vendor
aka: []
website: https://www.zacks.com/data/
company: null
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: independent
ownership_note: null
verify_after: null
founded: "1978 (Zacks Investment Research; careers page via search result, 2026-12-11)"
hq: "Chicago, IL (address varies by source)"
funding: unverified
hf_traction: "Hedge funds listed among user types in a WRDS one-sheet (search snippet, 2026-12); no named customers found"
asset_classes: [equities]
data_types: [estimates, fundamentals, ownership-holdings, insider-transactions, corporate-actions, event-calendar, reference-data, prices-historical]
delivery: [api, flat-files-sftp]
history_depth: "Over 35 years; fundamentals from 1979 (vendor page, 2026-12-11); WRDS estimates history starts 1940-12"
latency: [periodic]
point_in_time: partial
pricing_model: [enterprise]
free_tier: "None stated for the data feeds; WRDS offers a 1965-2018 sample dataset to subscribers"
redistribution: redistribution-licensed
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 3
rating_note: Long-running estimates/rank vendor to US and Canada institutions; no named fund customers or licence terms found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Institutional equity data feeds from Zacks Investment Research: consensus estimates and recommendations, fundamentals, holdings, insider transactions and related datasets for US and Canadian equities. Zacks Investment Research also runs the retail-facing Zacks.com and the Zacks Rank.

## Data & coverage

Per the vendor's data page (2026-12-11), nine dataset families: consensus estimates and recommendations; fundamentals (income statement, balance sheet, cash flow); institutional holdings from SEC filings; insider transactions (with a Zacks Insider Rank); splits and dividends; calendar events and revisions; sector and industry classification (16 sectors, 63 medium, 289 expanded industries); reference and entity data; daily prices and returns. Coverage is stated as more than 10,000 US and Canadian equities, over 35 years of history, fundamentals from 1979. WRDS carries the estimates set with history from 1940-12 and monthly updates there. No non-North-American coverage is claimed in the sources.

## Delivery & access

Vendor page lists REST APIs (JSON), bulk files via SFTP or cloud storage, scheduled daily or weekly deltas and snapshots, and enterprise licensing for firm-wide deployment or redistribution. Pricing is not public; licensing is custom ([product page](../../raw/sources/2026-12-11-zacks-data-product-page.md)). Academic access is via [CRSP / WRDS](crsp-wrds.md) (Wharton), where Zacks estimates are updated monthly ([WRDS](../../raw/sources/2026-12-11-zacks-data-wrds-and-background.md)). No Snowflake Marketplace, Bloomberg, FactSet or LSEG carriage was found, so `available_via` is empty. `latency` is `periodic` because only daily/weekly scheduled deliveries are stated; no real-time claim is made.

## AI readiness

Unverified. No licence text on LLM use, training or RAG, and no MCP server, was found.

## Traction

A WRDS one-sheet (seen as a search snippet only, 2026-12) lists hedge funds, private equity, research analysts, government agencies, academics and investment managers as users of the Zacks data. WRDS describes Zacks as serving US and Canadian institutional managers for over 30 years. No named hedge-fund customers were found.

## Position

A long-established independent estimates, ratings and fundamentals source for North American equities, positioned beside the consensus-estimate products in [Fundamentals & Estimates](../categories/fundamentals-estimates.md). Distinctive for estimate-revision signals (Zacks Rank, Earnings ESP, per search results) and a broad academic footprint through WRDS. The vendor claims point-in-time preservation; the extent (which datasets, from what date) is not documented in the sources found, so `point_in_time` is `partial`. Coverage is limited to the US and Canada.

## Flags

- Per the seed sheet (2026-12-11): "Independent (Zacks Investment Research, private)". Private/independent status is not confirmed by a primary source; `status: independent` follows the seed.
- zacks.com/data/ (the register URL) redirect-looped for the fetcher; content was read from zacksdata.com. The register URL may need updating.
- One search result describes Zacks as an SEC-registered broker/dealer; unverified, not relied on.
- Point-in-time is a vendor claim, not tested.

## Sources

- [Zacks Data product page](../../raw/sources/2026-12-11-zacks-data-product-page.md) (retrieved 2026-12-11)
- [WRDS vendor page and background](../../raw/sources/2026-12-11-zacks-data-wrds-and-background.md) (retrieved 2026-12-11)

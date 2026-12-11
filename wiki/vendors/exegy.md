---
name: Exegy
slug: exegy
kind: vendor
aka: []
website: https://www.exegy.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: pe-owned
ownership_note: Backed by Marlin Equity Partners since the 2021 Vela merger (company history page, 2026-12-11); current ownership not restated in the 2026-01 NovaSparks release
verify_after: null
founded: unverified
hq: St. Louis, Missouri
funding: unverified
hf_traction: AQR Capital Management deployed Exegy ticker plants for FX, equity and futures data from late 2012 (WatersTechnology, 2013-02-15); no more recent named funds found
asset_classes: [equities, options, futures, fx]
data_types: [prices-realtime, tick-order-book]
delivery: [streaming-feed]
history_depth: unverified
latency: [real-time]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Established FPGA ticker-plant vendor (Vela, Enyx, NovaSparks roll-up); buy-side use is dated (AQR 2012) and it is infrastructure, not data.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Low-latency market data infrastructure vendor selling FPGA-based ticker plants, feed handlers and normalized feeds that process exchange direct feeds for trading firms, exchanges and brokers. It sells the machinery that turns raw exchange feeds into normalized data, not a licensed dataset; buyers are market makers, proprietary traders, brokers, hedge funds and exchanges. Its first product, the Exegy Ticker Plant, launched in 2006 ([about](../../raw/sources/2026-12-11-exegy-about-us.md)).

## Data & coverage

Exegy processes the customer's licensed exchange and vendor feeds rather than owning data. The product page lists feed handlers (FPGA and software) and a normalized data feed, and Exegy Capture Relay (XCR) captures packets to provide historical market data "to your specifications"; no retention period is stated ([product](../../raw/sources/2026-12-11-exegy-ticker-plant-product.md)). The 2013 AQR article names FX, equity and futures data. Options is inferred only from the site's Options Trading Platform nav entry and is not otherwise sourced. Point-in-time: unverified. History depth: unverified.

## Delivery & access

Sold directly. Deployment options: hosted (Exegy provides space, power and a direct feed connection), on-premises, or white-glove managed services ([product](../../raw/sources/2026-12-11-exegy-ticker-plant-product.md)). No public pricing; the page directs buyers to request a consultation, so pricing is treated as enterprise. Not listed as sold through any aggregator in the sources cached. Latency figures are not published on the pages read; "real-time" reflects the product category only.

## AI readiness

Unverified. No API/SDK, MCP or licence terms on LLM/agent use found in the sources read. Because Exegy handles feeds licensed by the customer from exchanges, redistribution and AI-use rights follow those upstream licences, not Exegy's.

## Traction

- Named fund evidence is old: AQR Capital Management deployed Exegy ticker plants in New York-area datacenters in late 2012 for FX, equity and futures data (WatersTechnology, 2013-02-15) ([product](../../raw/sources/2026-12-11-exegy-ticker-plant-product.md)).
- The company site lists asset managers and hedge funds among its segments but names no clients ([about](../../raw/sources/2026-12-11-exegy-about-us.md)).
- Company roll-up: 2021 merger with Vela Trading Systems with Marlin Equity Partners backing; Enyx acquired earlier per the CEO's statement; NovaSparks acquired 2026-01-14 ([release](../../raw/sources/2026-12-11-exegy-novasparks-acquisition.md)). Funding: unverified.

## Position

A specialist in the infrastructure layer, adjacent to the [Real-Time, Tick & Derivatives Data](../categories/realtime-tick-derivatives.md) category rather than a data licensor like exchange-direct historical vendors. Relevant to a fund that builds low-latency trading or runs its own direct-feed handling, where the alternative is building feed handlers in-house or buying a software normalizer. A fund that only needs consolidated real-time prices is better served by a terminal or API vendor.

## Flags

- M&A confirmed from the primary source: Exegy's own press release dated 2026-01-14 says it "has acquired" NovaSparks Inc. Terms not disclosed. The earlier seed-sheet lead is resolved. The release was read on exegy.com; trade-press corroboration only via search-result summaries.
- Marlin Equity ownership: the company history page says Marlin backed the 2021 Vela merger; whether Marlin still controls Exegy as of 2026-12-11 is not stated in the sources, so `status: pe-owned` is a best reading of that statement. Seed sheet said "PE-backed (Marlin Equity)".
- Founding year unverified (site cites patents since 2003).
- Rated 3 despite scale uncertainty: infrastructure vendor with only old named buy-side evidence.

## Sources

- [NovaSparks acquisition release](../../raw/sources/2026-12-11-exegy-novasparks-acquisition.md) (retrieved 2026-12-11)
- [About Exegy](../../raw/sources/2026-12-11-exegy-about-us.md) (retrieved 2026-12-11)
- [Ticker plant product and AQR deployment](../../raw/sources/2026-12-11-exegy-ticker-plant-product.md) (retrieved 2026-12-11)

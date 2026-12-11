---
name: Databento
slug: databento
kind: vendor
aka: []
website: https://databento.com/
company: null
parent_page: null
categories: [realtime-tick-derivatives]
subcategory: normalized-feeds-tick-platforms
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2019-02
hq: unverified (team across New York, Chicago, San Francisco, Sydney; no single HQ stated)
funding: Series A 2021-11 over $27M; Series B $97M 2026-07-09 led by NEA (company blog)
hf_traction: Temple Capital (crypto-vol hedge fund) case study, 2026-07; unnamed major quant hedge fund chose Databento as primary options data provider and invested, 2025; logos incl. DRW, Belvedere, Morgan Stanley; company claims 3,000+ firms, 'many of the world's largest hedge funds' (2026-07)
asset_classes: [equities, options, futures, fx]
data_types: [prices-realtime, prices-historical, tick-order-book, reference-data, corporate-actions]
delivery: [api, streaming-feed, flat-files-sftp, python-sdk]
history_depth: up to 15 years of normalized data per company homepage (2026-07-20)
latency: [real-time]
point_in_time: unverified
pricing_model: [usage, subscription]
free_tier: $125 free credits on signup, shared per team, expire after 6 months (2026-12-11)
redistribution: 'unverified: internal business use only; redistribution restricted, needs approval/enterprise contract and attribution'
ai_use_terms: 'unverified: user agreement does not mention AI/ML or model training'
available_via: []
direct: 'true'
rating: 4
rating_note: Multi-year, profitable, 3,000+ users claimed, named quant/prop customers; hedge-fund names few and company-claimed.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Market data platform selling normalized real-time and historical exchange data (order book, trades, bars) for US equities, options and futures through APIs, billed by usage or subscription. Founded February 2019 by Christina Qi; it describes itself as capturing data direct from colocation sites and says it was first to deliver full order-book feeds via cloud ([about](../../raw/sources/2026-07-20-databento-about.md)).

## Data & coverage

- Venues (docs, 2026-12-11): US equities (Nasdaq TotalView-ITCH, NYSE, Cboe, IEX, MEMX, MIAX Pearl), OPRA options, CME Globex, CFE, ICE Futures US, plus Eurex, EEX and ICE Europe/Endex datasets ([docs](../../raw/sources/2026-12-11-databento-docs.md)).
- Schemas: MBO (L3), MBP-10/MBP-1, TBBO, BBO, trades, OHLCV bars, definitions, statistics, status, imbalance; reference data (corporate actions, adjustment factors, security master).
- Homepage (2026-07-20) claims up to 15 years of history, 3 million+ symbols and raw PCAPs with nanosecond timestamps; spot FX listed as upcoming ([homepage](../../raw/sources/2026-07-20-databento-homepage.md)). Point-in-time handling is not defined in the docs read.

## Delivery & access

Historical, Live and Reference APIs; batch flat-file download via the Portal; Python, C++, Rust and HTTP clients ([docs](../../raw/sources/2026-12-11-databento-docs.md)). Docs cite 6.1 microseconds normalization latency; the homepage claims median 590 microseconds live latency over public cloud. Sold direct; no aggregator channel sourced. Pricing (2026-12-11, [pricing](../../raw/sources/2026-12-11-databento-pricing-licensing.md)): historical data per GB with no subscription; live data requires Standard ($199/month as announced 2024-12), Plus or Unlimited plans (no prices listed); $125 free credit for new users. Exchange licence agreements may be needed for commercial live use per search results; unverified on the vendor's own pages.

## AI readiness

No official MCP server found; only community-built ones (2026-12-11, [docs](../../raw/sources/2026-12-11-databento-docs.md)). The user agreement does not mention AI, ML or model training; it limits use to internal business purposes and bars using data to "create financial products" ([terms](../../raw/sources/2026-12-11-databento-pricing-licensing.md)). Treat LLM/training rights as unresolved with the vendor.

## Traction

- Temple Capital, a crypto-volatility hedge fund, case study: CME futures integration in under a month ([traction](../../raw/sources/2026-07-28-databento-traction.md)).
- 2025: an unnamed major quant hedge fund chose it as primary options data provider and invested; company reported 4.2x revenue growth (same source).
- Customer logos include DRW, Belvedere, Morgan Stanley, QuantConnect, Snowflake, Alpaca, OpenBB.
- Series B, $97M, 2026-07-09, NEA lead; company claims 3,000+ firms, 97% enterprise retention, profitability, fewer than 30 engineers ([series-b](../../raw/sources/2026-07-20-databento-series-b.md)). All figures are company-stated.

## Position

Developer- and quant-oriented alternative to exchange-direct feeds and heavier vendors, aimed at funds that want normalized tick data without building venue connectivity. Strength is cloud-delivered tick/order-book data with transparent pricing; scope is mostly US venues plus some European derivatives and energy. See [Real-Time, Tick & Derivatives](../categories/realtime-tick-derivatives.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the about page and Series B post (venture-backed, no parent named); no ownership statement beyond that.
- Hedge-fund customers are mostly unnamed or small; the large-fund claims are company-stated.
- Pricing page itself returned no content to the fetcher; plan prices rest on the 2024-12 blog post and may have changed.
- Redistribution and AI-use terms rest on the general user agreement; exchange-specific terms not reviewed.
- Subcategory proposal: normalized-feeds-tick-platforms.

## Sources

- [databento-about](../../raw/sources/2026-07-20-databento-about.md) (retrieved 2026-07-20; imported 2026-12-11)
- [databento-homepage](../../raw/sources/2026-07-20-databento-homepage.md) (retrieved 2026-07-20; imported 2026-12-11)
- [databento-series-b](../../raw/sources/2026-07-20-databento-series-b.md) (retrieved 2026-07-20; imported 2026-12-11)
- [databento-traction](../../raw/sources/2026-07-28-databento-traction.md) (retrieved 2026-07-28; imported 2026-12-11)
- [databento-docs](../../raw/sources/2026-12-11-databento-docs.md) (retrieved 2026-12-11)
- [databento-pricing-licensing](../../raw/sources/2026-12-11-databento-pricing-licensing.md) (retrieved 2026-12-11)

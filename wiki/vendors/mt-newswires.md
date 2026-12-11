---
name: MT Newswires
slug: mt-newswires
kind: vendor
aka: []
website: https://www.mtnewswires.com/
company: null
parent_page: null
categories: [news-sentiment]
subcategory: institutional-newswires
listed: true
status: independent
ownership_note: Division of MidnightTrader, Inc., privately held; owner-run by Brooks McFeely per Inquirer profile (2024-02-14)
verify_after: null
founded: 1999
hq: Bethesda, MD, US
funding: $650K raised at launch (Inquirer 2024-02-14); recorded only
hf_traction: Carried on Bloomberg Terminal, FactSet, ICE Connect, S&P per distributors page and Inquirer (2024-02, 2026-12); no named funds
asset_classes: [multi-asset, equities, fx, crypto, commodities]
data_types: [news, event-calendar]
delivery: [mcp-server, streaming-feed]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [bloomberg, factset]
direct: 'true'
rating: 3
rating_note: Long-running (1999) wire carried on Bloomberg, FactSet, ICE Connect; sales low tens of $M; no named hedge-fund users.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---


## What it is

Real-time financial newswire of short, original business and market stories, licensed to brokers, terminals, data platforms and AI vendors. It is a division of MidnightTrader, Inc., founded in 1999 and based in Bethesda, Maryland; it is privately owned and run by founder Brooks McFeely per a 2024 press profile. The buyer is usually a platform or data vendor embedding the feed; end users meet it inside a terminal or broker site.

## Data & coverage

- Live Briefs real-time feeds, with regional Live Briefs Pro variants (global markets, North America, Asia Pacific, Europe and Middle East, global FX and crypto, energy), plus Top News with Images, calendar feeds and bespoke news (company site, 2026-12-11).
- Company claims over 28,000 original stories a month and over 45,000 securities covered globally; the 2024 Inquirer profile cites about 2,000 stories a day drawn from SEC filings, analyst reports and corporate releases. Both are company or press figures.
- History depth and point-in-time behaviour: unverified.

## Delivery & access

- Licences "are available from MT Newswires directly" and through distribution partners ([distributors page](../../raw/sources/2026-12-11-mt-newswires-distributors.md)). Feed formats are described only as "flexible"; no API, FIX or XML specification was found.
- Named channels include [Bloomberg](bloomberg.md) (market data and research applications) and [FactSet](factset.md) (feed, research and AI channels), plus ICE, ICE Connect, Nasdaq, TMX, Moody's Analytics, dxFeed, Iress, Pershing, SS&C, YCharts and others.
- Pricing and free tier: unverified. No latency figure is published.

## AI readiness

- MT Newswires lists an MCP integration for real-time news; individual access was on a waitlist ("in the coming weeks") as of 2026-12-11, businesses contact sales.
- AI partners named: Bigdata.com (RavenPack), FactSet, Pebble, Perplexity, Personafin, viaNexus. FactSet distributes it through its AI Partner Program and GenAI Data Packages (press release 2024-12-12).
- Licence terms for LLM training or RAG: unverified.

## Traction

- Content appears on Vanguard, Schwab, JPMorgan and S&P sites; Bloomberg carries it on its terminals (Inquirer profile, 2024-02-14).
- Sales "in the low tens of millions of dollars" a year, over 200 staff (same source).
- No named hedge funds found. Funding: about $650,000 raised at launch; recorded, not scored.

## Position

A scaled but narrow-format wire: short briefs rather than reporting, positioned as a lower-cost alternative to Dow Jones and Reuters-class wires (company framing "better news, better service, better price"). For a fund, it is usually reached inside Bloomberg, FactSet or ICE Connect; license direct when you need to embed the feed in your own app or feed an LLM pipeline. See [News & Sentiment Feeds](../categories/news-sentiment.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent (private); unverified". Now sourced to the Inquirer profile (2024); ownership may have changed since, not checked.
- Sales and staff figures date from early 2024.
- Latency, pricing, history depth and AI licence terms remain unverified.

## Sources

- [Company site and MCP page](../../raw/sources/2026-12-11-mt-newswires-site.md) (retrieved 2026-12-11)
- [Distributors page](../../raw/sources/2026-12-11-mt-newswires-distributors.md) (retrieved 2026-12-11)
- [Inquirer profile](../../raw/sources/2026-12-11-mt-newswires-inquirer-profile.md) (retrieved 2026-12-11)
- [FactSet AI partnership release](../../raw/sources/2026-12-11-mt-newswires-factset-ai.md) (retrieved 2026-12-11)

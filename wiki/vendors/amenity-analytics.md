---
name: Amenity Analytics
slug: amenity-analytics
kind: vendor
aka: [Amenity Analytics (Symphony)]
website: https://symphony.com/amenity-analytics/
company: Symphony
parent_page: null
categories: [news-sentiment]
subcategory: nlp-sentiment-analytics
listed: true
status: acquired
ownership_note: Acquired by Symphony (announced 2022-11-29 per Traders Magazine); product rebranded Symphony Analytics.
verify_after: null
founded: 2015
hq: New York, NY (R&D in Tel Aviv)
funding: approx. $25.6M-$36M total, aggregator-reported, unreconciled (2026-07-20)
hf_traction: unverified
asset_classes: [equities]
data_types: [sentiment, transcripts]
delivery: [api, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Folded into Symphony (1,000+ institutions); named customers are banks/Moody's, no named buy-side fund found.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---


## What it is

NLP service that scores earnings-call transcripts, news, filings and other text for sentiment and "key drivers" such as guidance, margins and capex. Founded in 2015 in New York; Symphony agreed to acquire it, announced 2022-11-29 ([source](../../raw/sources/2026-07-20-amenity-analytics-acquisition.md)). Symphony's page now says "Amenity Analytics is now Symphony Analytics" ([source](../../raw/sources/2026-12-11-amenity-analytics-symphony-product.md)). The 2026-12-11 Symphony Analytics landing page leads with an AI-agent and messaging-analytics platform and does not mention Amenity, so how much of the standalone text-signal product is still sold is unverified.

## Data & coverage

Per Symphony's Key Drivers page (2026-12-11), it works on "any source of unstructured text, including news, earnings calls, SEC filings, and financial documents". Eleven key drivers are listed: CapEx, Capital Returns, Deception, Executive Change, Guidance, Headwinds/Tailwinds, Irregularities Change, M&A, Market Position & Pricing, Margin, Wage. Company universe, markets covered and history depth are not stated: `unverified`. Asset class is set to equities because the sources centre on earnings calls and company filings; no source states an asset-class scope.

## Delivery & access

Symphony says it serves clients "in real time via APIs, data feeds and dashboards" (2026-12-11). No endpoint documentation, file formats or latency spec were found, so `latency` stays `unverified`. Pricing and free tier: `unverified`.

## AI readiness

Unverified. The product is itself NLP-based. No MCP server, LLM-use licence terms or redistribution terms were found. Symphony's current page emphasises an AI Studio for building agents on its own platform.

## Traction

- Symphony's scale at the 2022 deal: 1,000+ financial institutions and 500,000+ professionals (Traders Magazine, 2022-11-29). Deal terms were not disclosed.
- Named customers via the AppsRunTheWorld database (retrieved 2026-07-28, third-party): Citibank, Barclays UK and Moody's, each deployed 2019 ([source](../../raw/sources/2026-07-28-amenity-analytics-traction.md)). These are a sell-side bank pair and a ratings agency, not hedge funds.
- Hedge-fund use rests on marketing and aggregator profiles ("quant hedge funds, discretionary asset management"); no named fund or case study was found ([source](../../raw/sources/2026-07-20-amenity-analytics-founding-funding.md)). Aggregator figures of about $2.3M revenue and about 51 staff are undated and approximate.
- Funding: Series A $7.6M closed 2017-08 (State of Mind Ventures, Intel Capital, Starr Companies); total reported as $25.6M or $36M depending on aggregator. Recorded, not scored.

## Position

Once a stand-alone earnings-call NLP vendor competing with RavenPack and LSEG MarketPsych-style feeds, now a component of Symphony's analytics line. Buyers should confirm whether the Amenity signal/API product is still sold stand-alone before treating it as a vendor option. Rated 3: real product and a large parent, but no named buy-side customers and a diluted brand.

## Flags

- Acquisition date: Traders Magazine gives 2022-11-29 and frames it as Symphony's third deal after Cloud9 (2021-06) and StreetLinx (2021-08). A search summary referenced a Symphony page dated 2023-11 describing the acquisition, and the original discovery hint said 2021. 2022-11-29 is used as the best-sourced date; no Symphony press release was opened this pass. Per the seed sheet the deal is dated 2022-11-29, which matches.
- No separate Symphony page exists in the wiki; `company` is recorded as text with `parent_page: null`.
- Funding totals disagree across aggregators ($25.6M vs $36M).
- Standalone availability of the Amenity product after rebrand is unverified.

## Sources

- [acquisition](../../raw/sources/2026-07-20-amenity-analytics-acquisition.md) (retrieved 2026-07-20; imported, read)
- [founding and funding](../../raw/sources/2026-07-20-amenity-analytics-founding-funding.md) (retrieved 2026-07-20; imported, read)
- [Symphony rebrand](../../raw/sources/2026-07-20-amenity-analytics-symphony-rebrand.md) (retrieved 2026-07-20; imported, read)
- [traction](../../raw/sources/2026-07-28-amenity-analytics-traction.md) (retrieved 2026-07-28; imported, read)
- [Symphony product pages](../../raw/sources/2026-12-11-amenity-analytics-symphony-product.md) (retrieved 2026-12-11)

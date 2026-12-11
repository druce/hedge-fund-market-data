---
name: Last10K
slug: last10k
kind: vendor
aka: []
website: https://last10k.com
company: null
parent_page: null
categories: [sec-filings-ownership]
subcategory: null
listed: true
status: unverified
ownership_note: null
verify_after: null
founded: "site copyright range begins 2012 (2026-12-11)"
hq: unverified
funding: unverified
hf_traction: unverified
asset_classes: [equities]
data_types: [filings, fundamentals, insider-transactions, ownership-holdings, sentiment]
delivery: [web-app]
history_depth: "up to ten years of 10-Ks per the about page (2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, subscription]
free_tier: "Free plan: reports, news, earnings releases, financial statements; no downloads (2026-12-11)"
redistribution: display-only
ai_use_terms: "restricted: terms bar automated access, scraping and data mining; AI not named (2026-12-11)"
available_via: []
direct: "true"
rating: 2
rating_note: "Operating since ~2012 with free/$99-year retail tiers; no named buy-side customers, owner or institutional licence found."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Web tool for reading SEC filings (10-K, 10-Q, 8-K) with sentiment screens, filing comparisons and downloads, aimed at individual investors and analysts. The site's copyright range starts in 2012; it does not name the operating company ([homepage and pricing](../../raw/sources/2026-12-11-last10k-homepage-pricing.md)).

## Data & coverage

- Up to ten years of 10-Ks, the most recent 10-Qs, 8-Ks and linked press releases (as of 2026-12-11). Paid tier adds 13F manager portfolios, insider trades, company valuation, sentiment analysis, and redline/blackline comparison ([source](../../raw/sources/2026-12-11-last10k-homepage-pricing.md)).
- Data sources are not stated. Point-in-time handling and company counts are unverified.

## Delivery & access

- Web app with PDF, Word, Excel and CSV downloads on the paid plan, plus email alerts. A "SEC Filings API" page exists but shows no endpoints, pricing or terms, so API delivery is not recorded ([source](../../raw/sources/2026-12-11-last10k-homepage-pricing.md)).
- Pricing: free plan; paid annual plan at $99.00 per year after a 7-day trial (2026-12-11). A search snippet showed $9.99 per month; not confirmed on the fetched page. No institutional licence is described.
- No aggregator route found. Buy direct.

## AI readiness

No MCP server or AI features found. Terms limit content to "information and personal use only" and bar systematic retrieval, data mining, scrapers and automated access ([terms](../../raw/sources/2026-12-11-last10k-terms.md)); AI use is not named. Using it to feed LLMs or agents at a fund would need written permission.

## Traction

Named customers: unverified. Media sites cite it (USA Today, Seeking Alpha, Motley Fool, TheStreet logos), which is not evidence of buy-side use. Funding: unverified.

## Position

A low-cost retail-oriented filings reader. Institutional users would more likely use [SEC EDGAR APIs](sec-edgar-apis.md) for raw filings, or [Calcbench](calcbench.md) for standardized XBRL data. See [SEC Filings & Ownership](../categories/sec-filings-ownership.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent (ownership unverified)". Still unsourced: the site names no owner, founders or HQ; so `status` stays `unverified` rather than adopting the seed's "Independent".
- API offering exists as a page only; contents unverified.
- No open-items entry in CLAUDE.md names Last10K.

## Sources

- [Homepage, pricing and about pages](../../raw/sources/2026-12-11-last10k-homepage-pricing.md) (retrieved 2026-12-11)
- [Terms of use](../../raw/sources/2026-12-11-last10k-terms.md) (retrieved 2026-12-11)

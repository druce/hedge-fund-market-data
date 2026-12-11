---
name: News Corp
slug: news-corp
kind: parent
aka: []
website: unverified
company: null
parent_page: null
categories: [news-sentiment, commodities-physical-flows]
subcategory: null
listed: false
status: public
ownership_note: "Listed on Nasdaq as NWSA (Class A) and NWS (Class B), per FY2025 10-K, 2025-06-30; Murdoch Family Trust holds about 40.6% of Class B stock (10-K, 2025-06-30)"
verify_after: null
founded: unverified
hq: "New York, NY (1211 Avenue of the Americas, per FY2025 10-K)"
funding: public
hf_traction: unverified
asset_classes: [unverified]
data_types: [news, commodity-prices]
delivery: [unverified]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 4
rating_note: "Listed publisher; Dow Jones segment $2.33B FY2025 with Newswires, Factiva, OPIS; financial-data share modest, no named fund customers"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed media and information group whose Dow Jones segment sells financial news, risk data and energy price benchmarks to professionals. News Corp reports five segments; Dow Jones had FY2025 revenue of $2.33 billion on group revenue of $8.45 billion (year to 2025-06-30). Dow Jones products named in the 10-K are Dow Jones Risk & Compliance, Dow Jones Energy (including OPIS), Factiva, Dow Jones Newswires, The Wall Street Journal, Barron's Group (Barron's, MarketWatch) and Investor's Business Daily. For a data buyer the relevant pieces are [Dow Jones Newswires](dow-jones-newswires.md) and [OPIS](opis.md); the rest of the group (digital real estate, books, news media) is outside this wiki's scope. Category: [News & Sentiment Feeds](../categories/news-sentiment.md).

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [Dow Jones Newswires](dow-jones-newswires.md) | [News & Sentiment Feeds](../categories/news-sentiment.md) | Real-time business and financial newswire (over 17,000 items a day, 10-K FY2025), used as an input to automated trading; sits beside Factiva (archive/search, about 1.1 million activated users). Seed row pairs the two. | unverified (the Dow Jones page says Dow Jones sells direct; pricing unverified) |
| [OPIS](opis.md) | [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md) | Fuel, NGL, petrochemical and environmental-commodity price benchmarks, part of Dow Jones Energy. News Corp completed its $1.15B purchase from S&P Global/IHS Markit on 2022-02-28 (per the OPIS page). | Yes per the OPIS page (subscription, Rack API); also listed in ICE's developer catalogue |
| [Factiva](factiva.md) | [News & Sentiment Feeds](../categories/news-sentiment.md) | Business-news archive, search and licensed-content service from Dow Jones, a segment of News Corp (see product page). | true |

Other product lines named in the 10-K, with no register row or page here: Dow Jones Risk & Compliance (FY2025 revenue $337 million, up 15%); Factiva as a separate archive product (revenue down on "a customer dispute", 8-K 2025-08-05); The Wall Street Journal (about 4.5 million average daily subscriptions in Q4 FY2025), Barron's Group, MarketWatch and Investor's Business Daily (consumer/news titles).

Third-party datasets redistributed: none found in the sources read. Note: S&P Dow Jones Indices is an S&P Global/CME Group joint venture (see [S&P Dow Jones Indices](sp-dow-jones-indices.md)); no News Corp stake was found in the sources read, so it is not part of this bundle.

## Data & coverage

News Corp does not sell one bundled data product; the data lines are Dow Jones segment products (see table). Professional information revenue grew 7% in FY2025, led by Risk & Compliance (+15% to $337 million) and Dow Jones Energy (+11% to $278 million); Factiva declined (8-K, 2025-08-05). Dow Jones Energy benchmarks "may be subject to regulatory frameworks" in the E.U. and elsewhere (10-K). Per-product coverage is on the product pages.

## Delivery & access

Unverified at group level. Delivery, latency and pricing sit with each product page; newscorp.com and dowjones.com blocked the fetcher.

## AI readiness

News Corp lists "licensing arrangements with certain large platforms for the use of its content by or on such platforms" among strategic initiatives and notes that "not all of the Company's content license agreements have been renewed" (10-K, 2025-06-30). It also says its professional information business faces competition from AI-powered platforms (see [Dow Jones Newswires](dow-jones-newswires.md)). No data-product AI-use terms or MCP/LLM delivery were found.

## Traction

Unverified at group level. Dow Jones product pages record generic use (Newswires as an algorithmic-trading input) but no named hedge-fund customers.

## Position

Established listed publisher whose professional-information arm is a source of record for news and, through OPIS, a US fuel price-reporting agency. The financial-data business is a minority of group revenue and no buy-side customers are named in the sources read, so rated 4 not 5. Compare [LSEG](lseg.md) (Reuters) and [ICE](ice.md), which also redistributes Dow Jones content in its catalogue.

## Flags

- Scaffold/seed note: "Product of News Corp (Nasdaq: NWSA)" is confirmed by the FY2025 10-K (NWSA and NWS).
- [OPIS](opis.md) has `company: "Dow Jones (News Corp)"` but `parent_page: null`; the curator may want it set to `news-corp` (this agent could not edit other pages). The seed lists OPIS under commodities, not news.
- Rating note: Dow Jones Newswires also rated 4 on the same evidence.
- CLAUDE.md open item "Dow Jones/News Corp ownership from model knowledge" is now sourced from the 10-K for News Corp and the Dow Jones segment.
- Murdoch Family Trust control detail is from the 10-K risk factors; not relevant to buyer licensing.

## Sources

- [News Corp FY2025 10-K extract](../../raw/sources/2026-12-11-news-corp-fy2025-10-k-group.md) (retrieved 2026-12-11)
- [News Corp Q4 FY2025 earnings release](../../raw/sources/2026-12-11-news-corp-q4-fy2025-earnings-release.md) (retrieved 2026-12-11)
- [Dow Jones Newswires 10-K extract](../../raw/sources/2026-12-11-dow-jones-newswires-news-corp-10k.md) (retrieved 2026-12-11)
- [OPIS acquisition completion](../../raw/sources/2026-12-11-opis-news-corp-completes-acquisition.md) (retrieved 2026-12-11)

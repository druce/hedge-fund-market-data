---
name: MSCI
slug: msci
kind: parent
aka: []
website: https://www.msci.com
company: null
parent_page: null
categories: [index-constituents, risk-factor-models]
subcategory: null
listed: false
status: public
ownership_note: "MSCI Inc., NYSE-listed (symbol MSCI), 10-K for FY2025 filed 2026-02-06; HQ New York"
verify_after: null
founded: unverified
hq: "New York, NY"
funding: unverified
hf_traction: "Company-reported hedge fund subscription run-rate growth of 13% (Q4 2025 call summary, 2026-01); no named funds"
asset_classes: [equities, multi-asset, private-markets]
data_types: [index-data, risk-factors]
delivery: [unverified]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: "true"
rating: 5
rating_note: "NYSE-listed, USD 3.13B FY2025 revenue, ~6,800 clients; index and Barra are category standards; no named hedge funds."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Listed provider of equity indexes, risk and factor analytics, ESG and climate data and private-asset data to asset managers, asset owners, banks and hedge funds. MSCI Inc. is NYSE-listed (symbol MSCI) and served about 6,800 clients in more than 100 countries at 2025-12-31 ([10-K](../../raw/sources/2026-12-11-msci-form-10k-fy2025-business.md)). This page is the parent for its two register rows, [MSCI indexes](msci-indexes.md) and [MSCI Barra](msci-barra.md), plus the acquired [Vantager](vantager.md).

## Products & bundle

| Product | Category | What the bundle gives you | Also sold direct? |
|---|---|---|---|
| [MSCI indexes](msci-indexes.md) | [Index Constituent Licensing](../categories/index-constituents.md) | Benchmark index family (nine categories; 239,000+ equity indexes per MSCI), constituent files, index data modules, custom indexes. Index segment was 57.0% of FY2025 revenue. | Yes: MSCI licenses direct; FactSet carriage of MSCI files dates from 2011, current channels unverified |
| [MSCI Barra](msci-barra.md) | [Risk & Factor Models](../categories/risk-factor-models.md) | 70+ equity factor models and a multi-asset model, with portfolio tools (Barra Portfolio Manager, BarraOne, Models Direct flat files). Sits in the Analytics segment (22.8% of revenue, with RiskMetrics). | Yes; also integrated in FactSet analytics and delivered via Snowflake per MSCI |
| [Vantager](vantager.md) | [Research Q&A](../categories/research-qa.md) | AI diligence over private-fund data-room documents; MSCI said on 2026-03-02 it "has acquired" it. Private Assets line. | Yes, via MSCI; contact-only |
| [MSCI Private Capital Solutions](msci-private-capital-solutions.md) | [Due Diligence & Data-Room Agents](../categories/due-diligence-data-room.md) | Private-markets data, benchmarking and portfolio-analytics line of MSCI, formerly Burgiss, covering private-capital funds and their underlying holdings (see product page). | true |
| [MSCI ESG Ratings](msci-esg-ratings.md) | [Alternative Data](../categories/alternative-data.md) | Issuer-level ESG rating and scores product that rates companies AAA to CCC on industry-specific sustainability risks, sold by MSCI as part of its Sustainability and Climate line (see product page). | true |

Other product lines with no register row or page, sourced at group level only ([10-K](../../raw/sources/2026-12-11-msci-form-10k-fy2025-business.md), [segments](../../raw/sources/2026-12-11-msci-segments-search.md)):

- Sustainability and Climate (ESG ratings, climate data, screening research): 11.3% of FY2025 revenue; formerly "ESG and Climate".
- Private Assets (Real Capital Analytics, Private Capital Intel; Real Assets and Private Capital Solutions operating segments): 8.9% of revenue.
- MSCI Wealth Manager (formerly Fabric), named in the 10-K.

Third-party datasets redistributed: unverified; none found in cached sources. The bundle is MSCI's own content. The practical effect for a buyer is commercial: Index and Analytics contracts are sold by one vendor, though the Barra FactSet factsheet says separate licensing is needed to use Barra and FactSet systems together.

## Data & coverage

Group scale: FY2025 operating revenues USD 3,134M (+9.7%), of which asset-based index fees USD 770.7M ([FY2025 results](../../raw/sources/2026-12-11-msci-indexes-fy2025-results.md)). Revenue split by segment per the 10-K: Index 57.0%, Analytics 22.8%, Sustainability and Climate 11.3%, Private Assets 8.9%. Coverage detail is on the product pages.

## Delivery & access

Varies by product: index files and data modules via client service (channel unverified); Barra via Barra Portfolio Manager, BarraOne, Models Direct flat files, third parties and Snowflake. Aggregator carriage: Barra on [FactSet](factset.md) per an undated factsheet; Snowflake distribution cited by MSCI, [Snowflake Marketplace](snowflake-marketplace.md) specifically unverified. Parent-level `available_via` is left empty until a source shows the whole bundle sold through a channel.

## AI readiness

Group-level terms: unverified. MSCI also offers a Private Assets MCP, available on Claude and ChatGPT per MSCI's page (see [Vantager](vantager.md)); not tied to the index or Barra products in cached sources.

## Traction

Approximately 6,800 clients and 6,268 employees at 2025-12-31 (10-K). Firm-wide hedge fund subscription run-rate growth of 13% (Q4 2025 call summary, secondary). No named hedge-fund customers were found for the group. Most revenue growth cited is asset-based fees paid by fund sponsors, not hedge-fund data buyers.

## Position

One of the large listed index and analytics vendors, alongside [S&P Global](sp-global.md), [LSEG](lseg.md) and [ICE](ice.md) in indexes, with Barra as the reference equity factor-risk vendor. Hedge funds mostly meet MSCI as benchmark and factor-model supplier rather than as a general data vendor; ESG and private-asset lines are secondary to a hedge-fund front office.

## Flags

- Vantager: MSCI's release says "has acquired"; a close is not stated in any cached source (see the Vantager page). Seed sheet date 2026-03-02 matches the release.
- The ticker is now sourced to the 10-K cover (NYSE: MSCI); the product pages still say the ticker is seed-sheet only and can be updated.
- Segment dollar figures come from a third-party summary of unlabelled year: only the 10-K percentages are used above. The 10-K was read through a fetcher summary (first 100,000 of about 272,000 characters).
- Founding year not found in cached sources: unverified.
- No source for third-party content bundled by MSCI.

## Sources

- [MSCI FY2025 10-K business summary](../../raw/sources/2026-12-11-msci-form-10k-fy2025-business.md) (retrieved 2026-12-11)
- [MSCI segments summary](../../raw/sources/2026-12-11-msci-segments-search.md) (retrieved 2026-12-11)
- [MSCI FY2025 results](../../raw/sources/2026-12-11-msci-indexes-fy2025-results.md) (retrieved 2026-12-11, cached by the MSCI indexes page)

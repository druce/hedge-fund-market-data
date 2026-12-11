---
name: Vantager
slug: vantager
kind: vendor
aka: [Vantager (MSCI), MSCI Diligence Platform]
website: https://www.msci.com/data-and-analytics/private-asset-solutions/ai-for-private-markets
company: MSCI
parent_page: msci
categories: [research-qa]
subcategory: enterprise-doc-analysis
listed: true
status: acquired
ownership_note: Acquired by MSCI Inc., announced 2026-03-02 (press release says MSCI 'has acquired'; terms undisclosed)
verify_after: null
founded: 2024
hq: New York
funding: unverified
hf_traction: unverified
asset_classes: [private-markets]
data_types: [ai-research, private-markets-data]
delivery: [web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 2
rating_note: Founded 2024, now an MSCI unit; no customers named, buyers are LPs not hedge funds, so low buy-side salience.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

AI due-diligence platform for private-markets investors that reads general partners' data-room documents and produces standardized diligence reports. It was founded in 2024 in New York and, per MSCI's press release of 2026-03-02, MSCI "has acquired" it ([source](../../raw/sources/2026-12-11-vantager-msci-acquisition.md)). It now sits in [MSCI](msci.md)'s private assets business and appears to be offered as the "MSCI Diligence Platform" ([source](../../raw/sources/2026-12-11-vantager-msci-ai-private-markets.md)).

## Data & coverage

It is a tool over documents the user supplies, not a dataset. It extracts and analyzes unstructured GP data-room materials to screen managers, funds and portfolios and generate reports (MSCI release, 2026-03-02). Company claim reported by Alternatives Watch (2026-03-05): thousands of private funds and over 100,000 underlying investments processed.

## Delivery & access

Delivery format and API availability are not stated in the cached sources. MSCI's page says to contact MSCI; no pricing is published. `delivery: web-app` is not confirmed by a source statement beyond a platform description; treat as provisional. Not sold through the aggregators in the register's vocabulary.

## AI readiness

The product is itself AI-driven. MSCI separately offers a Private Assets MCP, available on Claude and ChatGPT (Copilot "coming soon") per MSCI's page, but that page does not tie the MCP to this product. Licence terms on AI use: unverified.

## Traction

No customers named in the release. Target users are asset owners, wealth managers, fund of funds and secondaries investors. Company claim (via Alternatives Watch): it represents investors with more than $100 billion in combined AUM. Hedge-fund use: unverified.

## Position

A narrow, private-markets LP workflow tool, closer to the [Due Diligence & Data Room](../categories/due-diligence-data-room.md) cluster in function than to public-equity Q&A copilots. Its relevance to hedge-fund front offices is mainly for those allocating to or co-investing in private funds. MSCI's stated aim is an end-to-end private-markets platform from diligence through trade management.

## Flags

- Source says MSCI "has acquired" Vantager but never says "closed"; Alternatives Watch also does not state closing. Status set to `acquired` on the acquirer's wording; confirm close in an MSCI filing.
- Vantager is not named on MSCI's current AI for Private Markets page; the mapping to "MSCI Diligence Platform" is inferred from product description and should be confirmed.
- Category fit: function resembles `due-diligence-data-room`; register places it in `research-qa`. Curator to decide.
- Funding history not found in cached sources.

## Sources

- [MSCI acquisition press release](../../raw/sources/2026-12-11-vantager-msci-acquisition.md) (retrieved 2026-12-11)
- [MSCI AI for Private Markets page and trade press](../../raw/sources/2026-12-11-vantager-msci-ai-private-markets.md) (retrieved 2026-12-11)

---
name: SOLVE
slug: solve
kind: vendor
aka: [SOLVE (Solve Quotes), Solve Advisors, SOLVE Fixed Income]
website: https://solvefixedincome.com/products/solve-quotes/
company: Solve Advisors
parent_page: null
categories: [fixed-income-pricing]
subcategory: null
listed: true
status: independent
ownership_note: Solve Advisors; Charlesbank Capital Partners invested over $80M (2022-02-08); stake and control not stated
verify_after: null
founded: 2011
hq: New York / Connecticut (sources differ)
funding: $80M+ Charlesbank (2022-02); earlier Credit Suisse NEXT Investors (2019-08, per search snippet)
hf_traction: unverified
asset_classes: [corporate-bonds, munis, structured-credit, loans, cds]
data_types: [evaluated-pricing]
delivery: [api, excel-add-in, flat-files-sftp, web-app]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [enterprise]
free_tier: none stated (demo only)
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: 'true'
rating: 3
rating_note: Pre-trade dealer-quote specialist since 2011, $80M+ PE backing; no named buy-side customers found, so capped at 3.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Parsed dealer-quote and dealer-run dataset for fixed income, covering corporate bonds, municipals, loans, structured products and CDS. SOLVE Quotes uses NLP/ML to turn unstructured dealer messages (emails, chats, runs, BWICs) into structured, timestamped bid/offer data. Buyers are buy-side and sell-side trading, portfolio-management and pricing desks that want pre-trade color rather than only trade prints.

## Data & coverage

Per the company's product page (2026-12-11), daily quote counts by asset class:

| Asset class | Universe | Daily quotes |
|---|---|---|
| Corporate bonds | 250,000+ | 30M+ |
| Municipal bonds | 1.1M+ | 490,000+ |
| Structured products | 150,000+ | 120,000+ |
| CDS | 6,000+ | 200,000+ |
| Syndicated loans | 6,500+ | 60,000+ |
| Convertibles | 2,500+ | 44,000+ |

The corporate-bond quote count is stated as 30M+ on one page but 20M and 24M+ on others; the page does not say which is current. Related products: SOLVE Px (predictive trade prices with a 1-10 confidence score, corporate and municipal), Augmented Quotes (added calculated price, yield and spread fields for municipal and USD fixed-rate corporate quotes, announced March 2026), New Issue Monitor, BWIC Monitor, Derived TRACE and TBA Monitor, plus MBS Source (agency MBS/ABS analytics, acquired by SOLVE, announced October 2025). History depth and point-in-time handling: unverified, though the page advertises "timestamped history".

## Delivery & access

Sold direct by SOLVE: "API, Excel Add-In, FIX, FTP for enterprise integration", plus web workstation tools ([asset managers page](../../raw/sources/2026-12-11-solve-asset-managers-delivery.md)). Embedded in FlexTrade's FlexFI BondWidget (dealer runs and parsed quotes inside the execution workflow). No Bloomberg, FactSet or marketplace distribution was found in the cached sources, so `available_via` is empty. Pricing: not published; demo-request only, assumed enterprise (unverified).

## AI readiness

The product itself is an AI/NLP parsing pipeline producing structured data, and SOLVE Px is an ML predictive-pricing product. No MCP server, LLM licence terms, or training/RAG terms were found: unverified. The product page disclaims that SOLVE offerings are not investment advice and do not value any security.

## Traction

No named customers on SOLVE's own pages as of 2026-12-11; the company says it is trusted by "sophisticated buy-side and sell-side firms" (company claim). Only named integration partner found: FlexTrade. Funding (recorded, not scored): Charlesbank Technology Opportunities Fund invested over $80M, announced 2022-02-08; a 2019 investment by Credit Suisse Asset Management's NEXT Investors appeared in a search result but was not opened. Hedge-fund use: unverified.

## Position

Specialist in pre-trade dealer quotes, a different dataset from evaluated pricing (compare [Bloomberg BVAL](bloomberg-bval.md) and other evaluators in [Fixed Income Pricing](../categories/fixed-income-pricing.md)) and from post-trade prints such as TRACE. Its distinctive claim is breadth of parsed quotes across munis, loans, CDS and structured products. Buy direct; no bundled route found.

## Flags

- "SolveBlock" (curator's term): web searches found no product, company or feature called SolveBlock/Solve Blocks in fixed income (hits were PTC Mathcad "solve blocks"). The seed sheet's mapping to SOLVE Quotes is plausible, since SOLVE has block-trade-adjacent tools (BWIC Monitor), but is unconfirmed; the name may be a mis-transcription.
- HQ differs within SOLVE's own release: dateline Rockville Centre, N.Y.; boilerplate says Connecticut.
- Charlesbank stake and control not disclosed; status kept `independent`, not `pe-owned`.
- MBS Source acquisition: company page says SOLVE acquired it; no terms or close date seen; announcement date 2025-10-16 comes from a search result (A-Team Insight, not opened). Treat as per SOLVE's own claim.
- A Charles River Development (State Street) integration was seen in a search snippet only; not sourced.
- No named customers or hedge-fund evidence: `hf_traction` unverified.

## Sources

- [SOLVE Quotes product page](../../raw/sources/2026-12-11-solve-quotes-product.md) (retrieved 2026-12-11)
- [Asset managers page and FlexTrade partner page](../../raw/sources/2026-12-11-solve-asset-managers-delivery.md) (retrieved 2026-12-11)
- [Charlesbank investment release and MBS Source page](../../raw/sources/2026-12-11-solve-charlesbank-investment.md) (retrieved 2026-12-11)

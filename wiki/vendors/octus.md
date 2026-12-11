---
name: Octus
slug: octus
kind: vendor
aka: [Octus (formerly Reorg)]
website: https://octus.com/
company: null
parent_page: null
categories: [cds-loans-ratings]
subcategory: null
listed: true
status: acquired-pending
ownership_note: "Permira-advised funds (since 2022 release); LSEG agreed to acquire for $3.535B cash, announced 2026-10-22, close expected H1 2027, not closed"
verify_after: 2027-07-01
founded: 2013
hq: "New York, NY"
funding: "Permira-led buyout 2022 (terms undisclosed per release)"
hf_traction: "LSEG release 2026-10-22: strong buy-side footprint \"particularly with hedge funds and alternative investment managers\"; ~750 customers; no named funds found"
asset_classes: [loans, corporate-bonds, structured-credit, private-markets]
data_types: [credit-intelligence, news, reference-data, ai-research]
delivery: [web-app, api, cloud-share, mcp-server]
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
rating_note: "Source of record in distressed/leveraged credit; ~750 customers, $300M+ 2026 revenue, LSEG $3.5B deal; no named funds"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Credit-intelligence service covering leveraged loans, high-yield bonds, private and distressed credit: news, covenant and deal-term data extracted from hard-to-find documents, document management (FinDox) and credit portfolio tools. It was called Reorg until the rename announced on 2024-10-29 ([rebrand release](../../raw/sources/2026-12-11-octus-rebrand-and-permira.md)). Founded 2013, headquartered in New York; customers are buy-side firms, banks, law firms and advisers ([homepage](../../raw/sources/2026-12-11-octus-homepage.md)).

## Data & coverage

As of 2026-12-11, per the company:

- Sub-investment-grade credit from origination to distressed: high yield, leveraged loans, private credit, CLO and structured credit workflows.
- Products: Octus Credit Intelligence, FinDox (11M+ source documents), Octus Credit Portfolio Solutions (Sky Road Galaxy and LevPro combined), Octus AI.
- 2024 release: 250+ stories and alerts a day; covenant analysis on 98% of high-yield issuance in Q2-Q3 2024 (company claims).
- It sells intelligence and documents, not evaluated prices; see [S&P Global Loan Pricing](sp-global-loan-pricing.md) for loan pricing.

## Delivery & access

- Octus web platform and mobile app; REST APIs; Snowflake and Databricks data shares; MCP connector ([homepage](../../raw/sources/2026-12-11-octus-homepage.md)).
- Whether it is a Snowflake Marketplace listing (as opposed to direct shares) was not confirmed, so `available_via` is empty.
- Sold directly. Latency, history depth, point-in-time and pricing model not stated in cached sources.

## AI readiness

- The Octus AI platform (CreditAI) and an MCP connector that routes Octus content into LLM tools; the homepage names Claude, Legora, Harvey AI, Hebbia, Rogo and Perplexity ([homepage](../../raw/sources/2026-12-11-octus-homepage.md)).
- SOC 2 Type II attestation claimed. Licence terms on LLM use, training and redistribution: unverified.

## Traction

- LSEG's release (2026-10-22) cites about 750 customers, 40,000+ users, 900+ employees, and 2026 revenue expected above $300M with adjusted EBITDA margin about 40% (company/acquirer expectations) ([release](../../raw/sources/2026-12-11-octus-lseg-acquisition-release.md)).
- The same release describes a strong buy-side footprint "particularly with hedge funds and alternative investment managers". No individual hedge funds were named in cached sources; a Bain Capital Credit partner appears as a testimonial in 2024.
- Homepage claims 100% of the Top 10 asset managers and CLO managers as clients (company claim).

## Position

Specialist source of record for leveraged, distressed and private credit information, used in workout and trading workflows. If the LSEG deal closes it joins [LSEG](lseg.md)'s Data & Analytics division, giving LSEG private and illiquid credit coverage and hedge-fund reach; until then the two operate separately. Category: [CDS, Loans & Ratings](../categories/cds-loans-ratings.md).

## Flags

- Pending deal: LSEG agreed to acquire Octus for $3.535B cash (announced 2026-10-22; close expected H1 2027, subject to regulatory approval). Not closed; status `acquired-pending`. The LSEG parent page and product map do not yet list it.
- Seed sheet said "Independent (PE-backed; sponsor unverified)". Permira-advised funds are the seller per the release, and Permira's 2022 investment (taking over from Warburg Pincus) is sourced. Seed ownership note is superseded.
- Hedge-fund use is stated by the acquirer, not evidenced by named funds.
- Pricing model, licence/AI terms and history depth unverified.

## Sources

- [LSEG acquisition release](../../raw/sources/2026-12-11-octus-lseg-acquisition-release.md) (retrieved 2026-12-11)
- [Octus homepage](../../raw/sources/2026-12-11-octus-homepage.md) (retrieved 2026-12-11)
- [Rebrand and Permira releases](../../raw/sources/2026-12-11-octus-rebrand-and-permira.md) (retrieved 2026-12-11)

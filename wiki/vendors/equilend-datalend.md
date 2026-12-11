---
name: EquiLend DataLend
slug: equilend-datalend
kind: vendor
aka: []
website: https://equilend.com/
company: null
parent_page: null
categories: [securities-lending-flows]
subcategory: null
listed: true
status: pe-owned
ownership_note: "EquiLend (DataLend's operator) acquired by Welsh, Carson, Anderson & Stowe, announced 2024-01-19; stake size undisclosed. EquiLend acquired Finadium 2026-05-12."
verify_after: null
founded: unverified
hq: unverified
funding: "WCAS growth investment of $200M announced 2024-01 (EquiLend, not DataLend)"
hf_traction: unverified
asset_classes: [equities, govt-bonds, corporate-bonds]
data_types: [securities-lending]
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
rating: 4
rating_note: Industry-contributed sec-lending dataset cited as source for market revenue figures; 250+ EquiLend clients; hedge-fund use unverified.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Securities-lending market data service run by EquiLend, drawing on transaction data from agent lenders, prime brokers and other participants. EquiLend itself is a securities finance technology firm; DataLend is its "Data & Insights" product, and EquiLend's separate Orbisa product targets the buy side directly. Buyers are mainly lenders, borrowers and beneficial owners, and the dataset is also the source of widely quoted industry lending-revenue figures.

## Data & coverage

- EquiLend's own figures (2025-01 release): 200,000+ securities tracked daily, about $35T lendable and $2.6T on loan; its home page (2026-12-11) cites "$52T+ in lendable data". Figures differ by date and scope and are company claims.
- Published 2024 industry output: global securities lending revenue for lenders of $9.64B (-10.3% year on year), split by equities, sovereign and corporate debt.
- Asset classes named in the sources: equities, sovereign debt, corporate debt. Other fields (rates, utilization, inventory) are described only in the 2013 launch coverage (inventory, daily variance, beneficial-owner reporting, on-loan watchlists).
- History depth, point-in-time handling and update frequency for the current DataLend product: unverified.

## Delivery & access

- EquiLend's separate Orbisa product (buy-side, 196,000+ securities) was released on the Bloomberg App Portal on 2024-04-16; this is Orbisa, not confirmed to be DataLend, so `available_via` is left empty. See [Bloomberg](bloomberg.md).
- Real-Time Data is reported (search summary only) to be reachable via EquiLend's web interfaces or a direct API link.
- Pricing, free tier and contract model: unverified. A third-party profile says clients must contribute their own data to receive aggregated data (give-to-get); not confirmed from a primary source.

## AI readiness

Unverified. EquiLend's home page mentions APIs, adapters and MCPs in its platform integration layer, not specifically for DataLend. No licence terms on LLM/agent use found.

## Traction

- EquiLend reports 250+ client firms including asset managers and hedge funds (company claim, equilend.com, 2026-12-11). No named hedge-fund DataLend customers found; `hf_traction` stays unverified.
- Backed at launch (2013) by ten financial institutions as shareholders (WatersTechnology, 2013-01-02).

## Position

DataLend is the securities-finance market's industry-owned dataset, contributor-based, and a primary reference for lending revenue and on-loan volumes. It competes with [S&P Global Securities Finance](sp-global-securities-finance.md) and with buy-side-oriented analytics such as [S3 Partners](s3-partners.md) and [ORTEX](ortex.md). Funds wanting a direct buy-side view will more likely evaluate EquiLend's Orbisa than DataLend proper. Rated 4 on source-of-record standing and scale, held below 5 because hedge-fund adoption is undocumented.

## Flags

- Seed sheet said "PE-backed, sponsor unverified; acq. Finadium 2026-05". Sponsor sourced: WCAS (2024-01-19, [source](../../raw/sources/2026-12-11-equilend-datalend-ownership-finadium.md)). Finadium acquisition: EquiLend's own release (2026-05-12) reads as completed; some secondary outlets mention closing conditions, so treat as completed per the acquirer, confirm if it matters.
- `status: pe-owned` assumes WCAS control; stake size not disclosed in the sources read.
- DataLend vs Orbisa vs Real-Time Data are distinct EquiLend offerings; sources often blur them. Delivery and pricing for DataLend proper remain unverified.
- Ownership at 2013 launch (ten bank/asset-manager shareholders) predates the WCAS deal; current minority holders unverified.

## Sources

- [DataLend overview and history](../../raw/sources/2026-12-11-equilend-datalend-overview.md) (retrieved 2026-12-11)
- [Ownership and Finadium acquisition](../../raw/sources/2026-12-11-equilend-datalend-ownership-finadium.md) (retrieved 2026-12-11)
- [Orbisa and Real-Time Data](../../raw/sources/2026-12-11-equilend-datalend-orbisa-realtime.md) (retrieved 2026-12-11)

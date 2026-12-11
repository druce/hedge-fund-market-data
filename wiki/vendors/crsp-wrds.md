---
name: CRSP / WRDS
slug: crsp-wrds
kind: vendor
aka: []
website: https://www.crsp.org
company: "Center for Research in Security Prices (Morningstar); WRDS run by Wharton School"
parent_page: null
categories: [fundamentals-estimates]
subcategory: null
listed: true
status: acquired
ownership_note: "CRSP: Morningstar (Nasdaq: MORN) completed its acquisition from the University of Chicago on 2026-02-02 (announced 2025-09-23). WRDS: run by Wharton, University of Pennsylvania."
verify_after: null
founded: unverified
hq: unverified
funding: unverified
hf_traction: "Licensee base includes investment practitioners; 600+ subscribing institutions in 35 countries, mostly academic (Morningstar page, 2026-12-11). No named funds."
asset_classes: [unverified]
data_types: [unverified]
delivery: [flat-files-sftp, cloud-share]
history_depth: "CRSP US Stock: over 100 years of history (Morningstar page, 2026-12-11)"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: [snowflake-marketplace]
direct: "true"
rating: 4
rating_note: "Source of record for US historical stock data and indexes; now Morningstar-owned; fund use unnamed, academic base dominant."
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Historical US stock database and index provider (CRSP, now owned by Morningstar), paired here with WRDS, the Wharton-run research data platform through which CRSP data is widely accessed. Buyers are academic institutions, government agencies and some investment practitioners doing backtests and empirical research.

## Data & coverage

- CRSP US Stock: "over 100 years of history" on thousands of stocks (as of 2026-12-11). Update frequency, daily start date and point-in-time treatment are not stated in cached sources; university guides disagree on daily start (1925 vs 1962), so these stay `unverified`.
- CRSP Market Indexes benchmark more than $3 trillion of US equities; they are to be rebranded under the Morningstar name.
- WRDS hosts 350+ TB from many vendors, not only CRSP (e.g. OptionMetrics IvyDB).

## Delivery & access

- Per the Morningstar CRSP research-data page: Snowflake Marketplace ([Snowflake Marketplace](snowflake-marketplace.md)), WRDS, MOVEit file transfer, CHASS (Toronto), plus Windows interface, flat files, command-line tools and programming libraries. No API named.
- WRDS is a registered-login web/server platform with Duo two-factor; the About page gives no pricing or API detail.
- Pricing model and free tier: `unverified` (no pricing page cached).

## AI readiness

Unverified. No MCP server or AI-use licence clause found. Page states databases are "designed for and delivered to licensees at academic institutions", government and investment practitioners; WRDS use is subject to its Terms of Use (not read).

## Traction

- 600+ subscribing institutions in 35 countries (Morningstar page, 2026-12-11); WRDS cites 75,000+ users in 35+ countries (WRDS, 2026-12-11).
- Vanguard funds (Total Stock Market, Mid-Cap) track CRSP indexes; Vanguard agreed to continue (Morningstar release, 2026-02-02).
- No named hedge funds found. CRSP revenue about $55 million a year (Morningstar release, 2025-09-23).

## Position

The standard academic and quant-research source for long US equity return history, often reached through WRDS. For a fund, the alternatives for price history are [Morningstar Direct](morningstar-direct.md) and [FactSet](factset.md) bundles; CRSP is the choice when a citable, research-grade, delisting-aware history is needed. The Morningstar ownership may change packaging and brand over time.

## Flags

- Acquisition closed: Morningstar agreed to acquire CRSP for $375M (2025-09-23) and announced completion on 2026-02-02 at $365M subject to adjustments; a later 10-Q reports preliminary consideration of $363.0M. The seed sheet's "~$375M" is the announced figure. Closure sourced to Morningstar's own release; the 10-K/10-Q figures are from search-result summaries only.
- CRSP and WRDS are separate organisations (Morningstar vs Wharton) combined in one register row; WRDS also distributes other vendors' data.
- Ownership of WRDS beyond "run by the Wharton School" not further verified.
- Commercial (hedge-fund) licence terms and price unverified; library licences cited in search results are academic-only.
- Daily-history start date conflict across university guides.

## Sources

- [Morningstar acquisition of CRSP](../../raw/sources/2026-12-11-crsp-wrds-morningstar-acquisition.md) (retrieved 2026-12-11)
- [CRSP research data products and WRDS](../../raw/sources/2026-12-11-crsp-wrds-research-data-products.md) (retrieved 2026-12-11)
- [OptionMetrics on Snowflake and WRDS](../../raw/sources/2026-12-11-optionmetrics-snowflake-wrds.md) (retrieved 2026-12-11)

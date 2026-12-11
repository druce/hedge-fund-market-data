---
name: OpenBB
slug: openbb
kind: vendor
aka: []
website: https://openbb.co/
company: null
parent_page: null
categories: [terminals-platforms]
subcategory: null
listed: true
status: independent
ownership_note: "OpenBB Inc.; announced 2026-10-01 that assets move to non-profit OpenBQ and Workspace code to FINOS (company notice, not independently confirmed)"
verify_after: 2027-03-11
founded: "2021 (as Gamestonk Terminal; renamed OpenBB 2022)"
hq: unverified
funding: "$8.5M seed, 2022-03-29 (OSS Capital, angels incl. Ram Shriram)"
hf_traction: "Named: Causeway Capital Management (long-only, testimonial, homepage 2026-12-11); Angeles Investments (testimonial, 2026-07-20); unnamed $6.4B AUM firm (TechCrunch, 2024-10-07)"
asset_classes: [multi-asset]
data_types: [ai-research]
delivery: [web-app, python-sdk, api, excel-add-in, mcp-server, cloud-share]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [freemium, enterprise, usage]
free_tier: "Community Edition free (hosted, 20 Copilot queries/day per 2026-07-20 pricing page); open-source ODP under Apache 2.0"
redistribution: unverified
ai_use_terms: "permitted: Copilot, agents and Workspace MCP are product features; bring-your-own LLM key on Pro (2026-07-20)"
available_via: []
direct: "true"
rating: 3
rating_note: Real platform with open-source base and Snowflake listing; few named buy-side clients, and the product is moving to a non-profit.
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

Open-source financial data-integration layer plus a commercial analyst workspace and AI agents, aimed at buy-side teams. It began in 2021 as the open-source "Gamestonk Terminal" and was renamed OpenBB in early 2022 ([funding source](../../raw/sources/2026-07-20-openbb-funding.md)). As of 2026-12-11 the products are OpenBB Workspace (dashboards for analysts and AI agents), the Open Data Platform (ODP, Apache 2.0), Copilot, an Excel add-in and a Snowflake Native App ([homepage](../../raw/sources/2026-12-11-openbb-homepage-oss-transition.md)). It does not sell market data itself: it connects firms' own and third-party feeds.

## Data & coverage

No proprietary dataset. ODP "connects data once and exposes it everywhere" from vendor, database, internal and public sources; the provider list was not on the pages read (unverified) ([GitHub summary](../../raw/sources/2026-12-11-openbb-github-snowflake.md)). Coverage depends on the data the firm licenses and connects.

## Delivery & access

- Python package (`pip install openbb`), local REST server, Excel add-in, web Workspace, and a Workspace MCP server announced 2026-05-26.
- Deployment: hosted (pro.openbb.co), private cloud/VPC, on-premises, or a Snowflake Native App on Snowflake Marketplace (announced 2026-02-10; pay-as-you-go billed via the customer's Snowflake account from 2026-04-29, seat price not stated).
- Listed through [Snowflake Marketplace](snowflake-marketplace.md) as an application, not as a dataset; `available_via` left empty pending a source that shows data sold that way.

## AI readiness

Copilot and agents run on the customer's governed data within Workspace; Pro allows unlimited fair-use Copilot queries or a bring-your-own API key ([pricing, 2026-07-20](../../raw/sources/2026-07-20-openbb-pricing.md)). Workspace MCP (2026-05-26) and ODP's MCP output let outside agents use the same connections. OpenBB claims SOC 2 Type II and no vendor access to customer data. Licence of any underlying third-party data is set by those providers, not OpenBB.

## Traction

- Causeway Capital Management (long-only manager, stated $67B AUM per OpenBB's own marketing) testimonial on the homepage as of 2026-12-11.
- Angeles Investments testimonial on the pricing page, 2026-07-20.
- TechCrunch, 2024-10-07: about 50,000 community users, Pangaea Logistics as an enterprise customer, one unnamed $6.4B AUM investment firm ([source](../../raw/sources/2026-07-20-openbb-funding.md)).
- Seed round $8.5M, 2022-03-29 (recorded, not scored). No independent customer list found; no named hedge fund.

## Position

Sits in [Terminals & Platforms](../categories/terminals-platforms.md) as a bring-your-own-data alternative to a terminal: the buyer still licenses data elsewhere. Cheaper to start (free open-source core) but needs engineering effort. Rated 3: real, widely known open-source project, but named buy-side evidence is thin and the commercial entity's future is in flux.

## Flags

- **Ownership change (unconfirmed).** A notice dated 2026-10-01 on the homepage says OpenBB is being open-sourced under a permissive license, stewardship is moving to non-profit OpenBQ, and the Workspace codebase to FINOS. Only OpenBB's own site was found; the date of any transfer and the future of the paid hosted product are unverified. The pricing page now redirects to the homepage, so the 2026-07-20 tiers may be out of date. `verify_after` set to 2027-03-11.
- A GitHub README at github.com/OpenBB-finance/OpenBB states Apache 2.0; the homepage notice says "permissive license" for the wider suite. Treat licence of Workspace/Copilot as unverified until the move completes.
- Headquarters: not stated in any source read.
- Per the seed sheet (2026-12-11): "Independent". Consistent with OpenBB Inc. on the homepage footer, but see the transition flag.

## Sources

- [openbb-funding](../../raw/sources/2026-07-20-openbb-funding.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki, read)
- [openbb-homepage](../../raw/sources/2026-07-20-openbb-homepage.md) (retrieved 2026-07-20; imported, read)
- [openbb-pricing](../../raw/sources/2026-07-20-openbb-pricing.md) (retrieved 2026-07-20; imported, read)
- [openbb homepage and open-source transition notice](../../raw/sources/2026-12-11-openbb-homepage-oss-transition.md) (retrieved 2026-12-11)
- [openbb GitHub and Snowflake app](../../raw/sources/2026-12-11-openbb-github-snowflake.md) (retrieved 2026-12-11)

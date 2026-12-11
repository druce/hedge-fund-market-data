---
name: Kpler
slug: kpler
kind: vendor
aka: []
website: https://www.kpler.com/
company: null
parent_page: null
categories: [commodities-physical-flows]
subcategory: null
listed: true
status: independent
ownership_note: "Management majority-owned; Sixth Street minority (over $1.5bn of shares, completed 2026-11-20); Insight Partners remains a shareholder; Five Arrows exited"
verify_after: null
founded: 2014
hq: unverified
funding: "Sixth Street minority growth equity, over $1bn announced 2026-06-03, over $1.5bn completed 2026-11-20; Insight Partners investor since 2022"
hf_traction: unverified
asset_classes: [commodities, equities]
data_types: [physical-flows, commodity-prices, alternative-data]
delivery: [api, cloud-share, web-app]
history_depth: "inconsistent on vendor site: 15+ years vs 10+ years; ICE listing says since 2018"
latency: [unverified]
point_in_time: unverified
pricing_model: [unverified]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 4
rating_note: "Category-defining physical-flow vendor (~1,000 staff, 40+ commodities); named users are banks/corporates, no funds named"
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Physical commodity-flow intelligence platform tracking cargoes, vessels and terminals across energy, dry bulk, metals, agriculture and power. Kpler was founded in 2014 and pioneered LNG cargo tracking; it describes itself as "a leading provider of global physical trade intelligence data and analytics" and, as of 2026-11-20, a team approaching 1,000 people across 41 countries ([source](../../raw/sources/2026-12-11-kpler-sixth-street-investment.md)). It also operates MarineTraffic as a second platform.

## Data & coverage

Per the vendor's financial-sector page (2026-12-11): 40+ commodities (crude oil, refined products, LNG, coal, iron ore, dry bulk, corn); trade flows, crude quality and grade, refinery runs, production and supply-demand datasets, with equity datasets mapped to listed companies. Claimed scale: 2.8k+ trades tracked daily, 480+ buyers and sellers, 19k+ terminals (company claims). History depth is stated inconsistently (15+ years vs 10+ years); a distributor listing says since 2018. See [source](../../raw/sources/2026-12-11-kpler-financial-offering.md). Point-in-time treatment: unverified.

## Delivery & access

Kpler APIs with a developer portal, a cloud database described as compatible with Snowflake (Snowflake data share also listed), and the Commodity Terminal web and mobile apps. ICE lists the dataset in its developer catalogue, delivered via ICE Connect and ICE Data API, daily, history since 2018 ([source](../../raw/sources/2026-12-11-kpler-financial-offering.md)). No pricing is published; access is by demo request. Whether Kpler is listed on the Snowflake Marketplace is not confirmed by a source I could open (the Snowflake blog returned 403), so `available_via` is left empty. Latency is described only as "real-time"; no figure.

## AI readiness

Kpler Copilot is an assistant embedded in the terminal. A Kpler MCP lets LLMs (Claude, ChatGPT, Gemini named) turn plain requests into API calls, returning the data source for each call; access by request. The page states no licence terms on LLM use; Terms of Use and Master Agreement were not read, so `ai_use_terms` is unverified ([source](../../raw/sources/2026-12-11-kpler-ai-mcp.md)).

## Traction

Logos on Kpler's financial page (2026-12-11) include Goldman Sachs and Mercuria among corporates and energy firms, plus a BNP Paribas commodity strategist testimonial. No hedge funds are named; hf_traction is unverified. Company says it serves "thousands of organisations" (claim).

## Position

Sixth Street completed a minority investment of over $1.5bn of shares on 2026-11-20 (announced 2026-06-03 as "over $1 billion"), with management keeping majority control, Insight Partners staying on and Five Arrows exiting. Funding is recorded, not scored. Commonly compared with other physical-flow and price-reporting vendors in [Commodity Price Reporting & Physical Flows](../categories/commodities-physical-flows.md).

## Flags

- Per the seed sheet (2026-12-11): "Independent (Insight Partners; Sixth Street $1.5B+ investment 2026-11)". Confirmed by Kpler's 2026-11-20 release: deal completed; the seed omits that Five Arrows exited and that management is majority owner.
- HQ not stated in sources (London dateline on the completion release, Brussels on the announcement); left unverified.
- History depth inconsistent on Kpler's own site (15+ vs 10+ years).
- Third-party claim (agentman.ai) that Kpler's licence restricts feeding data to public LLMs is unverified.
- `available_via`: Snowflake Marketplace listing unconfirmed; ICE distribution confirmed but `ice` is not in the available_via vocabulary.

## Sources

- [Sixth Street investment and ownership](../../raw/sources/2026-12-11-kpler-sixth-street-investment.md) (retrieved 2026-12-11)
- [Financial-sector offering, coverage, delivery](../../raw/sources/2026-12-11-kpler-financial-offering.md) (retrieved 2026-12-11)
- [Kpler AI: Copilot and MCP](../../raw/sources/2026-12-11-kpler-ai-mcp.md) (retrieved 2026-12-11)

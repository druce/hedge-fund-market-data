---
name: PitchBook
slug: pitchbook
kind: product
aka: []
website: https://pitchbook.com
company: Morningstar
parent_page: morningstar
categories: [due-diligence-data-room]
subcategory: null
listed: true
status: subsidiary
ownership_note: "Morningstar completed its acquisition of PitchBook Data, Inc. on 2016-12-01 (press release); now Morningstar's PitchBook segment."
verify_after: null
founded: unverified
hq: "Seattle, US (as of 2016-12)"
funding: unverified
hf_traction: unverified
asset_classes: [private-markets, equities]
data_types: [private-markets-data, entity-data, fundamentals, estimates, broker-research]
delivery: [web-app, api, flat-files-sftp, excel-add-in, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [per-seat, enterprise]
free_tier: unverified
redistribution: unverified
ai_use_terms: unverified
available_via: []
direct: unverified
rating: 3
rating_note: "Morningstar segment, $671.8M FY2025 revenue; private-markets standard, but hedge-fund buyers not named; fits DD niche only partly."
rating_date: 2026-12-11
seed_refs: [curator-addition-2026-12-11]
last_verified: 2026-12-11
---

## What it is

Private-capital-markets data and research platform covering venture capital, private equity and M&A, with public-company data from Morningstar added. It is sold mainly to private-markets investors, advisers and corporates; hedge-fund use is not evidenced in the sources cached. It sits in this category as a company and deal due-diligence source rather than a data-room tool.

## Data & coverage

Per Morningstar's 2016-12-01 release, PitchBook provides data, research and technology on private capital markets (VC, PE, M&A) ([acquisition](../../raw/sources/2026-12-11-pitchbook-morningstar-acquisition.md)). In 2017 it integrated 50,000+ Morningstar public datasets: public company fundamentals, equity research reports and consensus estimates ([products](../../raw/sources/2026-12-11-pitchbook-products-integration.md)). Geography, history depth, point-in-time and update frequency: unverified.

## Delivery & access

Morningstar's FY2025 10-K says PitchBook pricing is mainly by licensed user, and direct data products are priced by data volume and technical specification ([10-K](../../raw/sources/2026-12-11-morningstar-fy2025-10k-business.md)). Vendor pages (seen only via search summary, site blocks fetchers) list a web platform, an API, a bulk Data Feed, and Excel/PowerPoint/Chrome add-ins ([products](../../raw/sources/2026-12-11-pitchbook-products-integration.md)). Sold direct by Morningstar's PitchBook segment ([Morningstar](morningstar.md)). No aggregator listing found. Free tier: unverified.

## AI readiness

Vendor pages (search summary only) describe a PitchBook Data MCP and LLM connectors for Claude, ChatGPT, Microsoft 365 Copilot, Perplexity and Hebbia; the premium connector needs a PitchBook licence plus an enterprise licence with the AI partner and SSO, and a lighter connector exposes a limited dataset without a licence ([products](../../raw/sources/2026-12-11-pitchbook-products-integration.md)). Licence terms for training or RAG: unverified.

## Traction

Morningstar's PitchBook segment reported FY2025 revenue of $671.8M (+8.6%) and adjusted operating income of $210.1M ([FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md)). At acquisition (2016-12) it had about 1,800 clients and 600 staff ([acquisition](../../raw/sources/2026-12-11-pitchbook-morningstar-acquisition.md)). No hedge funds named in any source. Funding: n/a (acquired 2016, price reportedly about $180M, trade press).

## Position

Large, established source for private-company and deal data, owned by [Morningstar](morningstar.md). Closest wiki peers in the category are data-room and diligence agents, which do different jobs; PitchBook supplies the underlying company and deal data rather than document review. Buyers with a hedge-fund mandate should check how much private-markets coverage they need before paying per seat.

## Flags

- Ownership now cited to a source (2016-12-01 completion release); the scaffold flag is resolved.
- Added by the curator 2026-12-11 after Phase 7 found no row for it. Primary category `due-diligence-data-room` is a loose fit (data source, not data-room software); curator may prefer another category.
- Delivery and MCP details come from search summaries because pitchbook.com returns 403; confirm on the vendor site.
- Pre-/post-acquisition price differs by source: about $180M paid for the ~80% not already owned vs $225M company value (fact sheet, seen via search summary).
- No open item in CLAUDE.md names PitchBook.

## Sources

- [Morningstar completes PitchBook acquisition](../../raw/sources/2026-12-11-pitchbook-morningstar-acquisition.md) (retrieved 2026-12-11)
- [PitchBook products and integrations](../../raw/sources/2026-12-11-pitchbook-products-integration.md) (retrieved 2026-12-11)
- [Morningstar FY2025 10-K business](../../raw/sources/2026-12-11-morningstar-fy2025-10k-business.md) (retrieved 2026-12-11)
- [Morningstar FY2025 results](../../raw/sources/2026-12-11-morningstar-fy2025-results.md) (retrieved 2026-12-11)

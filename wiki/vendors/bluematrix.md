---
name: BlueMatrix
slug: bluematrix
kind: parent
aka: [BlueMatrix (direct broker research feeds)]
website: https://www.bluematrix.com
company: null
parent_page: null
categories: [sell-side-research]
subcategory: null
listed: true
status: pe-owned
ownership_note: "Thoma Bravo is majority shareholder (per BlueMatrix close release, 2026-11-12)"
verify_after: null
founded: 1999
hq: Durham
funding: PE-backed (Thoma Bravo); Golub Capital debt financing for 2025-01 deal
hf_traction: "Company claim 2025-01: connects asset and wealth managers with nearly 1,000 research firms; 2026-10: over 1,000 institutions, 7,000+ analysts. No named hedge funds found; named clients are sell-side"
asset_classes: [multi-asset]
data_types: [broker-research, transcripts, audio-events, news, filings, ai-research]
delivery: [api, web-app, mcp-server]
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
rating_note: Largest research-publishing platform per own claim (1,000+ institutions, 1999); named clients sell-side, no named funds
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv]
last_verified: 2026-12-11
---

## What it is

Publishing and distribution platform for sell-side investment research, used by brokers and research providers to author, compliance-check and deliver research to asset managers. BlueMatrix describes itself as the world's largest publisher of investment research, connecting asset and wealth managers with nearly 1,000 research firms in more than 50 countries (company claim, 2025-01-22). It was founded in 1999 and is headquartered in Durham; Thoma Bravo is its majority shareholder as of 2026-11-12. Since 2025 it has bought Street Context, FactSet's RMS Partners business and Aiera.

## Products & bundle

| Product | Role | Wiki page |
|---|---|---|
| Creator | Research authoring, compliance and approval; "RIXML native, MiFID II compliant" | none (homepage, 2026-12-11) |
| BlueMatrix Live API | Central API for entitled, machine-readable research consumption; entitlements enforced per call | none |
| Portal (incl. AI Search & Chat, Portal Connect MCP) | Branded storefront for research; AI features listed as live, no details given | none |
| Street Context | Email deliverability and engagement analytics (acquired 2025-01-22) | [Street Contxt](street-contxt.md) |
| RMS Partners | Research authoring / modeling platform bought from FactSet (announced 2025-09-16) | none |
| Aiera | AI research platform: broker research, expert insights, live events, transcripts, filings, news (acquisition completed 2026-11-12) | [Aiera](aiera.md) |

Third-party content: BlueMatrix is a distribution layer for content owned by research providers ("hundreds of sell-side firms" via the Live API). It does not originate the research. Aiera is described as backed by ten global research providers. Under the RMS deal, FactSet became BlueMatrix's preferred data provider (2025-09-16). The pages for Street Contxt and Aiera carry no `parent_page` link yet; the main session sets that.

## Data & coverage

Content is broker and sell-side research from providers that publish through BlueMatrix, plus (via Aiera) transcripts, events, filings, expert insights and news. The homepage coverage statistics (documents and emails per year, share of North American research) did not render; counts are `unverified`. History depth and point-in-time: unverified.

## Delivery & access

Research reaches readers through Portal and email, with entitlements enforced and engagement measured. The Live API gives programmatic access to entitled research. Portal Connect MCP is listed as live on the homepage (2026-12-11) with no documentation found. Pricing is not published. Not listed as available through Bloomberg, FactSet, LSEG or the other aggregators in the cached sources. Buyers license through the provider relationship; clients are the research producers and recipients, so the buy-side typically gets content through its brokers' entitlements.

## AI readiness

The Aiera announcement (2026-10-08) describes "governed AI distribution": research structured for machine-readable delivery, with declared rights, persistent attribution from authoring and an auditable record of consumption. The Live API returns machine-readable output. Specific LLM-use, training or RAG licence terms: unverified.

## Traction

Company claims: over 1,000 financial institutions and over 7,000 analysts (2026-10-08); customers in more than 50 countries. Named clients on the homepage (2026-12-11) are Jefferies, Santander, B. Riley, BMO, Raiffeisen and Oppenheimer, all sell-side. No named hedge fund customers found.

## Position

A roll-up under Thoma Bravo: Street Context (2025-01), RMS Partners (2025-09), Aiera (2026-11), moving from sell-side publishing into buy-side consumption and AI distribution. Its position is that of an intermediary between research producers and consumers, not a competitor to aggregators of sell-side research on the buy-side desktop. Rated 4 on scale and category position; buy-side adoption is claimed, not named.

## Flags

- Seed-sheet deal list (Street Context 2025-01, FactSet RMS 2025-09, Aiera 2026-11) now sourced. Street Context closed effective 2025-01-22; Aiera closed 2026-11-12; the RMS release says "announced the acquisition" and does not state a close, so RMS close is unconfirmed. WatersTechnology and Nasdaq coverage seen as search titles only.
- Seed sheet says Aiera deal was 2026-11; sources show announcement 2026-10-08 and close 2026-11-12.
- Homepage statistics did not render; no figure beyond the press releases is cited.
- Funding: Golub Capital debt for the Street Context deal; Thoma Bravo stake size unverified.

## Sources

- [Homepage](../../raw/sources/2026-12-11-bluematrix-homepage.md) (retrieved 2026-12-11)
- [Street Context acquisition](../../raw/sources/2026-12-11-bluematrix-street-context-acquisition.md) (retrieved 2026-12-11)
- [RMS acquisition](../../raw/sources/2026-12-11-bluematrix-rms-acquisition.md) (retrieved 2026-12-11)
- [Aiera acquisition](../../raw/sources/2026-12-11-bluematrix-aiera-acquisition.md) (retrieved 2026-12-11)

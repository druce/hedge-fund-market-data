---
name: Hudson Labs
slug: hudson-labs
kind: vendor
aka: []
website: https://www.hudson-labs.com/
company: null
parent_page: null
categories: [research-qa]
subcategory: public-equity-ai-analysts
listed: true
status: independent
ownership_note: null
verify_after: null
founded: 2019
hq: Toronto, Canada (per Latka aggregator profile; not stated on company site)
funding: Backed by Y Combinator, Good News Ventures, FoundersX Ventures; amounts undisclosed
hf_traction: Hedge-fund testimonial from Princeton Value Partners (site, 2026-07-28); ~100 hedge fund clients, unnamed, per podcast summary 2026-08-06; beta with funds representing $1T+ AUM, company claim 2025-09
asset_classes: [equities]
data_types: [filings, transcripts, ai-research, research-search, kpis]
delivery: [web-app, mcp-server]
history_depth: unverified
latency: [unverified]
point_in_time: unverified
pricing_model: [subscription, enterprise]
free_tier: 14-day trial of Core plan, card required (2026-12-11)
redistribution: unverified
ai_use_terms: 'permitted: customer data, prompts and searches not used to train models (company statement, 2026-12-11)'
available_via: []
direct: 'true'
rating: 3
rating_note: Small independent AI filings analyst, ~$1.7M est. ARR; named small-fund users and claimed ~100 HF clients, none verified
rating_date: 2026-12-11
seed_refs: [survey-market-data.csv, aisurvey-import]
last_verified: 2026-12-11
---

## What it is

AI equity-research assistant for U.S. public companies that answers questions from SEC filings, transcripts and decks, with each answer traced to a source. It was formerly called Bedrock AI (per aggregator profiles). Products as of 2026-12-11: the Co-Analyst, AI search and screening, guidance and catalyst tracking (beta, 100 largest U.S. companies), and forensic risk scores built from 10-K and 10-Q signals ([pricing & product page](../../raw/sources/2026-12-11-hudson-labs-pricing.md)).

## Data & coverage

- Coverage: "10,000+ U.S. issuers and ADRs" (company claim, 2026-12-11). Inputs are filings, transcripts and presentations; restatement-adjusted numbers are offered ([homepage extract](../../raw/sources/2026-07-20-hudson-labs-homepage.md)).
- U.S. only on the sources read. Point-in-time treatment, history depth and latency: unverified.

## Delivery & access

- Web app; results can be shared by link, copied to Excel or emailed by scheduled agents. An MCP connector lets Claude query Hudson Labs data, listed as an Institutional feature. The pricing and product pages read on 2026-12-11 do not mention an API ([pricing](../../raw/sources/2026-12-11-hudson-labs-pricing.md)).
- Not found in the sources read on any aggregator marketplace (`available_via` empty).

## AI readiness

- The product is itself LLM-based. Company statement: customer data, prompts and search activity "are never used to train AI or machine learning models"; connected documents are encrypted. Controls "aligned with SOC 2" (not a stated certification).
- MCP access for Claude on Institutional plans. Licence terms for feeding Hudson Labs output into a fund's own models: unverified (Terms of Service not read).

## Traction

- Company claims "$600B+" managed by customer institutions on its site, and "hundreds of institutional investors" on its about page; a 2025-09 press release says beta testing involved funds with over $1T AUM ([traction re-check](../../raw/sources/2026-07-28-hudson-labs-traction.md)).
- Named testimonials: Princeton Value Partners (a hedge fund established 2020, identity independently corroborated), Telos Research, Enhancing Capital, Fundamental Edge, and a plaintiffs' law firm (Kirby McInerney).
- A podcast summary dated 2026-08-06 says "around 100 hedge fund clients", unnamed and unverified ([podcast summary](../../raw/sources/2026-12-11-hudson-labs-pitchthepm.md)).
- Latka estimates ARR of about $1.7M and 11 employees at 2024-12 (third-party estimate, [traction](../../raw/sources/2026-07-20-hudson-labs-traction.md)).

## Position

Small, independent specialist in the public-equity AI analyst niche, competing on citation-backed answers and forensic risk scoring rather than breadth. Pricing starts at $99/month for individuals (25 queries per day), with custom Institutional pricing (no figure listed) as of 2026-12-11. Scale and verified buy-side adoption are modest, so rated 3.

## Flags

- Per the seed sheet (2026-12-11): "Independent". Consistent with the sources read, but no source states ownership explicitly; status `independent` is inferred from absence of any acquirer.
- Latka lists a $5M "M&A Offer" valuation (2025); no corroborating acquisition announcement found as of 2026-07-20 or 2026-12-11. Treated as unconfirmed.
- Founding: about page says 2019; homepage says launched 2021. Founders differ by source (Latka-era snippets add Heather Judd; the about page lists Bennatti and Pai).
- Funding amounts undisclosed; HQ comes from a third-party profile only.
- "$99/month, 2 months free on annual" does not reconcile with $1,188 annual price.

## Sources

- [hudson-labs-pricing](../../raw/sources/2026-12-11-hudson-labs-pricing.md) (retrieved 2026-12-11)
- [hudson-labs-pitchthepm](../../raw/sources/2026-12-11-hudson-labs-pitchthepm.md) (retrieved 2026-12-11)
- [hudson-labs-about](../../raw/sources/2026-07-20-hudson-labs-about.md) (retrieved 2026-07-20; imported from the sibling aisurvey wiki)
- [hudson-labs-homepage](../../raw/sources/2026-07-20-hudson-labs-homepage.md) (retrieved 2026-07-20; imported)
- [hudson-labs-traction](../../raw/sources/2026-07-20-hudson-labs-traction.md) (retrieved 2026-07-20; imported)
- [hudson-labs-traction](../../raw/sources/2026-07-28-hudson-labs-traction.md) (retrieved 2026-07-28; imported)

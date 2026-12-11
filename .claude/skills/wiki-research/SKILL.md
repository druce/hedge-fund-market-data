---
name: wiki-research
description: Research one vendor/product end to end for the hedge-fund data wiki — web search, cache 1–3 dated sources to raw/sources/, fill the page's frontmatter and eight body sections, rate it, update the category Landscape, sync, lint, log and commit. Use when asked to research, fill in, verify or refresh a vendor page, and as the per-vendor brief for research fan-out subagents.
---

# wiki-research

One vendor, start to finish. The output is a page a data buyer can act on, with every volatile
claim dated and anchored to a cached source.

## Hard rules

- **No source, no claim.** A fact not in a file under `raw/sources/` does not go in the page.
  Unknowns stay `unverified`. "Couldn't find" ≠ "doesn't exist".
- **M&A discipline.** No acquisition becomes fact without a primary source (press release,
  filing, acquirer site). Announced ≠ closed: `status: acquired-pending`, `verify_after`, and
  "agreed to acquire" in prose. Research agents have invented future-dated deals; distrust any
  deal you cannot open the primary source for.
- **Seed claims are leads, not facts.** Cite the seed sheet only as "per the seed sheet".
- **Contradictions are flagged** under `## Flags`, never silently resolved.
- **Funding is recorded, never scored.** Rate by CLAUDE.md §Rating. `hf_traction: unverified`
  weighs against a high tier but is not a hard cap: sources of record, category standards and
  category-defining scale may rate 4–5, with the evidence named in `rating_note`. When torn,
  pick the lower tier.
- **`hf_traction` is dated evidence or `unverified`**, never a label such as "documented".
- **No inferred vocab values.** `latency`, `delivery`, `point_in_time` and the rest come from a
  source statement, not from marketing adjectives; otherwise `unverified`.
- **Never rename the slug.** A new official name → change `name`, keep the old in `aka`.
- **Plain voice.** No vendor superlatives; neutral and comparative.
- A fan-out subagent writes **only** its own `wiki/vendors/<slug>.md` and its `raw/sources/`
  files, and returns the summary in step 7. Everything else is the main session's.

## Loop

1. **Read** the page, its row in `vendors.csv`, the category page, and any parent page.
2. **Search**: official site, pricing page, API docs / data dictionary, terms & licence pages,
   marketplace listings (Snowflake, Databricks, Bloomberg/FactSet/LSEG partner catalogues),
   owner press releases and filings, trade press (WatersTechnology, Risk.net, Traders Magazine,
   Reuters/Bloomberg/FT), and evidence of hedge-fund / asset-manager use.
3. **Cache 1–3 load-bearing sources** as `raw/sources/YYYY-MM-DD-<slug>-<topic>.md`
   (date = today): `URL:`, `Retrieved:`, `Good for:` lines, then the relevant extracted text only.
   Never edit an existing source file; add a new one.
4. **Fill frontmatter** (SCHEMA.md §2.1). Data-buyer fields from the vendor's own docs: pricing
   page → `pricing_model`, `free_tier`; terms → `redistribution`, `ai_use_terms`; docs →
   `delivery`, `latency`, `history_depth`, `point_in_time`; listings → `available_via` (only
   slugs in taxonomy.yaml `vocab.available_via`). Quote `"yes"`/`"no"`/`"true"`/`"false"`.
   Set `last_verified` and `rating_date` to today.
5. **Write the body**: the eight sections in order. `## What it is` leads with the noun
   (its first sentence becomes the Landscape one-liner). `## Delivery & access` names the
   aggregators that carry it, linked. `## AI readiness` quotes or paraphrases the licence clause
   on LLM/agent use, training and RAG. `## Sources` lists each cached file as a relative link
   with its retrieval date. Links are relative Markdown, never `[[wikilinks]]`, never outside
   the repo.
6. **Subcategory**: propose one (primary category's `subcategories` keys) in the summary; the
   curator's CSV `Subcategory` cell decides, and the page mirrors it.
7. **Return / record** a summary: slug, rating, rating_note, status, ownership_note, direct,
   available_via, subcategory proposal, open flags.
8. **Main session only**: update the category page's prose sections if the vendor changes the
   picture, update the parent page's `## Products & bundle` row, run
   `python3 scripts/wiki-sync.py && python3 scripts/wiki-lint.py`, append
   `- YYYY-MM-DD HH:MM [research] <slug>: page written, N sources cached` (and `[open]` lines for
   unresolved flags), commit `research: <slug>` (or `research: <cluster>` for a batch).

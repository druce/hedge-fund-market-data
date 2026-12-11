---
name: wiki-query
description: Answer a buyer's question from the hedge-fund data wiki — which vendors cover X, what is only available via Bloomberg/FactSet/LSEG, cheapest route to Y, AI/LLM licence terms — citing wiki pages with relative links, and file real cross-cutting syntheses under wiki/comparisons/. Use for any question about vendors, categories, bundles, pricing or licensing that the wiki should answer.
---

# wiki-query

## Hard rules

- **Answer from the wiki**, citing pages as relative links (`[Databento](wiki/vendors/databento.md)`).
  If the wiki says `unverified`, say so — do not fill the gap from memory. Offer `wiki-research`
  for the gap instead.
- Carry dates: "as of 2026-12-11 per [page](…)" for prices, ownership and licence terms.
- Flags on a page (pending deals, contradictions) travel into the answer.

## Loop

1. Locate: `vendors.csv` (by Category/Subcategory/Rating), `index.md`, category Landscape tables,
   then `grep -ril` across `wiki/` for fields (`available_via`, `ai_use_terms`, `free_tier`…).
2. Read the relevant pages' frontmatter and sections; prefer parent pages for "what does the
   bundle include" and `## Aggregator vs direct` on category pages.
3. Answer: one-line finding first, then a compact table with links.
4. If the answer is a reusable synthesis (spans ≥ 3 vendors or 2 categories), offer to file it
   as `wiki/comparisons/<slug>.md` (SCHEMA.md §5: frontmatter, bold one-sentence finding,
   tables whose claim cells link the sourcing vendor page); then sync, lint, log
   `[research] comparison <slug>`, commit.

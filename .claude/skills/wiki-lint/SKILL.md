---
name: wiki-lint
description: Run the hedge-fund data wiki's health checks (scripts/wiki-lint.py, SCHEMA.md §7) and fix or explain every finding — frontmatter, body sections, vocab, categories, available_via, parents, pending deals, register consistency, ratings, staleness, duplicates, links, taxonomy.md drift, autosave junk. Use at the end of every batch, before a commit, or when asked to lint, validate or check the wiki.
---

# wiki-lint

## Hard rules

- **Fix the page, not the check.** Lint rules change only with SCHEMA.md, in the same commit.
- **Never invent a source to silence SRC**, and never bump `last_verified` to silence STALE
  without re-checking the sources.
- **REG mismatch on Category/Subcategory: the CSV wins** — re-map the page. On a label revert,
  add the label to `aka`.
- Every finding left at the end is explained in log.md, one `[lint]` line each (or one line per
  code with the list of pages).

## Loop

1. `python3 scripts/wiki-sync.py` (derived files first — many COUNT/RATING/REG findings are
   just drift), then `python3 scripts/wiki-lint.py`. Note the counts.
2. Work by code:

| Code | Fix |
|---|---|
| `FM-PARSE` / `FM-MISSING` | repair YAML (quote `:`/`#`); add the key as `unverified` (or `null` where allowed) |
| `BODY` | add the missing `##` section with `Unverified.`; reorder |
| `VOCAB` | use a taxonomy.yaml value; quote yes/no/true/false; a genuinely new value goes into taxonomy.yaml first (log `[taxonomy]`) |
| `CATEGORY` | fix the slug, or (curator) add the category/subcategory to taxonomy.yaml |
| `VIA` / `PARENT` | point at a real parent/aggregator page or remove |
| `PENDING` | `verify_after` passed: run `wiki-update` to check for a close |
| `REG` | create the missing page/row, re-map the primary category, fix duplicate rows |
| `RATING` | page is the source: fix the page, then sync; keep `rating_note` ≤ 140 chars |
| `STALE` | re-verify via `wiki-research` (warning) |
| `DUP` | merge into one page; the other name goes to `aka` (ask before deleting a page) |
| `LINK` / `WIKILINK` | relative Markdown link inside the repo; never link a sibling wiki |
| `COUNT` | run wiki-sync |
| `SIZE` | propose subcategories or a split in log.md; the curator decides (warning) |
| `SRC` | cache a source or return the fields to `unverified` |
| `TAXMD` | `python3 scripts/gen_taxonomy_md.py` |
| `JUNK` | `git rm --cached` the autosave file |

3. Re-run until clean; `python3 -m pytest tests/ -q` if scripts changed.
4. Log `- YYYY-MM-DD HH:MM [lint] N fixed (codes); M remaining: <why>`. Commit `lint: …`.

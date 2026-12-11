---
name: wiki-create
description: Scaffold a new page in the hedge-fund data wiki — vendor, product, parent, aggregator or category — from the SCHEMA.md templates, with every unknown field `unverified`, plus its vendors.csv row, index and log entries. Use when a curator-approved vendor/product needs a page, when a category is added to taxonomy.yaml, or when Phase 4 scaffolding runs.
---

# wiki-create

Creates the page skeleton only. Research is `wiki-research`'s job; a scaffold asserts nothing.

## Hard rules

- **Slug is permanent.** Derive it with `wikilib.slugify(name)` (CLAUDE.md §Naming); compound
  labels take the official product name and keep the label in `aka`. Check `docs/slug-table.csv`
  and `wiki/vendors/` for an existing page under another name first — name variants are `aka`,
  never a second page.
- **No claims.** Every data-buyer field is `unverified`; every body section is `Unverified.`
  The only seed-derived values are `name`, `website`, `categories`, and a provisional `rating`
  whose `rating_note` says `Seed-sheet rating; not yet researched.`
- **Category flows CSV → wiki.** A listed page's primary category is its row's `Category`.
- Only the main session writes `vendors.csv`, `index.md`, `log.md` and category pages.

## Loop

1. **Decide kind and slug.** `vendor` (the row *is* the company), `product` (set `company`,
   `parent_page`), `parent` (taxonomy.yaml `parents`), `aggregator` (`aggregator_pages`).
2. **Write the page** with `python3 scripts/scaffold.py` (bulk, from `docs/slug-table.csv`) or
   by hand from SCHEMA.md §2 for a one-off. Parent pages add `## Products & bundle`; aggregator
   pages add `## Datasets available`.
3. **Register:** a listed page needs exactly one `vendors.csv` row (category label exact, empty
   Subcategory unless the curator set one). If the CSV label ≠ page `name` and does not contain
   it, put the label in `aka:` or the next sync reverts it.
4. **Category page** (new category only): SCHEMA.md §4 frontmatter and sections, Landscape header
   exact; add to `taxonomy.yaml` first and run `python3 scripts/gen_taxonomy_md.py`.
5. `python3 scripts/wiki-sync.py && python3 scripts/wiki-lint.py`.
6. Log `- YYYY-MM-DD HH:MM [scaffold] <slug>: page created (kind, category)`. Commit
   `scaffold: <category>` (one commit per category in bulk runs).

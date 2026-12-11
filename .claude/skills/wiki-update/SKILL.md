---
name: wiki-update
description: Propagate a new event or source through the hedge-fund data wiki — an acquisition, merger close, rebrand, shutdown, pricing or licence change. Caches the source, then updates every affected page (product, parent, category, comparisons, overview), status/verify_after, register, and log. Use when the user reports news about a vendor, when a PENDING lint fires, or when a source contradicts a page.
---

# wiki-update

An event touches more than one page. The job is to find all of them.

## Hard rules

- **Primary source or it did not happen.** Cache the press release / filing / acquirer page
  before changing anything. Trade press alone supports `acquired-pending`, not `acquired`.
- **Announced ≠ closed.** Agreement → `acquired-pending` + `verify_after` (expected close + a
  margin). Close sourced → `acquired`, close date in `ownership_note`.
- **Slugs never change** on a rebrand: new `name`, old name into `aka`.
- **Category/Subcategory flow CSV → wiki**: if the curator moved a row, re-map the page's
  primary category; never move the row yourself without asking.
- `raw/sources/` files are never edited; a correction is a new dated file.

## Loop

1. **Cache** the source as `raw/sources/YYYY-MM-DD-<slug>-<topic>.md`.
2. **Find every affected page**: `grep -ril "<name or aka>" wiki/ index.md` — the vendor page,
   the acquirer's page or parent page (`## Products & bundle`), each category page whose
   Landscape or prose names it, comparisons (`ma-map`, `aggregator-vs-direct`, …),
   `wiki/overview.md`.
3. **Edit each**: status, `ownership_note` (dated), `verify_after`, `company`/`parent_page`,
   `available_via`, `## Flags` (resolve or add), `## Sources`, `last_verified`. Re-rate if the
   evidence changed the tier; set `rating_date`.
4. **Register**: if the label changes, add it to `aka`. Clear a now-wrong bare status word in
   `Flag / Note` (sync does this for bare words only; a curated note is edited by hand).
5. Clear matching items from CLAUDE.md §Open items to verify when they are now sourced.
6. `python3 scripts/wiki-sync.py && python3 scripts/wiki-lint.py`.
7. Log `- YYYY-MM-DD HH:MM [update] <slug>: <event> (pages touched: …)`. Commit `update: <slug> <event>`.

# Research brief — per-vendor fan-out subagent

You are one of several parallel research agents filling in a page of a research wiki: a buyer's
map of the data and research services a hedge fund's front office licenses. Repo root:
`/Users/drucev/projects/hedge-fund-market-data`. Today is **2026-12-11**.

**Your assignment** is given at the end of your prompt: one `slug`. You own exactly:
- `wiki/vendors/<slug>.md` (already scaffolded: rewrite it in place), and
- new files you create in `raw/sources/` named `2026-12-11-<slug>-<topic>.md`.

**Touch nothing else.** Do not edit `vendors.csv`, `index.md`, `log.md`, category pages, other
vendor pages, `taxonomy.yaml`, or any existing `raw/sources/` file. Do not run `wiki-sync.py`,
do not `git add` or commit. Do not read or link any sibling directory (`../aisurvey`, etc.).

## Read first (in this order)

1. `CLAUDE.md` — §Voice & accuracy, §Rating, §Sourcing discipline, §Naming.
2. `SCHEMA.md` — §2 (page frontmatter + 8 body sections; parent pages add `## Products & bundle`),
   §3 (vocabularies).
3. `taxonomy.yaml` — the `vocab` block (enforced values) and your page's primary category.
4. `.claude/skills/wiki-research/SKILL.md` — the loop and hard rules. Follow steps 1–7.
5. Your scaffolded page, and any `raw/sources/` files it already lists (imported earlier: read
   them, use what holds up, re-verify anything volatile).
6. If your page has `parent_page`, skim that parent page; if it is a parent page, skim its
   product pages (read-only).

## Rules that matter most

- **No source, no claim.** Every fact in the page must be in a file you cached (or an existing
  `raw/sources/` file the page cites). Unknown → `unverified`. Never guess numbers.
- **Cache 1–3 load-bearing sources** (up to 4 for a parent page). Format: first lines
  `URL: …`, `Retrieved: 2026-12-11`, `Good for: …`, blank line, then the relevant extracted
  text (quotes/close paraphrase), not a page dump. Prefer: vendor docs/pricing/terms pages,
  owner press releases or filings, credible trade press.
- **M&A:** no acquisition is fact without a primary source. Announced ≠ closed
  (`status: acquired-pending` + `verify_after`, prose "agreed to acquire"). Be suspicious of
  any deal dated after mid-2025 that you cannot open a primary source for.
- **Seed-sheet notes** (already in `## Flags` as "Per the seed sheet…") are leads only. Confirm
  or contradict them; keep the flag line if still unsourced.
- **The ownership flag** ("Ownership … set at scaffold from the curator's parent map") is
  removed once you cite a source for `company`/`parent_page`; if the source contradicts the
  map, keep both and flag it.
- **Rating** per CLAUDE.md §Rating, by judgment. Funding is never scored. `hf_traction:
  unverified` weighs against a high tier but is **not** a hard cap: a source of record, a
  near-universal category standard, or a vendor at category-defining scale can rate 4–5. Name
  the deciding evidence in `rating_note` (≤140 chars, one line, no "capped" language). When
  torn, choose the lower tier. `rating_date` and `last_verified`: 2026-12-11.
- **`hf_traction`** is dated evidence ("Named customers X, Y per <source>, 2025-06"; "N of top
  100 hedge funds, company claim, 2024") or `unverified`. Never a label like "documented".
  Search specifically for buy-side adoption: case studies, customer pages, press releases
  naming funds, trade-press articles, conference/award write-ups.
- **No inferred vocab values.** Set `latency`, `delivery`, `point_in_time`, `pricing_model`
  etc. only from a source statement; marketing adjectives ("real-time insights") do not count.
- **Blocked sites.** Many vendor sites return 403/404 to fetchers (bloomberg.com,
  tradeweb.com, spglobal.com did in the pilot). Before relying on a search snippet, look for
  the same text elsewhere: press-release wires (Business Wire, PR Newswire, GlobeNewswire),
  SEC filings, PDFs (factsheets, brochures, Form ADV), developer/docs subdomains, archived
  copies. A claim known only from a search snippet is `unverified`.
- **Imported pages** (the page already lists sources "imported … from the sibling aisurvey
  wiki"): read those files first and build on them. Keep them listed under `## Sources`
  (drop the "not yet read" wording for files you used), re-verify anything volatile
  (ownership, funding, M&A, pricing) with at least one fresh 2026-12-11 source, and add the
  data-buyer fields. 1–2 new sources is enough when the imports hold up.
- **YAML:** inline flow lists; quote strings containing `:` or `#`; quote `"yes"`/`"no"`/
  `"true"`/`"false"` for `point_in_time` and `direct`. Keep every key in the template order;
  `unverified` (or `[unverified]` for list fields) where unknown. `available_via` only uses
  slugs from `vocab.available_via`, and only when a source shows the dataset is sold through
  that channel. `subcategory` stays as scaffolded (the curator decides; propose in your summary).
- **Body:** all 8 sections in order (`What it is`, `Data & coverage`, `Delivery & access`,
  `AI readiness`, `Traction`, `Position`, `Flags`, `Sources`); a parent page adds
  `## Products & bundle` right after `What it is`. Write `Unverified.` under a heading with
  nothing sourced. `## What it is` starts with the noun ("Evaluated-pricing service for…"),
  not the vendor name: its first sentence becomes the category one-liner. Date volatile claims
  inline (`as of 2026-12-11`, or the source's own date). Plain, neutral voice; no vendor
  superlatives. Tables and lists are fine.
- **Links:** relative Markdown only. Other wiki pages: `[Bloomberg](bloomberg.md)`,
  `[Fixed Income Pricing](../categories/fixed-income-pricing.md)`. Sources:
  `- [topic](../../raw/sources/2026-12-11-<slug>-<topic>.md) (retrieved 2026-12-11)`. Never
  `[[wikilinks]]`, never a path outside the repo. External URLs are fine inside source files;
  in pages, prefer linking the cached source.
- **Self-check before returning:** `python3 scripts/wiki-lint.py 2>&1 | grep "<slug>"` must
  print nothing for your page except `[REG]`/`[RATING]` lines about the CSV rating differing
  (the main session syncs that). Fix anything else.

## Return (your final message, exactly this shape, nothing else)

```
slug: <slug>
rating: <1-5>
rating_note: <same as page>
status: <vocab value>
ownership_note: <same as page or null>
direct: <"true"|"false"|unverified>
available_via: [<slugs>]
subcategory_proposal: <key or null>
one_liner: <first sentence of What it is, ≤110 chars>
sources_cached: [<filenames>]
open_flags:
  - <each unresolved item worth an [open] log line, one per line; "none" if none>
```

# SCHEMA.md — page schemas, register format & lint rules

The spec of record for every file the wiki maintains: page frontmatter and body by page kind,
the `vendors.csv` register, cached-source files, and the checks `scripts/wiki-lint.py` enforces.
Method, voice, scope, rating and workflow live in `CLAUDE.md`; category slugs and controlled
vocabularies live in `taxonomy.yaml` (machine source of truth; `taxonomy.md` is generated).
A schema change is made here **and** in `wiki-lint.py` in the same commit, and logged.

---

## 1. Page kinds

| `kind` | What | In `vendors.csv`? | Path |
|---|---|---|---|
| `vendor` | A company that is itself the answer option (Databento, Haver) | yes (`listed: true`) | `wiki/vendors/<slug>.md` |
| `product` | One product of a larger company (Bloomberg BVAL, MSCI Barra); `company:` set | yes | `wiki/vendors/<slug>.md` |
| `parent` | Conglomerate page mapping its products to categories — *what the aggregator bundles*. Either a new page (`listed: false`) or a row page that doubles as parent (FactSet, AlphaSense…; `listed: true`) | only when doubling | `wiki/vendors/<slug>.md` |
| `aggregator` | Marketplace / distribution channel that is not itself a row (Snowflake Marketplace, Databricks Marketplace) | no (`listed: false`) | `wiki/vendors/<slug>.md` |

All four live in `wiki/vendors/` so links and `available_via` resolve uniformly. The lists of
parent and aggregator pages are in `taxonomy.yaml` (`parents`, `aggregator_pages`).

---

## 2. Vendor / product / parent / aggregator page

### 2.1 Frontmatter

YAML, parsed with PyYAML. Lists are inline flow lists. Quote any string containing `:` or `#`,
and quote `"yes"`/`"no"`/`"true"`/`"false"` where they are vocab values (`point_in_time`,
`direct`) — unquoted they parse as booleans and fail lint.

```yaml
---
# identity
name: Bloomberg BVAL                  # official product/company name; drives the CSV label (see CLAUDE.md §Register)
slug: bloomberg-bval                  # = filename; never renamed once created
kind: product                         # vendor | product | parent | aggregator
aka: ["Bloomberg BVAL"]               # former names, CSV labels that differ from name, brand variants
website: https://www.bloomberg.com/professional/product/bval/
company: Bloomberg L.P.               # parent company for kind: product, else null
parent_page: bloomberg                # slug of the parent page when one exists, else null
categories: [fixed-income-pricing]    # primary first; primary = the vendors.csv Category of its row
subcategory: null                     # a key from the primary category's `subcategories`, or null
listed: true                          # true = has a vendors.csv row
# ownership & company facts
status: subsidiary                    # vocab: status
ownership_note: "Product of Bloomberg L.P. (private)"   # dated where it is an event; announced vs closed distinct
verify_after: null                    # YYYY-MM-DD; REQUIRED when status: acquired-pending
founded: unverified
hq: unverified
funding: unverified                   # recorded as fact only; never affects rating. Values: "$X total, Series Y (YYYY-MM)" | bootstrapped | public | n/a (public-good) | unverified
hf_traction: unverified               # named funds / AUM / adoption evidence, dated — or unverified
# data-buyer fields (each `unverified` until sourced)
asset_classes: [corporate-bonds, munis, govt-bonds]   # vocab, enforced
data_types: [evaluated-pricing]                       # vocab, enforced
delivery: [terminal-desktop, flat-files-sftp, api]    # vocab, enforced
history_depth: unverified             # free text, e.g. "US equities tick since 2003"
latency: [eod, intraday]              # vocab list, enforced
point_in_time: unverified             # "yes" | "no" | partial | unverified
pricing_model: [enterprise]           # vocab list, enforced
free_tier: unverified                 # free text: "none" | "250 calls/day" | unverified
redistribution: unverified            # head word from vocab + short note, e.g. "non-display: per-app fee"
ai_use_terms: unverified              # head word from vocab + note: does the license permit LLM/agent use, training, RAG?
available_via: []                     # slugs of aggregator/parent pages that resell or embed it (vocab, enforced)
direct: "true"                        # "true" | "false" | unverified — licensable straight from the source?
# rating (CLAUDE.md §Rating)
rating: 5                             # integer 1-5
rating_note: "Bloomberg's evaluated-pricing service; standard buy-side valuation source."   # ≤140 chars, one line
rating_date: 2026-12-11
# provenance
seed_refs: [survey-market-data.csv]   # seed files that mention it; "aisurvey-import" when seeded from the sibling wiki (plain text, never a link)
last_verified: 2026-12-11
---
```

Required keys (lint `FM-MISSING`): every key above. `unverified` is a valid value for every
data-buyer field; `null` is valid only for `company`, `parent_page`, `subcategory`,
`verify_after`, `ownership_note`.

### 2.2 Body — sections in order

Omit nothing; if nothing is known, write `Unverified.` under the heading.

1. `## What it is` — 2–3 plain sentences: what it is, who buys it. First sentence becomes the
   Landscape one-liner, so lead with the noun ("Evaluated-pricing service for…").
2. `## Data & coverage` — datasets, asset classes, geographies, history depth, point-in-time,
   update frequency. For `ai-research-tools` vendors: which corpora it covers and whether it
   brings its own licensed content or rides the customer's subscriptions.
3. `## Delivery & access` — how it is delivered; **direct vs via aggregator, naming the
   aggregators** (link their pages); pricing model and free tier with dates.
4. `## AI readiness` — APIs/SDKs, MCP server, LLM-friendly formats, and **licence terms for
   LLM/agent use, training and RAG** (quote or paraphrase the clause, with source).
5. `## Traction` — named customers, hedge-fund evidence, funding (recorded, not scored), dated.
6. `## Position` — honest placement vs named peers; when to buy direct vs via a bundle.
7. `## Flags` — open items, unconfirmed M&A (announced ≠ closed), contradictions, seed-sheet
   notes worth preserving.
8. `## Sources` — bulleted `[label](../../raw/sources/<file>.md)` links with retrieval dates.

**Parent pages** add, after `## What it is`, a `## Products & bundle` section: a table of every
product page (`| Product | Category | What the bundle gives you | Also sold direct? |`) and the
datasets it redistributes from third parties. This is where "what does the aggregator bundle"
is answered. **Aggregator pages** add `## Datasets available` listing wiki vendors reachable
through it (linked).

---

## 3. Controlled vocabularies

Defined in `taxonomy.yaml` → `vocab`. Enforced (lint `VOCAB`): `kind`, `status`,
`asset_classes`, `data_types`, `delivery`, `latency`, `point_in_time`, `pricing_model`, `direct`,
`available_via`. Recommended only: `redistribution`, `ai_use_terms` (head word from the vocab,
then `: note`). A new vocab value is added to `taxonomy.yaml` first, then used; log the change.

---

## 4. Category page (`wiki/categories/<slug>.md`)

```yaml
---
name: "Fixed Income Pricing & Trade Data"
slug: fixed-income-pricing
cluster: credit-fixed-income          # must equal taxonomy.yaml
csv_label: "Fixed Income Pricing & Trade Data"   # must equal taxonomy.yaml and the vendors.csv Category cell
vendor_count: 9                       # listed pages whose primary category this is — kept by wiki-sync
last_verified: 2026-12-11
---
```

Body: `## Definition` (problem, who buys, trigger) · `## Landscape` (generated table, below; one
table per subcategory under `### <Subcategory name>` headings when the category has
subcategories, plus an `### Unassigned` table for pages with `subcategory: null`) ·
`## Aggregator vs direct` (which datasets in this category you can only get bundled, which
direct, and through whom) · `## How to evaluate` (3–5 buyer criteria) · `## Adjacent categories`
(relative links) · `## Flags` (size > 20, split proposals, open items).

Landscape table header (exact — `wiki-sync` finds and rewrites it):

```
| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
```

`Vendor`, `Status`, `Direct?`, `Via` and `Rating` are regenerated from frontmatter every sync;
`One-liner` is preserved once hand-written, else derived from `## What it is`.

---

## 5. Other files

- **Comparison page** (`wiki/comparisons/<slug>.md`): frontmatter `name, slug, kind: comparison,
  last_verified`; body opens with a bold one-sentence finding, then tables; every cell that is a
  claim links the vendor page that sources it. Seeded set: `aggregator-vs-direct`, `ma-map`,
  `ai-ready-data`, `free-and-low-cost-stack`.
- **`wiki/overview.md`**: landscape thesis — aggregator vs direct, buy-vs-build, AI readiness.
- **Cached source** (`raw/sources/YYYY-MM-DD-<slug>-<topic>.md`, date = retrieval date): header
  lines `URL:`, `Retrieved: YYYY-MM-DD`, `Good for:` one line; then the relevant extracted text
  (not a page dump). Immutable once written. Files imported from the sibling aisurvey wiki are
  copied byte-for-byte with their original filename and date (no added lines); the import is
  recorded in `log.md` and by `aisurvey-import` in the page's `seed_refs` (amended 2026-12-11 to
  match CLAUDE.md §Sourcing discipline).
- **`index.md`**: headline counts, a per-category status table, then per-cluster page lists
  (regenerated by `wiki-sync` below the `## Categories` heading).
- **`log.md`**: append-only, one line per operation (format in CLAUDE.md §Log).
- **`out-of-scope.md`**: one line per excluded seed entry: name · seed file · reason.

---

## 6. `vendors.csv` — the register

Header (columns are always looked up **by name**, never position):

```
Cluster,Category,Subcategory,Product,Flag / Note,Rating (1-5),Vendor URL,Wiki URL
```

| Column | Flows | Rule |
|---|---|---|
| `Cluster` | derived | cluster of the row's `Category` per `taxonomy.yaml`; never hand-edited |
| `Category` | **CSV → wiki** | the curator moves a row; the agent re-maps the page's primary category |
| `Subcategory` | **CSV → wiki** | subcategory key or empty; the agent may propose, the curator decides |
| `Product` | wiki → CSV, label rule | kept if it equals the page `name`, one of its `aka`, or contains the name; otherwise overwritten with `name` |
| `Flag / Note` | curated; wiki → CSV for status | ownership/status note; replaced only when empty or a bare status word that is now wrong |
| `Rating (1-5)` | derived | from page `rating`; never hand-edited |
| `Vendor URL` | wiki → CSV | page `website` |
| `Wiki URL` | wiki → CSV | `wiki/vendors/<slug>.md` (GitHub blob URL once a remote exists) |

Rows of one category are contiguous, ordered by rating desc then name. No "Other (Please
Specify)" rows; no response-scale column — this register does not feed a survey. LF line
endings; written with `csv` `lineterminator='\n'`. Only `listed: true` pages have rows; a page
may have at most one row (secondary categories are frontmatter only).

---

## 7. Lint rules (`scripts/wiki-lint.py`)

Exit 0 when clean. Each finding prints `[CODE] path: message`. Remaining warnings at the end of a
batch are either fixed or explained in `log.md`.

| Code | Check |
|---|---|
| `FM-MISSING` / `FM-PARSE` | vendor/category frontmatter parses and has every required key; `slug` = filename |
| `BODY` | vendor page has all 8 `##` sections in order (parent/aggregator: plus their extra section) |
| `VOCAB` | enforced fields use only `taxonomy.yaml` values |
| `CATEGORY` | every `categories` entry and `subcategory` exists in `taxonomy.yaml`; category page frontmatter matches taxonomy |
| `VIA` | every `available_via` slug resolves to a page of kind `parent` or `aggregator` (or a row page listed in `taxonomy.yaml` as playing that role) |
| `PARENT` | `kind: product` has `company`; `parent_page`, when set, resolves to a `kind: parent` page |
| `PENDING` | `status: acquired-pending` has `verify_after`; flagged once `verify_after` has passed |
| `REG` | every `vendors.csv` row ↔ exactly one `listed: true` page and vice versa; row `Category` = page primary category's `csv_label`; row `Subcategory` = page `subcategory`; `Cluster` correct; rows contiguous per category |
| `RATING` | `rating` ∈ 1–5; `rating_note` non-empty, one line, ≤140 chars; page rating = CSV rating |
| `STALE` | `last_verified` or `rating_date` > 90 days old (real clock) |
| `DUP` | possible duplicate vendors: normalized `name`/`aka` collisions across pages |
| `LINK` | every relative Markdown link resolves; no link leaves the repo (`../` past the root, or a path into a sibling wiki) |
| `WIKILINK` | no `[[wikilinks]]` anywhere |
| `COUNT` | category `vendor_count` = listed pages with that primary category = Landscape table rows |
| `SIZE` | category with ≥ 20 vendors and no subcategories → propose a split (warning) |
| `SRC` | every `## Sources` link points at an existing `raw/sources/` file; every vendor page cites ≥ 1 source unless all data-buyer fields are `unverified` |
| `TAXMD` | `taxonomy.md` is up to date with `taxonomy.yaml` (`gen_taxonomy_md.py --check`) |
| `JUNK` | no editor autosave files (`#*#`, `.#*`) tracked by git |

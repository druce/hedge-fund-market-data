# CLAUDE.md — Hedge Fund Front-Office Data & Research Wiki

This repository is a research wiki: a **buyer's map of the data, content and research services a
hedge fund's front office licenses** — market and reference data, fundamentals, filings,
transcripts, sell-side research, expert networks, news, alternative data, and the AI research
tools that sit on top of them. It runs from free/low-cost developer APIs (FMP, Alpha Vantage, SEC
EDGAR) up to Bloomberg, LSEG and FactSet.

It follows the LLM-wiki method (Karpathy): raw sources are immutable, the wiki layer is
LLM-maintained, and this file plus `SCHEMA.md` are the schema. This file co-evolves with the
wiki: when a convention changes, change it here and log it. **A new session reads this file
first, then the tail of `log.md` and the status table in `index.md`, then continues from the
first incomplete item in §Bootstrap plan.** Never restart from scratch.

## Purpose & audience

- **Audience:** hedge-fund CTOs/CIOs, heads of data, and PMs/analysts choosing data and research
  vendors.
- **Central question for the reader:** *What can I get directly, what can I only get bundled
  through an aggregator (Bloomberg, FactSet, LSEG, S&P Capital IQ, AlphaSense, Snowflake
  Marketplace), and what does each cost me in coverage, latency, licensing and AI readiness?*
- **Outputs:**
  1. The **wiki**: one researched page per vendor/product, one page per category, parent pages
     per conglomerate (what the bundle contains), comparison pages.
  2. **`vendors.csv`**: the register of every listed page (category, rating, flags, URLs). It
     does **not** feed a survey.
  3. **`taxonomy.yaml` → `taxonomy.md`** and **`wiki/overview.md`**: how the landscape fits together.

**Independence:** this wiki is fully self-standing. It has **no links to other wikis** (not to
`../aisurvey`, `../governance`, `../governance_wiki`, or their GitHub repos). Content that was
seeded from the sibling aisurvey wiki was copied in and is cited from this repo's own
`raw/sources/`; provenance is recorded as plain text in `log.md` and `seed_refs:
[aisurvey-import]`, never as a link. Never edit those sibling directories.

## Voice & accuracy

- Write for a smart, busy technical buyer. Plain English. No marketing voice, no hype, no
  superlatives lifted from vendor sites. Neutral and comparative.
- Every volatile claim (ownership, funding, pricing, coverage, customers, licence terms) is
  **dated** (`YYYY-MM-DD`) and anchored to a cached source in `raw/sources/`.
- **A claim that is not in a cached source does not go in the wiki.** Seed-sheet notes are
  citable as `survey-market-data.csv`, but only as "per the seed sheet", never as settled fact.
- Unknown values stay `unverified`: never guess, never fill in plausible-sounding numbers.
  "Couldn't find" ≠ "doesn't exist".
- When sources contradict, flag the contradiction on the page; do not silently pick one.
- **M&A discipline:** research agents have produced plausible, *future-dated* acquisitions
  before. Never promote an acquisition to settled fact without a primary source (press release,
  filing, acquirer's site). **Announced ≠ closed**: use `status: acquired-pending` +
  `verify_after` until a close is sourced; prose says "agreed to acquire", not "acquired".

## Scope

**In:** anything a hedge fund's front office licenses as *data, content or research tooling*:
- prices (real-time, tick, historical, derivatives), fixed income, CDS, loans, ratings;
- fundamentals/estimates, reference data & corporate actions, index constituents, risk/factor
  models, securities lending, short interest, flows & positioning;
- macro, commodities & weather; filings & ownership; transcripts; sell-side research
  distribution; expert networks; news & sentiment; alternative data;
- AI research tools: research/Q&A copilots, investment agent platforms, due-diligence and
  data-room agents (the `ai-research-tools` cluster, kept 2026-12-11 by curator decision).

**Out:** AI infrastructure not specific to investment research (foundation models, hosting,
agent frameworks, coding tools), governance/security/DDQ/RFP tooling, back-office systems, and
retail-only products with no hedge-fund relevance.

**No filtering of the seed:** every row of the seed sheet gets a page (curator decision
2026-12-11), including thin or borderline vendors. Rate them honestly instead of dropping them.
`out-of-scope.md` records anything from a seed file that does *not* get a page (e.g. entries in
`raw/seeds/marketdata-README.md` that are not sheet rows). Nothing disappears silently.

## Architecture

```
CLAUDE.md            # this file: method, scope, rating, workflow, bootstrap plan
SCHEMA.md            # page frontmatter/body by kind, vendors.csv format, lint rules
taxonomy.yaml        # MACHINE source of truth: clusters, categories, subcategories, vocab, parent/aggregator lists
taxonomy.md          # GENERATED from taxonomy.yaml by scripts/gen_taxonomy_md.py — never hand-edit
index.md             # catalog: counts, per-category status table, page lists (partly generated)
log.md               # append-only chronicle
out-of-scope.md      # ledger of seed entries without pages
vendors.csv          # the register (canonical; curator + agent edit; see §Register)
raw/seeds/           # IMMUTABLE inputs: survey-market-data.csv (2026-12-11 seed sheet), marketdata-README.md
raw/sources/         # IMMUTABLE dated cached sources: YYYY-MM-DD-<slug>-<topic>.md
wiki/overview.md     # landscape thesis: aggregator vs direct, buy-vs-build, AI readiness
wiki/categories/     # one page per taxonomy category (23)
wiki/vendors/        # one page per vendors.csv row + parent + aggregator pages
wiki/comparisons/    # cross-cutting analyses
scripts/             # gen_taxonomy_md.py, wikilib.py, wiki-sync.py, wiki-lint.py, build_register.py (one-time), quartz_prep.py (site build only)
tests/               # pytest
.claude/skills/      # wiki-create, wiki-research, wiki-update, wiki-discover, wiki-lint, wiki-query
docs/                # bootstrap-prompt.md (original brief), slug-table.csv (slug decisions), research-brief.md (fan-out agent brief), subcategory-proposals.csv
```

- `raw/` is immutable: only add files, never edit them.
- Pages use **relative-path Markdown links with display names**, never `[[wikilinks]]`:
  from a vendor page `[Databento](databento.md)`, `[Real-time…](../categories/realtime-tick-derivatives.md)`,
  `[source](../../raw/sources/2026-12-11-databento-pricing.md)`; from a root file
  `[Databento](wiki/vendors/databento.md)`. No link may resolve outside this repo.

## Taxonomy

`taxonomy.yaml` is canonical. **8 clusters, 23 categories** (cluster split "A", by data domain,
chosen 2026-12-11). One category = one `Category` value in `vendors.csv`, matched by the exact
`csv_label`.

| Cluster | Categories (slug) |
|---|---|
| `prices-trading` | `terminals-platforms` · `developer-apis` · `realtime-tick-derivatives` |
| `credit-fixed-income` | `fixed-income-pricing` · `cds-loans-ratings` |
| `fundamentals-filings` | `fundamentals-estimates` · `sec-filings-ownership` · `private-markets-data` (added 2026-12-11) |
| `reference-index-risk` | `reference-data` · `index-constituents` · `risk-factor-models` · `securities-lending-flows` |
| `macro-commodities-weather` | `macro-economic` · `commodities-physical-flows` · `weather` |
| `research-content` | `transcripts-research-search` · `sell-side-research` · `expert-networks` |
| `news-altdata` | `news-sentiment` · `alternative-data` |
| `ai-research-tools` | `research-qa` · `agent-platforms` · `due-diligence-data-room` |

**Subcategories** (approved 2026-12-11): `developer-apis` (multi-asset REST · broker/FX ·
unofficial/scraped), `realtime-tick-derivatives` (exchange-direct historical · normalized feeds &
tick platforms · options analytics), `expert-networks` (call-brokering networks · expert-transcript
libraries), `news-sentiment` (institutional newswires · NLP/sentiment · low-cost news APIs).
`research-qa` (29 rows): enterprise doc-analysis · public-equity AI analysts · model/Excel-integrated
· other (only when a vendor fits none). Approved 2026-12-11; the curator will review the split
after research (Phase 7), so report subcategory balance then.

**Rules:** guideline **< 20 vendors per category**; past that, propose subcategories or a split
in `log.md`, and the curator decides. A vendor has one **primary** category (first in
`categories:`, equal to its `vendors.csv` Category) plus any number of secondary categories. To
change the taxonomy, edit `taxonomy.yaml`, run `python3 scripts/gen_taxonomy_md.py`, and log a
`[taxonomy]` line. Never edit `taxonomy.md`.

## Naming

- **Slugs:** lowercase kebab-case of the page `name` with parentheticals stripped; runs of
  non-alphanumerics → one hyphen; no camelCase splitting (`Fiscal.ai` → `fiscal-ai`,
  `S&P Global` → `sp-global`). When the CSV label is long or compound, the slug comes from the
  **official product name**, and the label goes in `aka:` (`Bloomberg Terminal / Data License /
  B-PIPE` → name `Bloomberg Terminal`, slug `bloomberg-terminal`). Slugs are permanent.
- **One page per register row.** Name variants are never separate pages; they go in `aka:`.
- **Products of one company** (Bloomberg ×6, S&P Global ×9, LSEG ×5, FactSet ×4, ICE ×3,
  AlphaSense ×5, MSCI ×2, Moody's ×2, …) each get a `kind: product` page with
  `company: "<parent>"` and `parent_page: <slug>`, **plus one parent page per conglomerate**
  (`kind: parent`) mapping its products to categories and stating what the bundle contains.
  Parent pages: `bloomberg`, `sp-global`, `lseg`, `ice`, `msci`, `moodys`, `news-corp`,
  `deutsche-borse`, `relx`, `tmx-group`, `morningstar`. Where the row *is* the company, that row
  page doubles as the parent: `factset`, `alphasense`, `bluematrix`, `onetick`, `datasite`,
  `rogo`. Aggregator pages that are not rows: `snowflake-marketplace`, `databricks-marketplace`.
  `crsp-wrds` and `nasdaq-data-link` are row pages that also serve as `available_via` targets.
- Source files: `raw/sources/YYYY-MM-DD-<slug>-<topic>.md` (date = retrieval date).

## Rating

Every page carries `rating`, an integer 1–5 measuring **buy-side salience**: how established the
vendor is *and* how much evidence exists that hedge funds or asset managers actually use it.
Scale sets the ceiling; buy-side adoption evidence decides the position within it. Rubric
inherited from the sibling aisurvey wiki, **amended 2026-12-11 (curator): funding is recorded but
never scored.** Scale is shown by revenue, listing, market position or customer base, not by
capital raised.

| Rating | Label | Bar |
|---|---|---|
| 5 | Established leader | Public, or a private company of comparable scale (large revenue/customer base, category-defining market position), **and** documented buy-side adoption or near-universal use in the category. *Bloomberg Terminal, FactSet, MSCI Barra* |
| 4 | Scaled challenger | Clearly established business (multi-year operation, multiple named institutional customers, sustained credible press). *Databento, Macrobond* |
| 3 | Emerging with proof | Real product with credible press and some named or credibly-claimed customers. Also the ceiling for a large vendor with no financial-services footprint. |
| 2 | Early or unverified | Real product, traction unverified or self-claimed only, little press. |
| 1 | Dormant or out of scope | Defunct, pivoted out, absorbed with the product discontinued, or unidentifiable. |

Tie-breaks: documented hedge-fund use beats generic enterprise scale at equal size;
`hf_traction: unverified` weighs against a high tier but is **not a hard cap** (curator, 2026-12-11, replacing the earlier cap at 3): a source of record (TRACE, EMMA), a near-universal category standard, or a vendor at clear category-defining scale may rate 4–5 on judgment, and `rating_note` must name that evidence;
company-claimed figures support a tier but never establish one; `acquired`/`subsidiary`/
`public-good` is not automatically low (rate the product's current standing). Free government/SRO
sources (FRED, EDGAR, TRACE, CFTC COT, GLEIF) are rated on buy-side salience like anyone else,
with `status: public-good`. When torn, choose the lower tier.

`rating_note` (≤140 chars, one line) names the evidence that decided the tier. `rating_date` is
separate from `last_verified`; lint flags either at 90 days. The rating is copied into
`vendors.csv` by `wiki-sync`; never hand-edit the CSV rating.

## Register (`vendors.csv`)

Format and column rules: `SCHEMA.md` §6. Essentials:

- `vendors.csv` is **canonical** and edited by both curator and agent. **Category and
  Subcategory flow CSV → wiki** (the curator moves a row; the agent re-maps the page). **Names,
  URLs, status flags and ratings flow wiki → CSV** via `scripts/wiki-sync.py`.
- **The label/`aka` rule:** `wiki-sync` overwrites the `Product` cell with the page `name` unless
  the label equals the `name`, equals one of its `aka` entries, or contains the `name`. So when
  you change a label to anything else, **add it to the page's `aka:` in the same commit**, or the
  next sync silently reverts it. (This happened in the sibling wiki: a curator's label edit was
  reverted exactly this way.) Log label changes.
- Tools read columns **by name**. No "Other (Please Specify)" rows and no response-scale column.
- `vendors.csv` is created in Phase 2 from `raw/seeds/survey-market-data.csv` by a one-time
  mechanical transform (see §Bootstrap plan); the seed stays untouched in `raw/seeds/`.

## Sourcing discipline

- Research each vendor by web search: official site and docs (pricing page, API docs, data
  dictionary, licence/terms pages), acquirer/owner press releases and filings, credible trade
  press (WatersTechnology, Risk.net, Traders Magazine, Bloomberg/Reuters/FT), and hedge-fund
  traction evidence.
- Cache **1–3 load-bearing sources** per vendor to `raw/sources/` (format in SCHEMA.md §5):
  URL, retrieval date, "good for" line, and the relevant extracted text only.
- For the data-buyer fields, prefer the vendor's own docs: pricing page → `pricing_model` and
  `free_tier`; terms/licence → `redistribution` and `ai_use_terms`; docs → `delivery`, `latency`,
  `history_depth`, `point_in_time`; marketplace listings → `available_via`.
- **Importing from aisurvey (71 seeded vendors):** copy the cited `raw/sources/` files from
  `../aisurvey/raw/sources/` verbatim (keep their names, add no edits; the import is noted in
  log.md), then write this repo's page fresh from those sources plus new research. Do not copy
  aisurvey page prose wholesale, and never link to it. `seed_refs: [survey-market-data.csv, aisurvey-import]`.

## Operations (skills in `.claude/skills/`)

| Skill | Does |
|---|---|
| `wiki-create` | Scaffold a vendor/product/parent/aggregator or category page from SCHEMA.md templates; frontmatter complete with `unverified`; register row; index; log. |
| `wiki-research` | One vendor end to end: search → cache sources → write/update page → category Landscape → `wiki-sync` → log → commit. |
| `wiki-update` | A new source or event arrives (M&A, rebrand, shutdown, pricing/licence change): cache it, update **every** affected page (product, parent, category, comparisons), re-sync, log. |
| `wiki-discover` | Find new products for a category: search category-name variants and "<top vendor> alternatives/competitors"; score candidates (scale, press, buy-side evidence, direct-licensable?); **return a shortlist for curator approval before any page is created**. |
| `wiki-lint` | Run `scripts/wiki-lint.py` (rules: SCHEMA.md §7); fix or explain every finding in log.md. |
| `wiki-query` | Answer from the wiki with relative-link citations; file real syntheses under `wiki/comparisons/`. |

Scripts: `scripts/wiki-sync.py [--check]` regenerates category Landscape tables and
`vendor_count`, the generated part of `index.md`, `taxonomy.md`, and `vendors.csv`; `--check`
exits 1 on any drift. `scripts/wiki-lint.py` runs the checks and exits 0 when clean.
`scripts/wikilib.py` holds shared helpers (PyYAML frontmatter parse/dump, taxonomy load).
Tests: `python3 -m pytest tests/`.

## Log (`log.md`)

Append-only, one line per operation, newest at the bottom:

```
- 2026-12-11 14:05 [research] databento: page written, 3 sources cached
- 2026-12-11 14:12 [taxonomy] proposed split of research-qa (29 > 20)
```

Tags: `[setup]` `[decision]` `[taxonomy]` `[scaffold]` `[import]` `[research]` `[update]`
`[discover]` `[sync]` `[lint]` `[register]` `[open]` (open item to verify).

## Workflow discipline

- `git init` done 2026-12-11. Remote `origin` = github.com/druce/hedge-fund-market-data (public,
  created 2026-12-11 at the curator's request). **Push only when the curator asks.** Every push to
  `master` redeploys https://druce.ai/hedge-fund-market-data/ via `.github/workflows/deploy-quartz.yml`
  (Quartz v4; `quartz.config.ts`, `quartz.layout.ts`, `custom.scss`; `scripts/quartz_prep.py` titles
  pages in the build copy only). Check `git ls-files` for autosave junk before pushing.
- Commits: scaffolding is **one commit per category** (`scaffold: <category>`); research is
  **≤ one cluster per commit** (`research: <cluster>`); single-vendor work
  `research: <slug>`; plus `taxonomy: …`, `register: …`, `lint: …`, `schema: …`, `update: …`.
- After every batch: `python3 scripts/wiki-sync.py`, then `python3 scripts/wiki-lint.py`, then
  commit. Lint is clean or every remaining warning is explained in log.md.
- **Parallel research fan-out** (background workflow; *ask the curator before launching, stating
  agent count and rough cost*): one subagent per vendor, model `sonnet`, `general-purpose`,
  ~10–12 concurrent. Each agent web-searches, caches 1–3 sources to `raw/sources/`, writes **only
  its own** `wiki/vendors/<slug>.md`, and returns a schema-validated summary (slug, rating,
  rating_note, status, ownership_note, direct, available_via, subcategory proposal, open flags).
  **Only the main session** writes `index.md`, `log.md`, `taxonomy.yaml`, category pages,
  comparisons and `vendors.csv`.
- The curator decides direction (taxonomy, scope, labels); the agent does the bookkeeping that
  keeps pages, index, taxonomy and register mutually consistent.

---

## Bootstrap plan & status

Brief: `docs/bootstrap-prompt.md` (2026-12-11), as amended by the curator decisions below.
**Update the status column as phases complete.**

| # | Phase | Status |
|---|---|---|
| 0 | Read peers, plan, curator decisions | **done** 2026-12-11 |
| 1 | `git init`, seeds to `raw/seeds/`, `.gitignore`, CLAUDE.md, SCHEMA.md, taxonomy.yaml → taxonomy.md, index/log/out-of-scope skeletons | **done** 2026-12-11: awaiting curator review of CLAUDE.md/SCHEMA.md |
| 2 | Scripts + tests: `wikilib.py`, `wiki-sync.py` (port of aisurvey's: label/`aka` rule, by-name columns, no Other rows, subcategory column, Landscape grouping by subcategory), `wiki-lint.py` (SCHEMA.md §7); pytest for sync round-trip (`--check` clean twice), LF endings, label/aka rule, vocab, no external links. **Then** create `vendors.csv` from the seed: rename `Major category`→`Cluster` (recomputed from taxonomy), `Category (survey question)`→`Category`, `Product (answer option)`→`Product`; add empty `Subcategory`; drop the response-scale column; set every `Wiki URL` to `wiki/vendors/<slug>.md`. Log it. | **done** 2026-12-11: slug table in `docs/slug-table.csv`; 21 tests pass |
| 3 | Skills: the six in §Operations, modeled on the sibling wikis' skill structure (frontmatter `name`/`description`, numbered loop, hard rules). | **done** 2026-12-11 |
| 4 | Scaffold: all 242 row pages + 11 parent + 2 aggregator pages, frontmatter complete with `unverified`, body headings with `Unverified.`; 22 category pages; `wiki/overview.md` stub. Slug table decided once (log it). One commit per category. | **done** 2026-12-11: 255 pages via `scripts/scaffold.py`; lint clean |
| 5 | Import: the 71 rows that have sibling-wiki pages (all rows with a non-empty seed `Wiki URL`): copy their cited sources, log provenance. | **done** 2026-12-11: 227 files byte-identical; listed under each page's `## Sources` |
| 6 | **Pilot** (ask first): Fixed Income Pricing (9 rows) + `bloomberg` parent page, ~10 agents, ~$5–10. Curator reviews the output, then the template/prompt is adjusted. | **done** 2026-12-11: brief in `docs/research-brief.md`; curator review done: rating cap dropped (judgment), SolveBlock = SOLVE, brief amended |
| 7 | Remaining clusters (ask first): ~190 agents total, roughly $130–250 (estimate, not measured), one cluster per batch → sync → lint → commit. Imported pages get a lighter "extend with data-buyer fields + verify" pass. | **done** 2026-12-11: 233 row pages + 12 parent/aggregator pages (sonnet workflows), category prose for 21 categories drafted by agents and inserted by the main session; subcategory proposals in `docs/subcategory-proposals.csv` await the curator |
| 8 | Comparisons: `aggregator-vs-direct` (dataset × {Bloomberg, FactSet, LSEG, CapIQ, AlphaSense, Snowflake MP, direct}), `ma-map` (S&P–IHS Markit–Visible Alpha, AlphaSense–Tegus–BamSEC–Stream–Canalyst, BlueMatrix roll-up, Morningstar–CRSP, TMX–Verity/WSH, …), `ai-ready-data` (MCP / LLM-licensed data), `free-and-low-cost-stack`; `wiki/overview.md` thesis. || **done** 2026-12-11: drafted by agents, reviewed and written by the main session |
| 9 | Acceptance: every register row has a page; `wiki-sync --check` clean; `wiki-lint` clean or every warning explained; tests pass. || **done** 2026-12-11: 253 rows ↔ 253 listed pages (+13 parent/aggregator), every page sourced and rated, sync --check clean, lint 0/0, 22 tests pass |

### Curator decisions (2026-12-11)

1. Wiki is fully independent: no cross-links to sibling wikis; no survey (register only).
2. Scope widened to front-office research: the 3 AI-research categories stay (50 rows, incl.
   write-ins Vantager (MSCI), Carta, Anduin, which get pages here).
3. Cluster split **A** (by data domain), 8 clusters.
4. Subcategories for developer-apis, realtime-tick-derivatives, expert-networks, news-sentiment,
   and research-qa (3 + `other`; review after research).
5. CSV renamed `vendors.csv`; expanded parent-page set (above); `taxonomy.yaml` as source of
   `taxonomy.md`; status vocab adds `public-good`, `acquired-pending`, `pe-owned`;
   `funding: bootstrapped` allowed.
6. Keep every seed row (no filtering); record funding but do not use it in the rating.
7. Commit cadence: one commit per category for stubs, ≤ one cluster per commit for research.

### Open questions for the curator

- None outstanding. After Phase 7: review the `research-qa` subcategory balance (first-guess
  placement from sibling-wiki one-liners was 7 / 15 / 3 with 4 unplaced).

### Open items to verify (status after Phase 7 research, 2026-12-11)

Each item is detailed on the named page's `## Flags`; this list tracks only what is still open.

- **Still open (deals not confirmed closed):** Blackstone–Enverus (agreed 2025-08-06,
  `acquired-pending`); Deutsche Börse buying General Atlantic's 20% of ISS STOXX (agreed
  2026-02-11, see `stoxx`); LSEG–Octus (agreed 2026-10-22); Fitch–Trepp (agreed 2026-04-30, on
  `fitch-solutions-ratings-data` and `trepp`); Captide→Model ML (2026-02-12, close date
  unstated); Rivanna→Rogo (Rivanna homepage only); Accern→Wand AI (LinkedIn/blog snippet only);
  OptionMetrics→Equality AM (completion read via a mirror only); BlueMatrix–FactSet RMS
  Partners (announced, close unstated).
- **Resolved with primary sources:** EPFR owner (ISI Markets, a Montagu company), Aiera→BlueMatrix
  (closed 2026-11-12), Exegy–NovaSparks (2026-01), OneTick–KX (2025-09-15), CRSP→Morningstar
  (closed 2026-02-02), PriceStats→State Street (2025-11-10), Verity→TMX (2025-10-01),
  Kpler–Sixth Street minority (completed 2026-11-20), Energy Aspects *acquired* Kayrros (closed
  2026-05-21), Vantager→MSCI (2026-03-02), Plux→Rogo (2026-03-23), S3 on Bloomberg Data License
  (2025-09-16), S&P product URLs (CDS, loan, evaluated bond pricing pages found), SolveBlock = SOLVE.
- 37 seed Flag/Note cells said "unverified": each became a page Flag. The CSV `Flag / Note`
  column was rewritten from page `status` + `ownership_note` on 2026-12-11 (still curated after that).
- `research-qa` (29) stays over the < 20 guideline as one category by curator choice; review
  subcategory balance (Phase 7 proposals in log.md).
- `raw/seeds/marketdata-README.md`: **IEX Cloud** resolved 2026-12-11 (shut down 2024-08-31;
  out-of-scope.md line final). Stocksera's site now redirects to a for-sale page (page rated 1).
---

## Lessons inherited from the sibling aisurvey wiki (descriptive)

- **Fan-out that worked:** background workflows, one sonnet subagent per vendor, ~12 concurrent,
  each writing only its own page + sources and returning a structured summary; the main session
  rebuilt tables/index/register from the summaries without re-reading every page.
- **`unverified` held up:** agents kept it literal rather than guessing. Preserve that bar.
- **Future-dated M&A hallucinations** happened (see §Voice & accuracy). Re-verify every deal.
- **Label reverts:** the label/`aka` rule (see §Register) bit once. Always add the label to `aka`.
- **`yes`/`no` in YAML** parse as booleans; quote vocab values (`point_in_time: "yes"`).
- **Autosave junk** (`#file#`, `.#file`) slips into early commits; it is gitignored here.
- `log.md` is the narrative; git history can be squashed later without losing the chronicle.

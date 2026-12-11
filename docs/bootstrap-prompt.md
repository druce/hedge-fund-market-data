# Bootstrap prompt — `hedge-fund-market-data` wiki

Paste everything below the line into a fresh Claude Code session started in
`/Users/drucev/projects/hedge-fund-market-data` (an empty dir / new git repo).

---

You are bootstrapping a new research wiki, **`hedge-fund-market-data`**: a buyer's map of the
market-data, reference-data, research-content and alt-data services a hedge fund licenses —
from free/low-cost developer APIs (FMP, Alpha Vantage, SEC EDGAR) up to Bloomberg, LSEG and
FactSet. The central question for the reader is: **what can I get directly, what do I only
get bundled through an aggregator (Bloomberg, FactSet, LSEG, S&P Capital IQ, AlphaSense,
Snowflake Marketplace), and what does each cost me in coverage, latency, licensing and AI
readiness?**

This is the third sibling of two existing wikis. Reuse their methods; do not reinvent them.

## 0. Read first (peer directories — read-only, never modify them)

| Path | What to take from it |
|---|---|
| `./survey-market-data.csv` | **The seed sheet.** 242 rows, 22 questions, same 8-column header as `../aisurvey/survey-v2.csv`. Built 2026-12-11; no "Other (Please Specify)" rows (deliberately removed). |
| `../aisurvey/CLAUDE.md` | The closest template: LLM-wiki method (Karpathy), voice & accuracy rules, sourcing discipline, the 1–5 **Rating** rubric, vendor/category page templates, naming/slug rule, survey-CSV rules, log format, workflow discipline, and the "Bootstrap notes & lessons" section (subagent fan-out that worked, watch-outs). |
| `../aisurvey/scripts/wiki-sync.py`, `../aisurvey/scripts/wiki-lint.py` | Port these: CSV ↔ page sync (incl. the label/`aka:` rule — a CSV label that is not the page `name`, an `aka`, or containing the name gets silently reverted) and the health checks. |
| `../aisurvey/wiki/vendors/*.md` + `../aisurvey/raw/sources/` | 24 vendors on the sheet already have researched pages there (rows with a non-empty `Wiki URL`). |
| `../governance/Claude.md`, `../governance/.claude/skills/{wiki-create,wiki-research,wiki-lint}`, `../governance/scripts/` | Skill-file structure for the workflows; `taxonomy.yaml` → generated `taxonomy.md` pattern; `wikilib.py`. |
| `../governance_wiki/SCHEMA.md`, `../governance_wiki/.claude/skills/`, `../governance_wiki/scripts/` | Schema-as-a-file pattern (SCHEMA.md as the single place page schemas and lint rules live), `linkcheck.py`, `source_manifest.py`, Quartz static-site config if we publish. |
| `../marketdata/README.md` | The original low-cost API list (Alpha Vantage, Polygon/Massive, FRED, EODHD, Finnhub, FMP, NewsAPI, Stocksera, Quandl, IEX, Databento, OANDA, Twelve Data, Alpaca, roic.ai, Xignite) — a seed file. |

Start by reading these, then write a short plan (≤1 page) and **show it to me before
writing files**. Flag anything in the peers that conflicts with the instructions below.

## 1. Deliverables

1. **`CLAUDE.md`** — the schema for this repo, modeled on `../aisurvey/CLAUDE.md`, adapted as
   below. It must stand alone (a future session reads only it), and it co-evolves with the wiki.
2. **`SCHEMA.md`** (governance_wiki pattern) if you judge page schemas + lint rules are long
   enough to split out of CLAUDE.md; otherwise keep them in CLAUDE.md. Say which you chose.
3. **Repo skeleton:**
   ```
   CLAUDE.md  index.md  log.md  taxonomy.md  out-of-scope.md
   market-data-survey.csv            # canonical sheet (copied from the seed; see §3)
   raw/seeds/                        # immutable: survey-market-data.csv (verbatim copy), marketdata-README.md
   raw/sources/                      # dated cached sources: YYYY-MM-DD-<slug>-<topic>.md
   wiki/overview.md                  # landscape thesis: aggregator vs direct, buy-vs-build
   wiki/categories/<slug>.md         # one per survey question
   wiki/vendors/<slug>.md            # one per answer option
   wiki/comparisons/                 # cross-cutting analyses (see §5)
   scripts/wiki-sync.py  scripts/wiki-lint.py   (+ tests)
   .claude/skills/wiki-create/ wiki-research/ wiki-lint/ wiki-update/ wiki-discover/
   ```
4. **Hydrated wiki** — a researched page for every row of the sheet (§4).

## 2. Adaptations to the aisurvey conventions

- **Scope.** In: anything a fund licenses as *data or content*: prices (real-time, tick,
  historical, derivatives, fixed income, CDS/loans), fundamentals/estimates, reference data &
  corporate actions, index constituents, risk/factor models, securities lending & flows,
  macro, commodities & weather, filings, transcripts, sell-side research distribution, expert
  networks, news & sentiment, alternative data. Out: AI copilots/agents that *consume* data
  (those live in `../aisurvey`), and governance/security/DDQ/RFP tooling (→ `../governance`).
  Every excluded seed entry gets a line in `out-of-scope.md` — nothing disappears silently.
- **Vendor frontmatter** — keep aisurvey's fields (`name, slug, aka, website, categories,
  company, survey_also, status, ownership_note, founded, hq, funding, hf_traction,
  survey_option, rating, rating_note, rating_date, seed_refs, last_verified`) and add
  data-buyer fields, each `unverified` until sourced:
  - `asset_classes: []` · `data_types: []` (controlled vocab in taxonomy)
  - `delivery: []` — api, streaming feed, flat files/SFTP, cloud share (Snowflake/Databricks
    marketplace, S3), terminal/desktop, Excel add-in, **MCP server**
  - `history_depth` · `latency` (real-time / delayed / EOD / periodic) · `point_in_time` (y/n/unverified)
  - `pricing_model` (free / freemium / per-seat / enterprise / usage) · `free_tier`
  - `redistribution` (display-only / non-display / derived-data terms) · `ai_use_terms`
    (does the license permit LLM/agent use, training, RAG?)
  - `available_via: []` — aggregators that resell or embed it (Bloomberg, FactSet, LSEG,
    S&P CapIQ, AlphaSense, Snowflake Marketplace, Databricks Marketplace, WRDS, Nasdaq Data Link)
  - `direct: true|false|unverified` — can a fund license it straight from the source?
- **Vendor body sections:** What it is · Data & coverage · Delivery & access (direct vs
  via-aggregator, with which aggregators) · AI readiness (APIs, MCP, LLM-licensing terms) ·
  Traction · Position · Flags · Sources.
- **Product pages.** Many rows are products of one parent (Bloomberg ×6, S&P Global ×8, LSEG ×5,
  FactSet ×4, ICE ×3, AlphaSense ×4, MSCI ×2, Moody's ×2). Follow the aisurvey 2026-08-23
  amendment: one page per answer option with `company: "<parent>"`, plus one **parent page per
  conglomerate** (`bloomberg.md`, `sp-global.md`, `lseg.md`, …) that maps its products to
  questions. The parent pages are where "what does the aggregator bundle" is answered.
- **Rating** — reuse the aisurvey rubric verbatim (buy-side salience, 1–5, tie-breaks,
  `rating_note` ≤140 chars). Free government/SRO sources (FRED, EDGAR, TRACE, CFTC COT, GLEIF)
  are rated on buy-side salience like anyone else; note "public good" in `status`.
- **Major categories / clusters.** The sheet has two `Major category` values: `market-data`
  (19 questions) and `investment-team-alphagen` (3 questions carried over from aisurvey Q6/Q8/Q10:
  Research / Q&A, Investment-Management Agent Platforms, Due Diligence & Data-Room Agents).
  Propose a clean cluster split of the 19 market-data questions (e.g. prices & trading data ·
  credit & fixed income · fundamentals & reference · macro, commodities & weather ·
  research & content · alt data). **The cluster split is my decision — propose it, don't apply it.**
- **The three `investment-team-alphagen` questions are owned by `../aisurvey`.** Do not create
  duplicate pages for them here: their rows keep `Wiki URL` pointing at the aisurvey page
  (`../aisurvey/wiki/vendors/<slug>.md` locally; the GitHub blob URL once remotes exist), and
  lint must accept those external links. The 3 write-in rows without pages (Vantager (MSCI),
  Carta, Anduin) are flagged — ask me whether they get pages here or in aisurvey.
- **Overlap with aisurvey.** 24 market-data rows already have aisurvey pages (Databento, Massive,
  Daloopa, Fiscal.ai, AlphaSense, Quartr, Aiera, RavenPack, Preqin, YipitData, …). Data vendors
  belong here: seed each page by copying the aisurvey page and its cited `raw/sources/` files
  (record provenance in `seed_refs` and log.md), then extend with the data-buyer fields.
  Write a `docs/overlap-with-aisurvey.md` listing every shared vendor and which repo owns it,
  so the two wikis can later cross-link instead of drifting.
- **No "Other (Please Specify)" rows** in this sheet — the curator removed them. Lint must not
  require them, and wiki-sync must not re-add them.
- **Survey CSV rules** otherwise as in aisurvey: the sheet is canonical; category membership
  flows CSV → wiki; names, URLs, status flags and ratings flow wiki → CSV via `wiki-sync`;
  columns are looked up by name; the `Rating (1-5)` column is never hand-edited.

## 3. Seed handling

- Copy `./survey-market-data.csv` verbatim to `raw/seeds/survey-market-data.csv`
  (immutable) and to `market-data-survey.csv` (canonical, edited from now on).
  Copy `../marketdata/README.md` to `raw/seeds/marketdata-README.md`.
- Known open items to carry into log.md / page Flags (from the 2026-12-11 build — verify, don't trust):
  "SolveBlock" (user's term) mapped to SOLVE Quotes, unconfirmed · Blackstone–Enverus close
  unconfirmed · Deutsche Börse buying GA's ISS STOXX stake, close unconfirmed · EPFR owner
  (Montagu vs ISI Markets) · Aiera acquired by BlueMatrix 2026-11-12 (aisurvey page is stale) ·
  several S&P product URLs unverified · 37 flags marked "unverified" · Q6 has 29 options
  (> ~15 guideline; curator to cut or split) · big-name ownership flags (Bloomberg, FactSet,
  LSEG, S&P, ICE, CME, Dow Jones) came from model knowledge, not fresh sources — source them.
- Watch-out inherited from aisurvey: research agents have produced plausible, future-dated M&A.
  Never promote an acquisition to settled fact without a primary source (press release, filing).

## 4. Hydration (research every row)

- Build scripts and skills first, then scaffold pages (frontmatter complete, `unverified`
  where unknown), then research.
- Fan out with a background workflow, aisurvey-style: one subagent per vendor (sonnet,
  general-purpose, ~10–12 concurrent). Each agent web-searches, caches 1–3 load-bearing sources
  to `raw/sources/`, and writes **only its own** `wiki/vendors/<slug>.md`; it returns a
  schema-validated summary. The main session alone writes `index.md`, `log.md`, `taxonomy.md`,
  category pages, comparisons and the CSV (via wiki-sync).
- **Ask me before launching any workflow** and state the agent count and rough cost; the sheet has
  192 market-data rows (24 seeded from aisurvey, so ~168 new vendor pages + ~8 parent pages) —
  a big run, so propose batching by cluster (pilot one cluster of ~10 first, review, then the rest).
- After each batch: run wiki-sync then wiki-lint; commit (`research: <cluster>`), ≤ one cluster
  per commit.

## 5. Tools to build (skills + scripts)

- **wiki-create** — scaffold a vendor/category/parent page from the templates.
- **wiki-research** — one vendor end-to-end: search → cache sources → write/update page →
  update category Landscape table → index → log → commit.
- **wiki-update** (= aisurvey's wiki-ingest) — a new source or event (M&A, rebrand, shutdown,
  pricing change) arrives: cache it, update every affected page, re-sync the CSV, log it.
- **wiki-discover** — find new products for a category: search category-name variants and
  "<top vendor> alternatives/competitors", score candidates (funding, press, buy-side evidence,
  direct-licensable?), return a shortlist for me to approve before any page is created.
- **wiki-lint** — aisurvey's checks plus: every CSV row ↔ page (local or external aisurvey link);
  controlled-vocab values for `delivery`/`data_types`/`asset_classes`; `available_via` entries
  resolve to a parent page; `last_verified` and `rating_date` > 90 days; duplicate vendors under
  name variants; broken relative links; leftover `[[wikilinks]]`; category `vendor_count` vs table.
- **wiki-sync** — port aisurvey's, keeping the label/`aka:` rule and name-based column lookup;
  drop the "Other" row requirement; support external Wiki URLs.
- **wiki-query** — answer from the wiki with relative-link citations; file real syntheses under
  `wiki/comparisons/`.
- Comparisons to seed once pages exist: `aggregator-vs-direct.md` (matrix: dataset ×
  {Bloomberg, FactSet, LSEG, CapIQ, AlphaSense, Snowflake MP, direct}), `ma-map.md`
  (consolidation: S&P–IHS Markit–Visible Alpha, AlphaSense–Tegus–BamSEC–Stream, BlueMatrix roll-up,
  Morningstar–CRSP, TMX–Verity/WSH, …), `ai-ready-data.md` (who ships MCP / LLM-licensed data),
  `free-and-low-cost-stack.md` (what a 5-person fund can assemble for <$X/yr).
- Optional: port `../aisurvey/create_ai_survey2.py` with a page config driven by `Major category`
  (it is currently hard-coded to aisurvey's two pages and aborts on this sheet).

## 6. Working rules

- Voice, accuracy, dating (`YYYY-MM-DD`), `unverified`, contradiction-flagging, and
  "a claim not in a cached source doesn't go in the wiki" — exactly as in `../aisurvey/CLAUDE.md`.
- Relative-path Markdown links with display names (no `[[wikilinks]]`).
- `git init` on start; commit after each vendor page or batch of ≤5 stubs; never push or create
  a remote without asking. Gitignore editor autosave junk (`#*#`, `.#*`) from the first commit.
- Resumability: every session starts by reading the tail of `log.md` and `index.md` status.
- Do not edit anything in `../aisurvey`, `../governance`, `../governance_wiki` or `../marketdata`.
  If you find something wrong there (e.g. the stale Aiera page), note it in
  `docs/upstream-issues.md` for me.

**Acceptance:** CLAUDE.md written and reviewed by me; scripts + skills in place with tests
passing; every sheet row has a page (or an approved external link); `wiki-sync` round-trips the
sheet with no diff; `wiki-lint` clean or every remaining warning explained in log.md.

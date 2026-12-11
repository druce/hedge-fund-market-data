# Log

Append-only chronicle, one line per operation (format: CLAUDE.md §Log).

- 2026-12-11 12:30 [setup] read peers (aisurvey CLAUDE.md + scripts, governance skills/taxonomy.yaml/wikilib, governance_wiki SCHEMA.md/skills/scripts, marketdata README) and the 242-row seed sheet
- 2026-12-11 12:40 [decision] wiki fully independent of sibling wikis: no cross-links; register (vendors.csv) instead of a survey
- 2026-12-11 12:40 [decision] scope = hedge-fund front-office data & research; ai-research-tools categories (research-qa, agent-platforms, due-diligence-data-room) kept, 50 rows, local pages (incl. write-ins Vantager (MSCI), Carta, Anduin)
- 2026-12-11 12:45 [decision] cluster split A (by data domain): 8 clusters, 22 categories
- 2026-12-11 12:45 [decision] subcategories for developer-apis, realtime-tick-derivatives, expert-networks, news-sentiment; research-qa subcategories provisional (curator open question: subcategories vs split)
- 2026-12-11 12:45 [decision] vendors.csv register; parent pages bloomberg, sp-global, lseg, ice, msci, moodys, news-corp, deutsche-borse, relx, tmx-group, morningstar (+ row pages doubling: factset, alphasense, bluematrix, onetick, datasite, rogo); aggregator pages snowflake-marketplace, databricks-marketplace
- 2026-12-11 12:45 [decision] taxonomy.yaml → generated taxonomy.md; status vocab adds public-good, acquired-pending, pe-owned; funding recorded but never scored (rating rubric amended); no seed filtering
- 2026-12-11 12:50 [setup] git init; .gitignore (autosave junk, pycache); seeds moved verbatim to raw/seeds/ (survey-market-data.csv byte-identical, cmp-checked; marketdata-README.md); original brief → docs/bootstrap-prompt.md
- 2026-12-11 12:55 [taxonomy] taxonomy.yaml v1 written; all 22 csv_labels and row counts validated against the seed (242 rows); taxonomy.md generated
- 2026-12-11 13:00 [setup] CLAUDE.md, SCHEMA.md, index.md, out-of-scope.md written — awaiting curator review (Phase 1)
- 2026-12-11 13:00 [open] seed open items carried into CLAUDE.md §Open items to verify (SolveBlock, Enverus, ISS STOXX, EPFR, Aiera–BlueMatrix, S&P URLs, 37 unverified flags, big-name ownership sourcing)
- 2026-12-11 13:20 [decision] research-qa subcategories approved: enterprise-doc-analysis, public-equity-ai-analysts, model-integrated-research, + other if needed; curator to review balance after research
- 2026-12-11 14:00 [setup] Phase 2 scripts: wikilib.py (PyYAML frontmatter, slugify, register I/O), wiki-sync.py (Landscape by subcategory, index, taxonomy.md, vendors.csv with label/aka rule, by-name columns, rating-desc row order), wiki-lint.py (all SCHEMA.md §7 codes); gen_taxonomy_md.py refactored to importable build(); tests/test_wiki.py 21 passing (sync --check clean twice, LF, label/aka, vocab booleans, links out of repo, REG, PENDING)
- 2026-12-11 14:05 [register] vendors.csv created from raw/seeds/survey-market-data.csv by scripts/build_register.py (one-time): 242 rows; Major category→Cluster (recomputed from taxonomy), Category/Product columns renamed, empty Subcategory added, response-scale column dropped, every Wiki URL = wiki/vendors/<slug>.md; rows reordered by category (taxonomy order) then seed rating desc then name
- 2026-12-11 14:05 [decision] slug table fixed once → docs/slug-table.csv (label, name, slug, category, aka, sibling_slug). Compound labels named by official product: Bloomberg Terminal, LSEG Workspace, S&P Capital IQ Pro, Massive, Cboe DataShop, Dow Jones Newswires, Event Registry; others = label minus parentheticals. 71 rows have sibling pages; two slugs differ from the sibling's: withai→multiplier, fyva→machine-analyst (slug follows page name)
- 2026-12-11 14:05 [open] seed Wiki URL for Transcripts Platform Aeronaut was already well-formed (wiki/vendors/transcripts-platform-aeronaut.md); the "malformed" note in CLAUDE.md was stale
- 2026-12-11 14:05 [lint] pre-scaffold lint: 242 REG (rows with no page yet) + 44 LINK (index/taxonomy.md → category pages not yet written); expected, cleared by Phase 4
- 2026-12-11 14:20 [setup] Phase 3: six skills in .claude/skills/ (wiki-create, wiki-research, wiki-update, wiki-discover, wiki-lint, wiki-query), each with frontmatter name/description, hard rules and a numbered loop
- 2026-12-11 14:40 [taxonomy] status vocab adds `unverified` (scaffold default: a stub must not assert ownership); taxonomy.md regenerated
- 2026-12-11 14:45 [scaffold] parents & aggregators: 11 parent pages (bloomberg, sp-global, lseg, ice, msci, moodys, news-corp, deutsche-borse, relx, tmx-group, morningstar), 2 aggregator pages (snowflake-marketplace, databricks-marketplace), wiki/overview.md stub; scripts/scaffold.py added (curator parent map: 37 product rows → parent_page, each flagged for sourcing; Verity/CRSP/Vantager/Aiera deals deliberately not mapped)
- 2026-12-11 14:45 [scaffold] terminals-platforms: category page + 12 row pages
- 2026-12-11 14:45 [scaffold] developer-apis: category page + 15 row pages
- 2026-12-11 14:45 [scaffold] realtime-tick-derivatives: category page + 16 row pages
- 2026-12-11 14:45 [scaffold] fixed-income-pricing: category page + 9 row pages
- 2026-12-11 14:45 [scaffold] cds-loans-ratings: category page + 8 row pages
- 2026-12-11 14:45 [scaffold] fundamentals-estimates: category page + 12 row pages
- 2026-12-11 14:45 [scaffold] sec-filings-ownership: category page + 13 row pages
- 2026-12-11 14:45 [scaffold] reference-data: category page + 5 row pages
- 2026-12-11 14:45 [scaffold] index-constituents: category page + 6 row pages
- 2026-12-11 14:45 [scaffold] risk-factor-models: category page + 6 row pages
- 2026-12-11 14:45 [scaffold] securities-lending-flows: category page + 8 row pages
- 2026-12-11 14:45 [scaffold] macro-economic: category page + 8 row pages
- 2026-12-11 14:45 [scaffold] commodities-physical-flows: category page + 11 row pages
- 2026-12-11 14:45 [scaffold] weather: category page + 5 row pages
- 2026-12-11 14:45 [scaffold] transcripts-research-search: category page + 7 row pages
- 2026-12-11 14:45 [scaffold] sell-side-research: category page + 10 row pages

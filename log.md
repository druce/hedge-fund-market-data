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

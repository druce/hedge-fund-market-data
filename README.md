# Hedge Fund Front-Office Data & Research Wiki

**Browse the published site: [druce.ai/hedge-fund-market-data](https://druce.ai/hedge-fund-market-data/)**, a
Quartz build of this repo, redeployed on every push to `master`.

This is a buyer's map of the data, content and research services a hedge fund's front office licenses:
market and reference data, fundamentals, filings, private-markets data, transcripts, sell-side research,
expert networks, news, alternative data, and the AI research tools that sit on top of them. It runs from
free and low-cost developer APIs up to Bloomberg, LSEG and FactSet.

- **253 vendor and product pages** in 23 categories and 8 clusters, plus parent pages for the conglomerates
  (what each bundle contains) and aggregator pages (Snowflake and Databricks marketplaces).
- Every page is rated 1–5 for buy-side salience, and every volatile claim is dated and cited to a cached
  source in `raw/sources/`. Unknowns stay `unverified`.
- Start with [the overview](wiki/overview.md), [the index](index.md), or the comparisons:
  [aggregator vs direct](wiki/comparisons/aggregator-vs-direct.md), [M&A map](wiki/comparisons/ma-map.md),
  [AI-ready data](wiki/comparisons/ai-ready-data.md), [free & low-cost stack](wiki/comparisons/free-and-low-cost-stack.md).
- The register of every page is [`vendors.csv`](vendors.csv).

## How it is built

An LLM-maintained wiki (Karpathy's LLM-wiki method): raw sources are immutable, the wiki layer is written
and kept consistent by Claude Code, and [`CLAUDE.md`](CLAUDE.md) plus [`SCHEMA.md`](SCHEMA.md) are the schema.
`python3 scripts/wiki-sync.py` regenerates tables, index and register; `python3 scripts/wiki-lint.py` checks
the pages; `python3 -m pytest tests/` runs the tests.

Publishing: `.github/workflows/deploy-quartz.yml` assembles the Markdown, runs `scripts/quartz_prep.py` on
that copy to give each page a title, and builds it with [Quartz](https://quartz.jzhao.xyz/) using
`quartz.config.ts`, `quartz.layout.ts` and `custom.scss`.

Content is research notes as of the dates on each page, not investment or procurement advice.

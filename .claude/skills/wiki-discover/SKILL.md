---
name: wiki-discover
description: Find candidate vendors/products missing from a category of the hedge-fund data wiki — search category-name variants and "<top vendor> alternatives/competitors", score candidates, and return a shortlist for curator approval. Never creates pages itself. Use when asked what is missing from a category, for competitors of a vendor, or to widen coverage.
---

# wiki-discover

Discovery proposes; the curator disposes.

## Hard rules

- **Return a shortlist and stop.** No page, row or log entry is created until the curator
  approves names. Approved names then go through `wiki-create` → `wiki-research`.
- **Check for existing pages first**: `grep -ril "<candidate>" wiki/vendors/ docs/slug-table.csv
  out-of-scope.md` — a name variant of an existing page is an `aka`, not a candidate.
- **Scope test** (CLAUDE.md §Scope): front-office data, content or research tooling a hedge fund
  licenses. Generic AI infra, back office, governance/DDQ and retail-only tools are out.

## Loop

1. Read the category page and `taxonomy.yaml` definition; list the current vendors.
2. Search: category name and synonyms ("evaluated bond pricing vendors", "tick data
   providers"), "<top 3 vendors> alternatives / competitors", marketplace category listings
   (Snowflake, Databricks, Neudata-style directories), and trade-press vendor round-ups.
3. Score each candidate (one line each):
   | Candidate | URL | Scale evidence | Press | Buy-side evidence | Direct-licensable? | Fit (primary category) | Suggested rating band |
4. Return the shortlist, best first, with one sentence on why each is or is not a gap. Note any
   candidate that would push the category past 20 vendors (split proposal needed).
5. After approval only: log `- YYYY-MM-DD HH:MM [discover] <category>: N approved (…)` and hand off.

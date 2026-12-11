#!/usr/bin/env python3
"""Regenerate taxonomy.md (human-readable) from taxonomy.yaml (source of truth).

Never edit taxonomy.md by hand — edit taxonomy.yaml and re-run:
    python3 scripts/gen_taxonomy_md.py [--check]
--check exits 1 if taxonomy.md is out of date (used by wiki-lint and tests).
Live vendor counts are filled in from wiki/vendors/*.md once pages exist.
"""
import glob, os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = "--check" in sys.argv


def live_counts():
    """category slug -> number of vendor pages whose primary category it is."""
    counts = {}
    for p in glob.glob(os.path.join(ROOT, "wiki/vendors/*.md")):
        m = re.match(r"^---\n(.*?)\n---", open(p).read(), re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        if not fm.get("listed", True):
            continue
        cats = fm.get("categories") or []
        if cats:
            counts[cats[0]] = counts.get(cats[0], 0) + 1
    return counts


def build():
    tax = yaml.safe_load(open(os.path.join(ROOT, "taxonomy.yaml")))
    counts = live_counts()
    clusters = {c["slug"]: c["name"] for c in tax["clusters"]}
    L = [
        "# Taxonomy",
        "",
        "**GENERATED from `taxonomy.yaml` by `scripts/gen_taxonomy_md.py` — do not edit by hand.**",
        f"Taxonomy version {tax['version']}, last updated {tax['last_updated']}.",
        "",
        "Vendors = listed vendor pages whose primary category this is (0 until pages exist); "
        "seed = rows in the 2026-12-11 seed sheet. Guideline: < 20 vendors per category.",
        "",
        "| Cluster | Category | Vendors | Seed |",
        "|---|---|---|---|",
    ]
    for c in tax["categories"]:
        L.append(f"| {c['cluster']} | [{c['name']}](wiki/categories/{c['slug']}.md) (`{c['slug']}`) "
                 f"| {counts.get(c['slug'], 0)} | {c['rows_at_seed']} |")
    L.append(f"| **Total** | | **{sum(counts.values())}** | **{sum(c['rows_at_seed'] for c in tax['categories'])}** |")
    n = 0
    for cl, cname in clusters.items():
        L += ["", f"## {cname} (`{cl}`)", ""]
        for c in [c for c in tax["categories"] if c["cluster"] == cl]:
            n += 1
            L += [f"### {n}. {c['slug']}", "",
                  f"- **Name / CSV label:** {c['csv_label']}",
                  f"- **Definition:** {c['definition']}"]
            subs = c.get("subcategories") or {}
            if subs:
                L.append("- **Subcategories:** " + " · ".join(f"{v} (`{k}`)" for k, v in subs.items()))
            L.append("")
    L += ["## Parent and aggregator pages", "",
          "- **Parent pages (not CSV rows):** " + ", ".join(f"`{s}`" for s in tax["parents"]["new_pages"]),
          "- **Row pages that double as parent:** " + ", ".join(f"`{s}`" for s in tax["parents"]["row_pages_doubling_as_parent"]),
          "- **Aggregator pages (not CSV rows):** " + ", ".join(f"`{s}`" for s in tax["aggregator_pages"]),
          "", "## Controlled vocabularies", ""]
    for k, v in tax["vocab"].items():
        L.append(f"- **`{k}`:** " + " · ".join(f"`{x}`" for x in v))
    return "\n".join(L).rstrip() + "\n"


def main():
    new = build()
    path = os.path.join(ROOT, "taxonomy.md")
    old = open(path).read() if os.path.exists(path) else None
    if CHECK:
        print("taxonomy.md up to date" if old == new else "taxonomy.md is STALE — run scripts/gen_taxonomy_md.py")
        sys.exit(0 if old == new else 1)
    if old != new:
        open(path, "w").write(new)
        print("WROTE taxonomy.md")
    else:
        print("taxonomy.md unchanged")


if __name__ == "__main__":
    main()

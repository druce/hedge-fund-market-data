#!/usr/bin/env python3
"""ONE-TIME Phase 2 transform: raw/seeds/survey-market-data.csv -> vendors.csv + docs/slug-table.csv.

The seed is never edited. Each row gets a page `name` and a permanent `slug` (CLAUDE.md §Naming):
by default the label with parentheticals stripped; for long or compound labels, the official
product name from NAMES below, with the original label kept in `aka`. The slug table is decided
once here and is what Phase 4 scaffolds from.

    python3 scripts/build_register.py          # refuses to overwrite an existing vendors.csv
    python3 scripts/build_register.py --force
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wikilib import categories_by_slug, path, register_text, slugify, wiki_slug  # noqa: E402

SEED = path("raw", "seeds", "survey-market-data.csv")
TABLE = path("docs", "slug-table.csv")

# label -> official name, where stripping parentheticals is not enough (compound labels,
# generic descriptors). Slug = slugify(name) unless SLUGS overrides it.
NAMES = {
    "Bloomberg Terminal / Data License / B-PIPE": "Bloomberg Terminal",
    "LSEG Workspace / Data Platform (Refinitiv)": "LSEG Workspace",
    "S&P Capital IQ Pro (incl. Compustat / Xpressfeed)": "S&P Capital IQ Pro",
    "Massive.com (former Polygon)": "Massive",
    "Cboe DataShop / LiveVol": "Cboe DataShop",
    "Dow Jones Newswires / Factiva": "Dow Jones Newswires",
    "Event Registry / NewsAPI.ai": "Event Registry",
    "CRSP / WRDS": "CRSP / WRDS",
}
SLUGS = {
    "CRSP / WRDS": "crsp-wrds",
}


def main():
    if os.path.exists(path("vendors.csv")) and "--force" not in sys.argv:
        sys.exit("vendors.csv exists; this is a one-time transform (use --force to rebuild)")
    cats = categories_by_slug()
    label2cat = {c["csv_label"]: c for c in cats.values()}
    with open(SEED, newline="") as f:
        seed = list(csv.DictReader(f))

    rows, table, seen = [], [], {}
    for r in seed:
        label = r["Product (answer option)"].strip()
        cat = label2cat[r["Category (survey question)"].strip()]
        name = NAMES.get(label) or re.sub(r"\s*\([^)]*\)", "", label).strip()
        slug = SLUGS.get(label) or slugify(name)
        if slug in seen:
            sys.exit(f"slug collision: {slug} ({seen[slug]!r} vs {label!r})")
        seen[slug] = label
        sib = wiki_slug(r.get("Wiki URL"))
        rows.append({
            "Cluster": cat["cluster"], "Category": cat["csv_label"], "Subcategory": "",
            "Product": label, "Flag / Note": r["Flag / Note"], "Rating (1-5)": r["Rating (1-5)"],
            "Vendor URL": r["Vendor URL"], "Wiki URL": f"wiki/vendors/{slug}.md",
        })
        table.append({"label": label, "name": name, "slug": slug, "category": cat["slug"],
                      "aka": label if label != name else "", "sibling_slug": sib or ""})

    # rows of one category contiguous, in taxonomy order (seed order kept within a category)
    order = {c["csv_label"]: i for i, c in enumerate(cats.values())}
    rows.sort(key=lambda x: order[x["Category"]])
    table.sort(key=lambda x: list(cats).index(x["category"]))
    with open(path("vendors.csv"), "w", newline="") as f:
        f.write(register_text(rows))
    os.makedirs(os.path.dirname(TABLE), exist_ok=True)
    with open(TABLE, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["label", "name", "slug", "category", "aka", "sibling_slug"],
                           lineterminator="\n")
        w.writeheader()
        w.writerows(table)
    renamed = [t for t in table if t["sibling_slug"] and t["sibling_slug"] != t["slug"]]
    print(f"vendors.csv: {len(rows)} rows; slug table: {len(table)}; "
          f"imports: {sum(1 for t in table if t['sibling_slug'])}; "
          f"slug differs from sibling: {[(t['sibling_slug'], t['slug']) for t in renamed]}")


if __name__ == "__main__":
    main()

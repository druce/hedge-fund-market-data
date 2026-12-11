#!/usr/bin/env python3
"""Phase 4 scaffold: write stub pages from docs/slug-table.csv + taxonomy.yaml. Never overwrites.

    python3 scripts/scaffold.py --category <slug>   # that category's page + its row pages
    python3 scripts/scaffold.py --parents           # parent + aggregator pages, overview stub

Stubs assert nothing: data-buyer fields `unverified`, sections `Unverified.`, status
`unverified`, a provisional seed rating. The only structural claims are the curator's parent
map below (CLAUDE.md §Naming), which each such page flags for sourcing.
"""
import argparse
import csv
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wikilib as W  # noqa: E402

TODAY = dt.date.today().isoformat()

PARENTS = {  # parent slug -> (page name, company string used on product pages)
    "bloomberg": ("Bloomberg", "Bloomberg L.P."),
    "sp-global": ("S&P Global", "S&P Global"),
    "lseg": ("LSEG", "London Stock Exchange Group (LSEG)"),
    "ice": ("ICE", "Intercontinental Exchange (ICE)"),
    "msci": ("MSCI", "MSCI"),
    "moodys": ("Moody's", "Moody's"),
    "news-corp": ("News Corp", "News Corp"),
    "deutsche-borse": ("Deutsche Börse", "Deutsche Börse Group"),
    "relx": ("RELX", "RELX"),
    "tmx-group": ("TMX Group", "TMX Group"),
    "morningstar": ("Morningstar", "Morningstar"),
    # row pages doubling as parent
    "factset": ("FactSet", "FactSet"),
    "alphasense": ("AlphaSense", "AlphaSense"),
}
AGGREGATORS = {"snowflake-marketplace": "Snowflake Marketplace",
               "databricks-marketplace": "Databricks Marketplace"}

# Curator parent map (CLAUDE.md §Naming): row slug -> parent slug. Unconfirmed deals
# (Verity→TMX, CRSP→Morningstar, Vantager→MSCI, Aiera→BlueMatrix) are deliberately absent.
PRODUCT_OF = {
    **{s: "bloomberg" for s in ["bloomberg-terminal", "bloomberg-bval", "bloomberg-indices",
                                "bloomberg-port", "bloomberg-event-driven-feeds"]},
    **{s: "sp-global" for s in ["sp-capital-iq-pro", "sp-global-evaluated-bond-pricing",
                                "sp-global-cds-pricing", "sp-global-loan-pricing",
                                "sp-global-ratings-data", "sp-global-pmi", "sp-dow-jones-indices",
                                "sp-global-securities-finance", "sp-global-platts"]},
    **{s: "lseg" for s in ["lseg-workspace", "lseg-pricing-service", "lseg-streetevents",
                           "reuters-news-via-lseg", "ftse-russell"]},
    **{s: "ice" for s in ["ice-data-services", "ice-pricing-reference-data", "nyse-taq"]},
    **{s: "msci" for s in ["msci-indexes", "msci-barra"]},
    **{s: "moodys" for s in ["moodys-ratings-data", "moodys-orbis"]},
    **{s: "factset" for s in ["factset-callstreet", "factset-streetaccount",
                              "factset-portfolio-analytics-risk"]},
    **{s: "alphasense" for s in ["bamsec", "tegus", "stream-by-alphasense", "canalyst"]},
    "dow-jones-newswires": "news-corp",
    "morningstar-direct": "morningstar",
    "stoxx": "deutsche-borse", "axioma": "deutsche-borse",
    "intelligize": "relx", "icis": "relx",
    "wall-street-horizon": "tmx-group",
}
DOUBLING = {"factset", "alphasense", "bluematrix", "onetick", "datasite", "rogo"}

OWN_FLAG = ("- Ownership (`company`, `parent_page`) set at scaffold from the curator's parent map "
            "(CLAUDE.md §Naming), not yet from a cached source: cite one during research.")


def load_table():
    with open(W.path("docs", "slug-table.csv"), newline="") as f:
        table = list(csv.DictReader(f))
    reg = {W.wiki_slug(r["Wiki URL"]): r for r in W.read_register()}
    for t in table:
        t["row"] = reg[t["slug"]]
    return table


def base_fm(name, slug, kind, categories, listed, rating, note, website="unverified", aka=()):
    return {
        "name": name, "slug": slug, "kind": kind, "aka": list(aka), "website": website or "unverified",
        "company": None, "parent_page": None, "categories": categories, "subcategory": None,
        "listed": listed, "status": "unverified", "ownership_note": None, "verify_after": None,
        "founded": "unverified", "hq": "unverified", "funding": "unverified",
        "hf_traction": "unverified", "asset_classes": ["unverified"], "data_types": ["unverified"],
        "delivery": ["unverified"], "history_depth": "unverified", "latency": ["unverified"],
        "point_in_time": "unverified", "pricing_model": ["unverified"], "free_tier": "unverified",
        "redistribution": "unverified", "ai_use_terms": "unverified", "available_via": [],
        "direct": "unverified", "rating": rating, "rating_note": note, "rating_date": TODAY,
        "seed_refs": ["survey-market-data.csv"], "last_verified": TODAY,
    }


def body(kind, flags, extra=""):
    out = []
    for h in W.VENDOR_SECTIONS:
        txt = "Unverified."
        if h == "Flags":
            txt = "\n".join(flags) if flags else "None yet."
        if h == "Sources":
            txt = "None cached yet."
        out.append(f"## {h}\n\n{txt}\n")
        if kind in W.EXTRA_SECTION and h == W.EXTRA_SECTION[kind][1]:
            out.append(f"## {W.EXTRA_SECTION[kind][0]}\n\n{extra or 'Unverified.'}\n")
    return "\n".join(out)


def products_table(parent, table):
    cats = W.categories_by_slug()
    rows = [t for t in table if PRODUCT_OF.get(t["slug"]) == parent]
    if not rows:
        return "Unverified."
    L = ["| Product | Category | What the bundle gives you | Also sold direct? |", "|---|---|---|---|"]
    for t in rows:
        c = cats[t["category"]]
        L.append(f"| [{t['name']}]({t['slug']}.md) | [{c['name']}](../categories/{c['slug']}.md) "
                 f"| Unverified. | unverified |")
    return "\n".join(L) + "\n\nThird-party datasets redistributed: unverified."


def write_new(rel, text, made):
    p = W.path(rel)
    if os.path.exists(p):
        return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", newline="") as f:
        f.write(text)
    made.append(rel)


def row_page(t, table):
    slug, row = t["slug"], t["row"]
    parent = PRODUCT_OF.get(slug)
    kind = "parent" if slug in DOUBLING else ("product" if parent else "vendor")
    rating = int(row["Rating (1-5)"]) if row["Rating (1-5)"].strip().isdigit() else 2
    fm = base_fm(t["name"], slug, kind, [t["category"]], True, rating,
                 "Seed-sheet rating; not yet researched.", row["Vendor URL"],
                 [t["aka"]] if t["aka"] else [])
    flags = []
    if parent:
        fm["company"] = PARENTS[parent][1]
        fm["parent_page"] = parent
        flags.append(OWN_FLAG)
    note = row["Flag / Note"].strip()
    if note:
        flags.append(f"- Per the seed sheet (2026-12-11): \"{note}\". Not yet sourced.")
    extra = products_table(slug, table) if kind == "parent" else ""
    return W.dump_fm(fm, W.VENDOR_KEYS) + "\n" + body(kind, flags, extra)


def category_page(c, tax):
    same = [x for x in tax["categories"] if x["cluster"] == c["cluster"] and x["slug"] != c["slug"]]
    fm = {"name": c["name"], "slug": c["slug"], "cluster": c["cluster"], "csv_label": c["csv_label"],
          "vendor_count": 0, "last_verified": TODAY}
    adj = "\n".join(f"- [{x['name']}]({x['slug']}.md)" for x in same) or "Unverified."
    flags = []
    if c["rows_at_seed"] >= 20:
        flags.append(f"- {c['rows_at_seed']} seed rows, over the < 20 guideline; kept as one category with "
                     "subcategories by curator choice (2026-12-11). Review subcategory balance after research.")
    return (W.dump_fm(fm, W.CATEGORY_KEYS) + "\n"
            f"## Definition\n\n{c['definition']}\n\n"
            "## Landscape\n\n"
            "| Vendor | One-liner | Status | Direct? | Via | Rating |\n|---|---|---|---|---|---|\n\n"
            "## Aggregator vs direct\n\nUnverified.\n\n"
            "## How to evaluate\n\nUnverified.\n\n"
            f"## Adjacent categories\n\n{adj}\n\n"
            f"## Flags\n\n{chr(10).join(flags) or 'None yet.'}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--category")
    ap.add_argument("--parents", action="store_true")
    a = ap.parse_args()
    tax = W.load_taxonomy()
    table = load_table()
    made = []
    if a.category:
        c = W.categories_by_slug(tax)[a.category]
        write_new(f"wiki/categories/{c['slug']}.md", category_page(c, tax), made)
        for t in table:
            if t["category"] == c["slug"]:
                write_new(f"wiki/vendors/{t['slug']}.md", row_page(t, table), made)
    if a.parents:
        for slug in tax["parents"]["new_pages"]:
            name = PARENTS[slug][0]
            prods = [t for t in table if PRODUCT_OF.get(t["slug"]) == slug]
            cats = list(dict.fromkeys(t["category"] for t in prods)) or ["terminals-platforms"]
            rating = max((int(t["row"]["Rating (1-5)"]) for t in prods), default=3)
            fm = base_fm(name, slug, "parent", cats, False, rating,
                         "Provisional: highest seed rating among its product rows; not yet researched.")
            write_new(f"wiki/vendors/{slug}.md", W.dump_fm(fm, W.VENDOR_KEYS) + "\n"
                      + body("parent", [], products_table(slug, table)), made)
        for slug, name in AGGREGATORS.items():
            fm = base_fm(name, slug, "aggregator", ["terminals-platforms"], False, 3,
                         "Placeholder rating for a non-row aggregator page; rate during research.")
            write_new(f"wiki/vendors/{slug}.md", W.dump_fm(fm, W.VENDOR_KEYS) + "\n"
                      + body("aggregator", []), made)
        write_new("wiki/overview.md",
                  "---\nname: Overview\nslug: overview\nkind: overview\nlast_verified: " + TODAY + "\n---\n\n"
                  "# Overview: the hedge-fund front-office data landscape\n\n"
                  "Stub (Phase 4). The thesis is written in Phase 8 from researched pages.\n\n"
                  "## Aggregator vs direct\n\nUnverified.\n\n## Buy vs build\n\nUnverified.\n\n"
                  "## AI readiness\n\nUnverified.\n\n"
                  "See the [taxonomy](../taxonomy.md) and [index](../index.md).\n", made)
    print(f"created {len(made)}: " + ", ".join(made))


if __name__ == "__main__":
    main()

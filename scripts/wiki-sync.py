#!/usr/bin/env python3
"""wiki-sync: regenerate everything derived from the pages (SCHEMA.md §4–§6).

Rebuilds, in order:
  1. category pages: the `## Landscape` tables (one per subcategory when the category has
     them, plus `### Unassigned`) and `vendor_count`;
  2. index.md: headline count, the Pages column of the status table, and everything from
     `## Categories` to the end;
  3. taxonomy.md (via gen_taxonomy_md.build);
  4. vendors.csv: Cluster recomputed from Category; Product by the label/aka rule; Vendor URL,
     Wiki URL, Rating and bare status flags from the pages; rows ordered by category
     (taxonomy order), then rating desc, then name. Category and Subcategory are never
     changed here: they flow CSV -> wiki (lint REG reports a mismatch).

Rows whose page does not exist yet are kept (scaffolding pending); lint reports them.
    python3 scripts/wiki-sync.py [--check]     # --check: write nothing, exit 1 on drift
"""
import importlib.util
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wikilib as W  # noqa: E402

CHECK = "--check" in sys.argv
changes = []

LANDSCAPE_HDR = "| Vendor | One-liner | Status | Direct? | Via | Rating |\n|---|---|---|---|---|---|\n"
FLAG_WORD = {"independent": "Independent", "public": "Public", "pe-owned": "PE-owned",
             "acquired": "Acquired", "acquired-pending": "Acquisition pending",
             "subsidiary": "Subsidiary", "public-good": "Public good", "pivoted": "Pivoted",
             "stealth": "Stealth", "defunct": "Defunct"}


def write(rel, new):
    p = W.path(rel)
    old = W.read(p) if os.path.exists(p) else None
    if old == new:
        return
    changes.append(rel)
    if not CHECK:
        with open(p, "w", newline="") as f:
            f.write(new)


def rating_of(page):
    r = page["fm"].get("rating")
    return r if isinstance(r, int) else 0


def sort_key(slug, pages):
    return (-rating_of(pages[slug]), str(pages[slug]["fm"].get("name", slug)).lower())


def oneliner(page, limit=110):
    """First sentence of `## What it is`, links and markup stripped."""
    t = re.sub(r"\s+", " ", W.section(page["body"], "What it is"))
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*_`|]", "", t).strip()
    if not t or t.lower().startswith("unverified"):
        return "unverified"
    s = re.split(r"(?<=[a-z0-9)])\.\s+(?=[A-Z])", t)[0].strip().rstrip(".")
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0] + "…"
    return s


def via_cell(fm, pages):
    out = []
    for v in fm.get("available_via") or []:
        name = pages[v]["fm"].get("name", v) if v in pages else v
        out.append(f"[{name}](../vendors/{v}.md)" if v in pages else v)
    return ", ".join(out) or "—"


def sync_categories(tax, pages):
    listed = {s: p for s, p in pages.items() if not p["error"] and p["fm"].get("listed")}
    for c in tax["categories"]:
        rel = f"wiki/categories/{c['slug']}.md"
        if not os.path.exists(W.path(rel)):
            continue
        text = W.read(W.path(rel))
        members = sorted((s for s, p in listed.items() if W.primary(p["fm"]) == c["slug"]),
                         key=lambda s: sort_key(s, pages))
        m = re.search(r"^## Landscape[ \t]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        if m:
            old = m.group(1)
            prev = {}
            for row in re.findall(r"^\|.*\|[ \t]*$", old, re.M):
                cells = [x.strip() for x in row.strip().strip("|").split("|")]
                sm = re.search(r"\(\.\./vendors/([a-z0-9-]+)\.md\)", cells[0])
                if sm and len(cells) >= 2:
                    prev[sm.group(1)] = cells[1]
            intro = re.split(r"^(?:\||###)", old, maxsplit=1, flags=re.M)[0].strip()

            def table(slugs):
                rows = []
                for s in slugs:
                    fm = pages[s]["fm"]
                    one = prev.get(s)
                    if not one or one == "unverified":
                        one = oneliner(pages[s])
                    rows.append(f"| [{fm.get('name', s)}](../vendors/{s}.md) | {one} | "
                                f"{fm.get('status', 'unverified')} | {fm.get('direct', 'unverified')} | "
                                f"{via_cell(fm, pages)} | {fm.get('rating', '')} |")
                return LANDSCAPE_HDR + "".join(r + "\n" for r in rows)

            parts = [intro + "\n\n"] if intro else []
            subs = c.get("subcategories") or {}
            if subs:
                for key, label in subs.items():
                    group = [s for s in members if pages[s]["fm"].get("subcategory") == key]
                    if group or key != "other":
                        parts.append(f"### {label}\n\n" + table(group) + "\n")
                rest = [s for s in members if pages[s]["fm"].get("subcategory") not in subs]
                parts.append("### Unassigned\n\n" + table(rest) + "\n")
            else:
                parts.append(table(members) + "\n")
            text = text[:m.start(1)] + "\n" + "".join(parts) + text[m.end(1):]
        text = re.sub(r"^vendor_count:.*$", f"vendor_count: {len(members)}", text, count=1, flags=re.M)
        write(rel, text)


def sync_index(tax, pages):
    rel = "index.md"
    idx = W.read(W.path(rel))
    listed = [s for s, p in pages.items() if not p["error"] and p["fm"].get("listed")]
    idx = re.sub(r"^\*\*\d+ listed vendor pages\*\*", f"**{len(listed)} listed vendor pages**",
                 idx, count=1, flags=re.M)
    count = {c["slug"]: 0 for c in tax["categories"]}
    for s in listed:
        pc = W.primary(pages[s]["fm"])
        if pc in count:
            count[pc] += 1
    unlisted = [s for s, p in pages.items() if not p["error"] and not p["fm"].get("listed")]

    def fix_row(m):
        cells = m.group(0).split("|")
        cm = re.search(r"\(`([a-z0-9-]+)`\)", cells[2])
        if cm and cm.group(1) in count:
            cells[4] = f" {count[cm.group(1)]} "
        elif cells[1].strip() == "parents & aggregators":
            cells[4] = f" {len(unlisted)} "
        return "|".join(cells)

    idx = re.sub(r"^\|[^|\n]*\|[^|\n]*\|[^|\n]*\|[^|\n]*\|[^|\n]*\|$", fix_row, idx, flags=re.M)

    clusters = {c["slug"]: c["name"] for c in tax["clusters"]}
    L = ["## Categories", "",
         "_Generated by `scripts/wiki-sync.py` — do not edit below this line._", ""]
    for cl, cname in clusters.items():
        L += [f"### {cname} (`{cl}`)", ""]
        for c in [c for c in tax["categories"] if c["cluster"] == cl]:
            members = sorted((s for s in listed if W.primary(pages[s]["fm"]) == c["slug"]),
                             key=lambda s: sort_key(s, pages))
            names = ", ".join(f"[{pages[s]['fm'].get('name', s)}](wiki/vendors/{s}.md)" for s in members)
            L.append(f"- **[{c['name']}](wiki/categories/{c['slug']}.md)** ({len(members)}): {names or '—'}")
        L.append("")
    L += ["### Parent & aggregator pages", ""]
    nonrow = sorted(unlisted, key=lambda s: s)
    doubling = [s for s in listed if pages[s]["fm"].get("kind") == "parent"]
    L.append("- " + (", ".join(f"[{pages[s]['fm'].get('name', s)}](wiki/vendors/{s}.md) ({pages[s]['fm'].get('kind')})"
                               for s in nonrow) or "—"))
    if doubling:
        L.append("- Row pages doubling as parent: " +
                 ", ".join(f"[{pages[s]['fm'].get('name', s)}](wiki/vendors/{s}.md)" for s in sorted(doubling)))
    start = idx.index("## Categories")
    idx = idx[:start] + "\n".join(L).rstrip() + "\n"
    write(rel, idx)


def sync_taxonomy_md():
    spec = importlib.util.spec_from_file_location("gen_taxonomy_md", W.path("scripts", "gen_taxonomy_md.py"))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    write("taxonomy.md", mod.build())


def sync_register(tax, pages):
    rows = W.read_register()
    if not rows:
        return
    cats = W.categories_by_slug(tax)
    label2cat = {c["csv_label"]: c for c in cats.values()}
    order = {c["csv_label"]: i for i, c in enumerate(tax["categories"])}
    seen = set()
    for r in rows:
        cat = label2cat.get((r.get("Category") or "").strip())
        if cat:
            r["Cluster"] = cat["cluster"]
        slug = W.wiki_slug(r.get("Wiki URL"))
        page = pages.get(slug) if slug else None
        if not page or page["error"]:
            continue
        seen.add(slug)
        fm = page["fm"]
        name = str(fm.get("name", slug))
        label = (r.get("Product") or "").strip()
        akas = [str(a).casefold() for a in fm.get("aka") or []]
        keep = label and (label.casefold() == name.casefold() or label.casefold() in akas
                          or name.casefold() in label.casefold())
        r["Product"] = label if keep else name
        site = fm.get("website")
        if site and site not in ("unverified", "null"):
            r["Vendor URL"] = site
        r["Wiki URL"] = f"wiki/vendors/{slug}.md"
        if isinstance(fm.get("rating"), int):
            r["Rating (1-5)"] = str(fm["rating"])
        note = (r.get("Flag / Note") or "").strip()
        word = FLAG_WORD.get(fm.get("status"))
        if word and (not note or note.lower() in [w.lower() for w in FLAG_WORD.values()]):
            r["Flag / Note"] = word
    for s, p in pages.items():          # listed pages with no row get one (curator then reviews)
        if p["error"] or not p["fm"].get("listed") or s in seen:
            continue
        cat = cats.get(W.primary(p["fm"]))
        if not cat:
            continue
        rows.append({"Cluster": cat["cluster"], "Category": cat["csv_label"],
                     "Subcategory": p["fm"].get("subcategory") or "", "Product": p["fm"].get("name", s),
                     "Flag / Note": FLAG_WORD.get(p["fm"].get("status"), ""),
                     "Rating (1-5)": str(p["fm"].get("rating", "")),
                     "Vendor URL": p["fm"].get("website", ""), "Wiki URL": f"wiki/vendors/{s}.md"})

    def key(r):
        try:
            rating = int(r.get("Rating (1-5)") or 0)
        except ValueError:
            rating = 0
        return (order.get(r.get("Category"), 999), -rating, (r.get("Product") or "").lower())

    rows.sort(key=key)
    write(W.REGISTER, W.register_text(rows))


def main():
    tax = W.load_taxonomy()
    pages = W.load_pages("vendors")
    sync_categories(tax, pages)
    sync_index(tax, pages)
    sync_taxonomy_md()
    sync_register(tax, pages)
    bad = [s for s, p in pages.items() if p["error"]]
    if bad:
        print(f"!! frontmatter errors (skipped): {bad}")
    print(f"pages: {len(pages)} | " + ("WOULD CHANGE: " if CHECK else "WROTE: ")
          + (", ".join(changes) if changes else "nothing"))
    sys.exit(1 if (CHECK and changes) else 0)


if __name__ == "__main__":
    main()

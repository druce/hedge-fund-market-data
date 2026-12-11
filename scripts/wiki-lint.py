#!/usr/bin/env python3
"""wiki-lint: the checks of SCHEMA.md §7. Prints `[CODE] path: message`; exit 0 when clean.

    python3 scripts/wiki-lint.py            # all checks
    python3 scripts/wiki-lint.py --summary  # counts per code only
Warnings (exit 0 on their own): STALE, DUP, SIZE.
"""
import datetime as dt
import glob
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wikilib as W  # noqa: E402

WARN = {"STALE", "DUP", "SIZE"}
findings = []


def add(code, p, msg):
    findings.append((code, os.path.relpath(p, W.ROOT) if os.path.isabs(p) else p, msg))


def as_date(v):
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v))
    except ValueError:
        return None


def norm(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\([^)]*\)", "", str(s).lower()))


def lint_vendors(tax, pages, today):
    vocab = tax["vocab"]
    cats = W.categories_by_slug(tax)
    role_pages = set(tax["parents"]["new_pages"]) | set(tax["parents"]["row_pages_doubling_as_parent"]) \
        | set(tax["aggregator_pages"]) | set(vocab["available_via"])
    for slug, pg in pages.items():
        p, fm, body = pg["path"], pg["fm"], pg["body"]
        if pg["error"]:
            add("FM-PARSE", p, pg["error"])
            continue
        for k in W.VENDOR_KEYS:
            if k not in fm:
                add("FM-MISSING", p, f"missing key `{k}`")
            elif fm[k] is None and k not in W.NULLABLE:
                add("FM-MISSING", p, f"`{k}` is null (only {sorted(W.NULLABLE)} may be)")
        if fm.get("slug") != slug:
            add("FM-MISSING", p, f"slug `{fm.get('slug')}` != filename")
        kind = fm.get("kind")
        # VOCAB
        for k in ("kind", "status", "point_in_time", "direct"):
            if k in fm and fm[k] is not None and fm[k] not in vocab[k]:
                add("VOCAB", p, f"{k}: {fm[k]!r} not in vocab" +
                    (" (unquoted yes/no/true/false parse as booleans: quote them)" if isinstance(fm[k], bool) else ""))
        for k in ("asset_classes", "data_types", "delivery", "latency", "pricing_model", "available_via"):
            v = fm.get(k)
            if v is None:
                continue
            if not isinstance(v, list):
                add("VOCAB", p, f"{k} must be a list")
                continue
            for x in v:
                if x not in vocab[k]:
                    add("VOCAB", p, f"{k}: {x!r} not in vocab")
        # BODY
        heads = re.findall(r"^## (.+?)\s*$", body, re.M)
        want = list(W.VENDOR_SECTIONS)
        if kind in W.EXTRA_SECTION:
            extra, after = W.EXTRA_SECTION[kind]
            want.insert(want.index(after) + 1, extra)
        got = [h for h in heads if h in want]
        if got != want:
            missing = [h for h in want if h not in heads]
            add("BODY", p, f"sections missing {missing}" if missing else f"sections out of order: {got}")
        # CATEGORY
        cl = fm.get("categories") or []
        if not cl:
            add("CATEGORY", p, "no categories")
        for c in cl:
            if c not in cats:
                add("CATEGORY", p, f"unknown category `{c}`")
        sub = fm.get("subcategory")
        if sub is not None:
            subs = (cats.get(W.primary(fm)) or {}).get("subcategories") or {}
            if sub not in subs:
                add("CATEGORY", p, f"subcategory `{sub}` not defined for `{W.primary(fm)}`")
        # VIA
        for v in fm.get("available_via") or []:
            tp = pages.get(v)
            if not tp:
                add("VIA", p, f"available_via `{v}` has no page")
            elif tp["fm"].get("kind") not in ("parent", "aggregator") and v not in role_pages:
                add("VIA", p, f"available_via `{v}` is not a parent/aggregator page")
        # PARENT
        if kind == "product" and not fm.get("company"):
            add("PARENT", p, "kind: product needs `company`")
        pp = fm.get("parent_page")
        if pp and (pp not in pages or pages[pp]["fm"].get("kind") != "parent"):
            add("PARENT", p, f"parent_page `{pp}` is not a kind: parent page")
        # PENDING
        if fm.get("status") == "acquired-pending":
            va = as_date(fm.get("verify_after"))
            if not va:
                add("PENDING", p, "status acquired-pending needs a verify_after date")
            elif va < today:
                add("PENDING", p, f"verify_after {va} has passed: re-check whether the deal closed")
        # RATING
        r = fm.get("rating")
        if not isinstance(r, int) or isinstance(r, bool) or not 1 <= r <= 5:
            add("RATING", p, f"rating {r!r} not an integer 1-5")
        note = fm.get("rating_note")
        if not isinstance(note, str) or not note.strip() or "\n" in note or len(note) > 140:
            add("RATING", p, "rating_note must be one non-empty line ≤ 140 chars")
        # STALE
        for k in ("last_verified", "rating_date"):
            d = as_date(fm.get(k))
            if d is None:
                add("FM-MISSING", p, f"`{k}` is not a YYYY-MM-DD date")
            elif (today - d).days > 90:
                add("STALE", p, f"{k} {d} is > 90 days old")
        # SRC
        srcs = W.section(body, "Sources")
        links = re.findall(r"\]\(([^)]+)\)", srcs)
        for u in links:
            t = os.path.normpath(os.path.join(os.path.dirname(p), u.split("#")[0]))
            if not t.startswith(W.path("raw", "sources") + os.sep):
                add("SRC", p, f"Sources link `{u}` is not under raw/sources/")
        all_unverified = all(fm.get(k) in ("unverified", ["unverified"], []) for k in W.DATA_BUYER)
        if not links and not all_unverified:
            add("SRC", p, "data-buyer fields are filled but `## Sources` cites nothing")


def lint_categories(tax, pages):
    cats = W.categories_by_slug(tax)
    present = {os.path.basename(p)[:-3]: p for p in glob.glob(W.path("wiki", "categories", "*.md"))}
    for slug, p in present.items():
        try:
            fm, body = W.split_fm(W.read(p))
        except Exception as e:  # noqa: BLE001
            add("FM-PARSE", p, str(e))
            continue
        for k in W.CATEGORY_KEYS:
            if k not in fm:
                add("FM-MISSING", p, f"missing key `{k}`")
        c = cats.get(slug)
        if not c:
            add("CATEGORY", p, "category page not in taxonomy.yaml")
            continue
        for k in ("cluster", "csv_label", "name"):
            if fm.get(k) != c[k]:
                add("CATEGORY", p, f"{k} {fm.get(k)!r} != taxonomy {c[k]!r}")
        members = [s for s, pg in pages.items() if not pg["error"] and pg["fm"].get("listed")
                   and W.primary(pg["fm"]) == slug]
        land = W.section(body, "Landscape")
        rows = re.findall(r"^\| \[[^\]]*\]\(\.\./vendors/([a-z0-9-]+)\.md\)", land, re.M)
        if fm.get("vendor_count") != len(members) or len(rows) != len(members):
            add("COUNT", p, f"vendor_count={fm.get('vendor_count')}, pages={len(members)}, "
                            f"Landscape rows={len(rows)} (run wiki-sync)")
        if len(members) >= 20 and not c.get("subcategories"):
            add("SIZE", p, f"{len(members)} vendors and no subcategories: propose a split in log.md")
    for slug in cats:
        if slug not in present and glob.glob(W.path("wiki", "vendors", "*.md")):
            add("CATEGORY", f"wiki/categories/{slug}.md", "category page missing")


def lint_register(tax, pages):
    rows = W.read_register()
    if not rows:
        add("REG", W.REGISTER, "vendors.csv missing or empty")
        return
    if list(rows[0].keys()) != W.REG_COLS:
        add("REG", W.REGISTER, f"header != {W.REG_COLS}")
    raw = W.read(W.path(W.REGISTER))
    if "\r" in raw:
        add("REG", W.REGISTER, "CRLF line endings (must be LF)")
    cats = W.categories_by_slug(tax)
    label2cat = {c["csv_label"]: c for c in cats.values()}
    by_slug = defaultdict(list)
    blocks = []
    for i, r in enumerate(rows, start=2):
        loc = f"{W.REGISTER}:{i}"
        if (r.get("Product") or "").strip().lower().startswith("other (please specify"):
            add("REG", loc, "no 'Other (Please Specify)' rows")
        cat = label2cat.get(r.get("Category"))
        if not cat:
            add("REG", loc, f"unknown Category {r.get('Category')!r}")
            continue
        if r.get("Cluster") != cat["cluster"]:
            add("REG", loc, f"Cluster {r.get('Cluster')!r} != {cat['cluster']!r}")
        if not blocks or blocks[-1] != cat["slug"]:
            blocks.append(cat["slug"])
        slug = W.wiki_slug(r.get("Wiki URL"))
        if not slug:
            add("REG", loc, f"Wiki URL {r.get('Wiki URL')!r} unparseable")
            continue
        by_slug[slug].append(i)
        pg = pages.get(slug)
        if not pg:
            add("REG", loc, f"no page wiki/vendors/{slug}.md")
            continue
        if pg["error"]:
            continue
        fm = pg["fm"]
        if not fm.get("listed"):
            add("REG", loc, f"{slug} has a row but listed is not true")
        if W.primary(fm) != cat["slug"]:
            add("REG", loc, f"row Category is `{cat['slug']}` but page primary is `{W.primary(fm)}` (CSV wins: re-map page)")
        if (r.get("Subcategory") or None) != fm.get("subcategory"):
            add("REG", loc, f"Subcategory {r.get('Subcategory')!r} != page {fm.get('subcategory')!r}")
        if str(fm.get("rating")) != (r.get("Rating (1-5)") or ""):
            add("RATING", loc, f"CSV rating {r.get('Rating (1-5)')!r} != page {fm.get('rating')!r} (run wiki-sync)")
    for c, n in Counter(blocks).items():
        if n > 1:
            add("REG", W.REGISTER, f"rows of `{c}` are not contiguous")
    for s, lines in by_slug.items():
        if len(lines) > 1:
            add("REG", W.REGISTER, f"{s} has {len(lines)} rows (lines {lines})")
    for s, pg in pages.items():
        if not pg["error"] and pg["fm"].get("listed") and s not in by_slug:
            add("REG", pg["path"], "listed: true but no vendors.csv row")


def lint_dups(pages):
    seen = defaultdict(set)
    for s, pg in pages.items():
        if pg["error"]:
            continue
        for n in [pg["fm"].get("name", "")] + list(pg["fm"].get("aka") or []):
            k = norm(n)
            if k:
                seen[k].add(s)
    for k, slugs in seen.items():
        if len(slugs) > 1:
            add("DUP", "wiki/vendors", f"name/aka `{k}` shared by {sorted(slugs)}")


def md_files():
    files = glob.glob(W.path("wiki", "**", "*.md"), recursive=True)
    files += [W.path(f) for f in ("index.md", "taxonomy.md", "out-of-scope.md", "log.md",
                                  "CLAUDE.md", "SCHEMA.md") if os.path.exists(W.path(f))]
    return files


SIBLINGS = re.compile(r"(?:^|/)(?:aisurvey|governance|governance_wiki)(?:/|$)")


def lint_links():
    for p in md_files():
        text = W.read(p)
        text_nocode = re.sub(r"```.*?```", "", text, flags=re.S)
        text_nocode = re.sub(r"`[^`\n]*`", "", text_nocode)
        for lk in re.findall(r"\[\[([^\]]+)\]\]", text_nocode):
            add("WIKILINK", p, f"[[{lk}]]: use a relative Markdown link")
        for txt, url in re.findall(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", text_nocode):
            u = url.split("#")[0]
            if not u or re.match(r"^[a-z]+:", u):
                if SIBLINGS.search(url) and "github.com" in url:
                    add("LINK", p, f"[{txt}]({url}) links a sibling wiki")
                continue
            t = os.path.normpath(os.path.join(os.path.dirname(p), u))
            if not (t == W.ROOT or t.startswith(W.ROOT + os.sep)) or SIBLINGS.search(os.path.relpath(t, W.ROOT)):
                add("LINK", p, f"[{txt}]({url}) leaves the repo")
            elif not os.path.exists(t):
                add("LINK", p, f"[{txt}]({url}) does not resolve")


def lint_taxmd():
    r = subprocess.run([sys.executable, W.path("scripts", "gen_taxonomy_md.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode:
        add("TAXMD", "taxonomy.md", "stale: run scripts/gen_taxonomy_md.py")


def lint_junk():
    try:
        r = subprocess.run(["git", "-C", W.ROOT, "ls-files"], capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return
    for f in r.stdout.splitlines():
        b = os.path.basename(f)
        if (b.startswith("#") and b.endswith("#")) or b.startswith(".#") or b.endswith("~"):
            add("JUNK", f, "editor autosave file tracked by git")


def main():
    today = dt.date.today()
    tax = W.load_taxonomy()
    pages = W.load_pages("vendors")
    lint_vendors(tax, pages, today)
    lint_categories(tax, pages)
    lint_register(tax, pages)
    lint_dups(pages)
    lint_links()
    lint_taxmd()
    lint_junk()
    errors = [f for f in findings if f[0] not in WARN]
    if "--summary" not in sys.argv:
        for code, p, msg in sorted(findings):
            print(f"[{code}] {p}: {msg}")
    counts = Counter(c for c, _, _ in findings)
    print(f"wiki-lint: {len(errors)} errors, {len(findings) - len(errors)} warnings"
          + (f" — {dict(sorted(counts.items()))}" if counts else ""))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

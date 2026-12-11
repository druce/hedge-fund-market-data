"""Shared helpers for the wiki scripts: paths, taxonomy, frontmatter, slugs, page loading.

Frontmatter is parsed and dumped with PyYAML. Every script imports from here so the rules
(slugging, frontmatter shape, register columns) live in one place.
"""
import csv
import glob
import io
import os
import re
import unicodedata

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTER = "vendors.csv"
REG_COLS = ["Cluster", "Category", "Subcategory", "Product", "Flag / Note",
            "Rating (1-5)", "Vendor URL", "Wiki URL"]
FM_RE = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.S)

# Required vendor-page frontmatter keys, in template order (SCHEMA.md §2.1).
VENDOR_KEYS = [
    "name", "slug", "kind", "aka", "website", "company", "parent_page", "categories",
    "subcategory", "listed", "status", "ownership_note", "verify_after", "founded", "hq",
    "funding", "hf_traction", "asset_classes", "data_types", "delivery", "history_depth",
    "latency", "point_in_time", "pricing_model", "free_tier", "redistribution", "ai_use_terms",
    "available_via", "direct", "rating", "rating_note", "rating_date", "seed_refs",
    "last_verified",
]
NULLABLE = {"company", "parent_page", "subcategory", "verify_after", "ownership_note"}
LIST_KEYS = {"aka", "categories", "asset_classes", "data_types", "delivery", "latency",
             "pricing_model", "available_via", "seed_refs"}
DATA_BUYER = ["asset_classes", "data_types", "delivery", "history_depth", "latency",
              "point_in_time", "pricing_model", "free_tier", "redistribution", "ai_use_terms",
              "direct"]
CATEGORY_KEYS = ["name", "slug", "cluster", "csv_label", "vendor_count", "last_verified"]
VENDOR_SECTIONS = ["What it is", "Data & coverage", "Delivery & access", "AI readiness",
                   "Traction", "Position", "Flags", "Sources"]
EXTRA_SECTION = {"parent": ("Products & bundle", "What it is"),
                 "aggregator": ("Datasets available", "What it is")}


def path(*p):
    return os.path.join(ROOT, *p)


def read(p):
    with open(p, newline="") as f:
        return f.read()


def load_taxonomy():
    with open(path("taxonomy.yaml")) as f:
        return yaml.safe_load(f)


def categories_by_slug(tax=None):
    tax = tax or load_taxonomy()
    return {c["slug"]: c for c in tax["categories"]}


def slugify(name):
    """Kebab-case slug: parentheticals stripped, apostrophes and '&' inside words dropped,
    runs of non-alphanumerics -> one hyphen. 'S&P Global' -> 'sp-global',
    "Moody's" -> 'moodys', 'Fiscal.ai' -> 'fiscal-ai'."""
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()  # Börse -> Borse
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.sub(r"(?<=\w)[&'’](?=\w)", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s.lower())
    return s.strip("-")


def split_fm(text):
    """Return (frontmatter dict, body). Raises ValueError on a missing or bad block."""
    m = FM_RE.match(text)
    if not m:
        raise ValueError("no frontmatter block")
    fm = yaml.safe_load(m.group(1))
    if not isinstance(fm, dict):
        raise ValueError("frontmatter is not a mapping")
    return fm, m.group(2)


class _Dumper(yaml.SafeDumper):
    pass


def _str_rep(dumper, s):
    return dumper.represent_scalar("tag:yaml.org,2002:str", s)


_Dumper.add_representer(str, _str_rep)


def dump_value(v):
    """One frontmatter value as inline YAML (flow lists, quoted where YAML needs it)."""
    if v is None:
        return "null"
    if isinstance(v, list):
        return "[" + ", ".join(dump_value(x) for x in v) + "]"
    if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return v  # bare ISO date (PyYAML reads it back as a date; lint accepts both)
    out = yaml.dump(v, Dumper=_Dumper, default_flow_style=True, width=10_000,
                    allow_unicode=True).strip()
    if out.endswith("\n..."):
        out = out[:-4].strip()
    if out.endswith("..."):
        out = out[:-3].strip()
    return out


def dump_fm(fm, order=None):
    keys = list(order or fm.keys()) + [k for k in fm if k not in (order or [])]
    lines = [f"{k}: {dump_value(fm[k])}" for k in keys if k in fm]
    return "---\n" + "\n".join(lines) + "\n---\n"


def load_pages(kind_dir="vendors"):
    """slug -> dict(fm, body, path, error). Pages whose frontmatter fails carry `error`."""
    pages = {}
    for p in sorted(glob.glob(path("wiki", kind_dir, "*.md"))):
        slug = os.path.basename(p)[:-3]
        text = read(p)
        try:
            fm, body = split_fm(text)
            pages[slug] = dict(fm=fm, body=body, path=p, text=text, error=None)
        except (ValueError, yaml.YAMLError) as e:
            pages[slug] = dict(fm={}, body=text, path=p, text=text, error=str(e))
    return pages


def primary(fm):
    cats = fm.get("categories") or []
    return cats[0] if cats else None


def section(body, heading):
    m = re.search(r"^##\s*" + re.escape(heading) + r"\s*\n(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    return m.group(1).strip() if m else ""


def read_register():
    p = path(REGISTER)
    if not os.path.exists(p):
        return []
    with open(p, newline="") as f:
        return list(csv.DictReader(f))


def register_text(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=REG_COLS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in REG_COLS})
    return buf.getvalue()


def wiki_slug(url):
    m = re.search(r"vendors/([a-z0-9-]+)\.md", url or "")
    return m.group(1) if m else None

"""Phase 2 tests: slugging, register build, wiki-sync round trip, label/aka rule, lint rules.

Sync and lint run as subprocesses against a throwaway copy of the repo skeleton in tmp_path
(the scripts locate the repo from their own path), so the real wiki is never touched.
"""
import csv
import os
import re
import shutil
import subprocess
import sys

import pytest
import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import wikilib as W  # noqa: E402

COPY = ["scripts", "taxonomy.yaml", "taxonomy.md", "index.md", "log.md", "out-of-scope.md",
        "CLAUDE.md", "SCHEMA.md"]


def vendor_page(slug, name, category, **over):
    fm = {
        "name": name, "slug": slug, "kind": "vendor", "aka": [], "website": f"https://{slug}.test/",
        "company": None, "parent_page": None, "categories": [category], "subcategory": None,
        "listed": True, "status": "independent", "ownership_note": None, "verify_after": None,
        "founded": "unverified", "hq": "unverified", "funding": "unverified",
        "hf_traction": "unverified", "asset_classes": ["unverified"], "data_types": ["unverified"],
        "delivery": ["unverified"], "history_depth": "unverified", "latency": ["unverified"],
        "point_in_time": "unverified", "pricing_model": ["unverified"], "free_tier": "unverified",
        "redistribution": "unverified", "ai_use_terms": "unverified", "available_via": [],
        "direct": "unverified", "rating": 3, "rating_note": "Test vendor.",
        "rating_date": __import__("datetime").date.today().isoformat(),
        "seed_refs": ["survey-market-data.csv"],
        "last_verified": __import__("datetime").date.today().isoformat(),
    }
    fm.update(over)
    body = "".join(f"## {h}\n\n{'A test data vendor for tests. Second sentence.' if h == 'What it is' else 'Unverified.'}\n\n"
                   for h in W.VENDOR_SECTIONS)
    return W.dump_fm(fm, W.VENDOR_KEYS) + "\n" + body


def category_page(c):
    fm = {"name": c["name"], "slug": c["slug"], "cluster": c["cluster"], "csv_label": c["csv_label"],
          "vendor_count": 0, "last_verified": "2026-12-11"}
    return (W.dump_fm(fm, W.CATEGORY_KEYS) + "\n## Definition\n\nUnverified.\n\n## Landscape\n\n"
            "| Vendor | One-liner | Status | Direct? | Via | Rating |\n|---|---|---|---|---|---|\n\n"
            "## Aggregator vs direct\n\nUnverified.\n\n## Flags\n\nNone.\n")


@pytest.fixture
def repo(tmp_path):
    for f in COPY:
        src = os.path.join(REPO, f)
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, tmp_path / f)
    shutil.rmtree(tmp_path / "scripts" / "__pycache__", ignore_errors=True)
    (tmp_path / "wiki" / "vendors").mkdir(parents=True)
    (tmp_path / "wiki" / "categories").mkdir(parents=True)
    (tmp_path / "raw" / "sources").mkdir(parents=True)
    (tmp_path / "wiki" / "comparisons").mkdir(parents=True)
    for f in ["overview.md"] + ["comparisons/" + os.path.basename(c)
                                for c in os.listdir(os.path.join(REPO, "wiki", "comparisons"))]:
        (tmp_path / "wiki" / f).write_text("stub\n")      # index.md links these
    for src in re.findall(r"\]\((raw/sources/[^)]+)\)", open(tmp_path / "out-of-scope.md").read()):
        (tmp_path / src).write_text("stub\n")              # out-of-scope.md cites these
    tax = yaml.safe_load(open(tmp_path / "taxonomy.yaml"))
    for c in tax["categories"]:
        (tmp_path / "wiki" / "categories" / f"{c['slug']}.md").write_text(category_page(c))
    (tmp_path / "wiki" / "vendors" / "acme-data.md").write_text(
        vendor_page("acme-data", "Acme Data", "developer-apis", aka=["Acme Data API (legacy)"]))
    (tmp_path / "wiki" / "vendors" / "beta-feed.md").write_text(
        vendor_page("beta-feed", "Beta Feed", "developer-apis", rating=4))
    with open(tmp_path / "vendors.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=W.REG_COLS, lineterminator="\n")
        w.writeheader()
        w.writerow({"Cluster": "wrong", "Category": "Developer Market-Data APIs", "Subcategory": "",
                    "Product": "Acme Data API (legacy)", "Flag / Note": "", "Rating (1-5)": "",
                    "Vendor URL": "", "Wiki URL": "wiki/vendors/acme-data.md"})
        w.writerow({"Cluster": "", "Category": "Developer Market-Data APIs", "Subcategory": "",
                    "Product": "Something Else Entirely", "Flag / Note": "Public (NYSE: X)",
                    "Rating (1-5)": "", "Vendor URL": "", "Wiki URL": "wiki/vendors/beta-feed.md"})
    return tmp_path


def run(repo, script, *args):
    return subprocess.run([sys.executable, str(repo / "scripts" / script), *args],
                          capture_output=True, text=True)


def rows(repo):
    with open(repo / "vendors.csv", newline="") as f:
        return {W.wiki_slug(r["Wiki URL"]): r for r in csv.DictReader(f)}


# ---- slugging & frontmatter ------------------------------------------------------------------

@pytest.mark.parametrize("name,slug", [
    ("Fiscal.ai", "fiscal-ai"), ("S&P Global", "sp-global"), ("Moody's Orbis", "moodys-orbis"),
    ("FactSet Portfolio Analytics & Risk", "factset-portfolio-analytics-risk"),
    ("BMLL (full order-book history)", "bmll"), ("proSapient", "prosapient"),
    ("MarketAxess CP+", "marketaxess-cp"), ("Deutsche Börse", "deutsche-borse"), ("2iQ Research", "2iq-research"),
])
def test_slugify(name, slug):
    assert W.slugify(name) == slug


def test_vocab_yes_no_round_trip_as_strings():
    fm = {"point_in_time": "yes", "direct": "true", "rating_note": "a: b # c", "x": None, "n": "no"}
    back, _ = W.split_fm(W.dump_fm(fm))
    assert back == fm


# ---- register build (the real seed) ----------------------------------------------------------

def test_slug_table_is_unique_and_covers_the_seed():
    with open(os.path.join(REPO, "docs", "slug-table.csv"), newline="") as f:
        table = list(csv.DictReader(f))
    with open(os.path.join(REPO, "raw", "seeds", "survey-market-data.csv"), newline="") as f:
        seed = list(csv.DictReader(f))
    assert len(seed) == 242 and len(table) >= 242          # + curator additions after the seed
    assert len({t["slug"] for t in table}) == len(table)
    assert {r["Product (answer option)"].strip() for r in seed} <= {t["label"] for t in table}


def test_real_register_header_and_endings():
    raw = open(os.path.join(REPO, "vendors.csv"), newline="").read()
    assert "\r" not in raw
    assert raw.splitlines()[0] == ",".join(W.REG_COLS)
    assert "Other (Please Specify)" not in raw


# ---- wiki-sync -------------------------------------------------------------------------------

def test_sync_round_trip_is_clean_twice(repo):
    assert run(repo, "wiki-sync.py").returncode == 0
    for _ in range(2):
        r = run(repo, "wiki-sync.py", "--check")
        assert r.returncode == 0, r.stdout


def test_sync_writes_lf_and_recomputes_cluster_and_rating(repo):
    run(repo, "wiki-sync.py")
    assert "\r" not in open(repo / "vendors.csv", newline="").read()
    r = rows(repo)
    assert r["acme-data"]["Cluster"] == "prices-trading"
    assert r["beta-feed"]["Rating (1-5)"] == "4"
    # rating desc within the category: beta-feed (4) before acme-data (3)
    assert list(r) == ["beta-feed", "acme-data"]


def test_label_aka_rule(repo):
    run(repo, "wiki-sync.py")
    r = rows(repo)
    assert r["acme-data"]["Product"] == "Acme Data API (legacy)"   # label is an aka: kept
    assert r["beta-feed"]["Product"] == "Beta Feed"                  # unrelated label: overwritten
    assert r["beta-feed"]["Flag / Note"] == "Public (NYSE: X)"      # curated note kept


def test_label_containing_name_is_kept(repo):
    p = repo / "vendors.csv"
    p.write_text(p.read_text().replace("Something Else Entirely", "Beta Feed (incl. options)"))
    run(repo, "wiki-sync.py")
    assert rows(repo)["beta-feed"]["Product"] == "Beta Feed (incl. options)"


def test_landscape_and_count(repo):
    run(repo, "wiki-sync.py")
    text = (repo / "wiki" / "categories" / "developer-apis.md").read_text()
    assert "vendor_count: 2" in text
    assert "### Unassigned" in text
    assert "| [Beta Feed](../vendors/beta-feed.md) | A test data vendor for tests |" in text


# ---- wiki-lint -------------------------------------------------------------------------------

def test_lint_clean_after_sync(repo):
    run(repo, "wiki-sync.py")
    r = run(repo, "wiki-lint.py")
    assert r.returncode == 0, r.stdout


def test_lint_catches_unquoted_vocab_boolean(repo):
    p = repo / "wiki" / "vendors" / "acme-data.md"
    p.write_text(p.read_text().replace('point_in_time: unverified', "point_in_time: yes"))
    run(repo, "wiki-sync.py")
    r = run(repo, "wiki-lint.py")
    assert r.returncode == 1 and "[VOCAB]" in r.stdout and "point_in_time" in r.stdout


def test_lint_rejects_links_out_of_the_repo_and_wikilinks(repo):
    p = repo / "wiki" / "vendors" / "acme-data.md"
    p.write_text(p.read_text() + "\nSee [peer](../../../aisurvey/wiki/vendors/x.md) and [[beta-feed]].\n")
    run(repo, "wiki-sync.py")
    out = run(repo, "wiki-lint.py").stdout
    assert "[LINK]" in out and "leaves the repo" in out
    assert "[WIKILINK]" in out


def test_lint_register_mismatch(repo):
    run(repo, "wiki-sync.py")
    p = repo / "wiki" / "vendors" / "acme-data.md"
    p.write_text(p.read_text().replace("categories: [developer-apis]", "categories: [weather]"))
    out = run(repo, "wiki-lint.py").stdout
    assert "[REG]" in out and "re-map page" in out


def test_lint_pending_needs_verify_after(repo):
    p = repo / "wiki" / "vendors" / "acme-data.md"
    p.write_text(p.read_text().replace("status: independent", "status: acquired-pending"))
    run(repo, "wiki-sync.py")
    assert "[PENDING]" in run(repo, "wiki-lint.py").stdout

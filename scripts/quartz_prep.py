#!/usr/bin/env python3
"""Prepare a COPY of the wiki for the Quartz build (run by .github/workflows/deploy-quartz.yml).

Never run this on the repo itself: it rewrites files in place under the directory given.

- Pages with YAML frontmatter and a `name:` get `title: <name>` (Quartz shows `title`).
- Files without frontmatter that start with `# H1` (index.md, log.md, taxonomy.md, …) get
  `title: <H1>` frontmatter and lose the H1, since the layout renders ArticleTitle.
- Cached sources (raw/…) without either get the file stem as title.

Usage: python3 scripts/quartz_prep.py <content-dir>
"""
import json
import os
import re
import sys

import yaml

FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def title_line(title):
    return "title: " + json.dumps(str(title), ensure_ascii=False) + "\n"


def prep(path, root):
    text = open(path, encoding="utf-8").read()
    m = FM_RE.match(text)
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            fm = {}
        if "title" in fm:
            return False
        title = fm.get("name") or os.path.splitext(os.path.basename(path))[0]
        new = "---\n" + title_line(title) + m.group(1) + "\n---\n" + text[m.end():]
    else:
        h1 = re.match(r"\A\s*# (.+)\n", text)
        if h1:
            title, body = h1.group(1).strip(), text[h1.end():]
        else:
            title, body = os.path.splitext(os.path.basename(path))[0], text
        new = "---\n" + title_line(title) + "---\n" + body
    open(path, "w", encoding="utf-8").write(new)
    return True


def main():
    root = sys.argv[1]
    n = 0
    for d, _, files in os.walk(root):
        for f in files:
            if f.endswith(".md"):
                n += prep(os.path.join(d, f), root)
    print(f"quartz_prep: titled {n} files under {root}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Keep skill-guide link text equal to the target page's own frontmatter title.

Rule: in the skills catalog index and the marketplace batch pages, a link to
/hermes/skills/catalog/<slug> must use exactly the title declared in that
page's frontmatter. Generic suffixes ("<Name> - Setup Guide") and doubled
suffixes ("... Suite Setup - Setup Guide") are drift from older sweeps.

Usage:
  python3 scripts/uniform_guide_link_titles.py           # rewrite in place
  python3 scripts/uniform_guide_link_titles.py --check    # exit 1 on drift
"""

import argparse
import glob
import re
import sys

ROOT = "hermes/skills"
LINK_RE = re.compile(r"^- \[(.+?)\]\((/hermes/skills/catalog/[a-z0-9\-]+)\)", re.M)
TITLE_RE = re.compile(r"^title:\s*(.+?)\s*$", re.M)


def source_candidates(url_path):
    slug = url_path.rsplit("/", 1)[-1]
    base = f"hermes/skills/catalog/{slug}"
    return [f"{base}.md", f"{base}/index.md"]


def frontmatter_title(path):
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return None
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    head = text[: end if end != -1 else len(text)]
    m = TITLE_RE.search(head)
    if not m:
        return None
    value = m.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].strip()
    return value or None


def files():
    return [f"{ROOT}/catalog/index.md"] + sorted(glob.glob(f"{ROOT}/marketplace/*/index.md"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    drift = 0
    changed_files = 0
    for path in files():
        try:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        except OSError:
            continue

        def repl(m):
            nonlocal drift
            label, target = m.group(1), m.group(2)
            for cand in source_candidates(target):
                title = frontmatter_title(cand)
                if title:
                    break
            else:
                return m.group(0)
            if label == title:
                return m.group(0)
            drift += 1
            if args.check:
                print(f"DRIFT {path}: {label!r} -> {title!r}")
            return f"- [{title}]({target})"

        new = LINK_RE.sub(repl, text)
        if new != text:
            changed_files += 1
            if not args.check:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(new)
                print(f"FIXED {path}")

    if args.check:
        print(f"drift={drift} files={changed_files}")
        return 1 if drift else 0
    print(f"aligned={drift} files={changed_files}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

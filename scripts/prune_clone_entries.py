#!/usr/bin/env python3
"""Prune stock-description clones out of the published ecosystem directory.

Why
---
The discovery intake approved low-star copies of big repos that simply copied the
original's description verbatim (DEF-20261213-DRAIN-ZERO-STAR-COPIES: 42 cleaned
by hand, zero-star copies of NousResearch/hermes-agent on the stock line
"The agent that grows with you" kept arriving). The classify() gate in the
profile's ecosystem_drain.py now rejects new ones; this is the page-prune path
for the ones already approved and already published.

Rule (identical to the drain gate):
  an approved repo copies another approved repo when its description, normalised
  (lowercase, whitespace collapsed, trailing punctuation dropped), is byte-equal
  to the owner's and its stars are below max(5, 1% of the owner's stars), where
  the owner is the highest-star approved repo holding that description and has
  at least 100 stars.

The owner is kept; every copy is removed from approved_repos.json, recorded in
rejected_repos.json (rejection_class "fork_noise"), marked rejected in
pending_review.json, and its block is removed from hermes/ecosystem/index.md.
Counts are NOT touched here: run scripts/reconcile_ecosystem_counts.py and
scripts/generate_llms_txt.py afterwards.

Usage:
    python3 scripts/prune_clone_entries.py [repo_root] [--check] [--apply]
Default is --check (reports, changes nothing).
"""
import json
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone

INDEX = "hermes/ecosystem/index.md"
APPROVED = "hermes/data/approved_repos.json"
PENDING = "hermes/data/pending_review.json"
REJECTED = "hermes/data/rejected_repos.json"

OWNER_MIN_STARS = 100
STAR_RATIO = 0.01
STAR_FLOOR = 5

HEAD = re.compile(r"^###\s+(.+?)\s*$")
RULE = re.compile(r"^---\s*$")


def az_today():
    return datetime.now(timezone(timedelta(hours=-7))).strftime("%Y-%m-%d")


def norm_desc(d):
    return re.sub(r"\s+", " ", (d or "").strip().lower()).rstrip(".! ")


def build_index(approved):
    idx = {}
    for x in approved:
        d = norm_desc(x.get("description"))
        st = x.get("stars") or 0
        if not d or st < OWNER_MIN_STARS:
            continue
        cur = idx.get(d)
        if cur is None or st > cur["stars"]:
            idx[d] = {"name": x.get("name") or "", "stars": st}
    return idx


def clones(approved):
    idx = build_index(approved)
    out = []
    for x in approved:
        d = norm_desc(x.get("description"))
        owner = idx.get(d)
        if not owner:
            continue
        if owner["name"].lower() == (x.get("name") or "").lower():
            continue
        st = x.get("stars") or 0
        if st < max(STAR_FLOOR, owner["stars"] * STAR_RATIO):
            out.append((x, owner))
    return out


def blocks(lines):
    """Yield (name, start, end_exclusive) for each '### name' entry block."""
    starts = [(i, HEAD.match(l).group(1)) for i, l in enumerate(lines) if HEAD.match(l)]
    for k, (start, name) in enumerate(starts):
        limit = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
        end = limit
        for j in range(start + 1, limit):
            if lines[j].startswith("## "):
                end = j
                break
        j = end - 1
        while j > start and not lines[j].strip():
            j -= 1
        if j > start and RULE.match(lines[j]):
            end = min(end, j + 1)
            if end < len(lines) and not lines[end].strip():
                end += 1
        yield name, start, end


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--apply" not in sys.argv
    root = args[0] if args else os.path.expanduser("~/workspace/corpusiq-docs")

    approved_path = os.path.join(root, APPROVED)
    pending_path = os.path.join(root, PENDING)
    rejected_path = os.path.join(root, REJECTED)
    index_path = os.path.join(root, INDEX)

    approved = json.load(open(approved_path, encoding="utf-8"))
    pending = json.load(open(pending_path, encoding="utf-8"))
    rejected = json.load(open(rejected_path, encoding="utf-8")) if os.path.exists(rejected_path) else []
    text = open(index_path, encoding="utf-8").read()
    lines = text.split("\n")

    found = clones(approved)
    if not found:
        print("OK: no clone entries in approved_repos.json")
        return 0
    clone_names = {x.get("name", "").lower() for x, _ in found}
    page_hits = {}
    for name, start, end in blocks(lines):
        if name.strip().lower() in clone_names:
            page_hits[name.strip().lower()] = (name.strip(), start, end)

    print("clone entries in approved_repos.json: %d" % len(found))
    for x, owner in found:
        on_page = "PAGE" if x.get("name", "").lower() in page_hits else "    "
        print("  %s %-46s %4d stars  <- %s (%d)" % (
            on_page, x.get("name"), x.get("stars") or 0, owner["name"], owner["stars"]))
    print("page blocks to remove: %d" % len(page_hits))

    if check:
        return 1

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_dir = os.path.expanduser(
        "~/.hermes/profiles/corpusiq/cache/scratch/clone_prune_backup_" + stamp)
    os.makedirs(backup_dir, exist_ok=True)
    for p in (approved_path, pending_path, rejected_path, index_path):
        if os.path.exists(p):
            shutil.copy2(p, os.path.join(backup_dir, os.path.basename(p)))
    print("backup: " + backup_dir)

    today = az_today()
    rej_names = {r.get("name", "").lower() for r in rejected}
    new_rejected = 0
    owner_by_name = {x.get("name", "").lower(): owner for x, owner in found}
    for row in rejected:
        pass  # layout untouched for existing rows

    keep_approved = []
    removed = []
    for x in approved:
        if x.get("name", "").lower() in clone_names:
            removed.append(x)
        else:
            keep_approved.append(x)

    for x in removed:
        owner = owner_by_name[x.get("name", "").lower()]
        key = x.get("name", "").lower()
        if key not in rej_names:
            row = dict(x)
            row.update({
                "status": "rejected",
                "rejected_at": today,
                "rejection_reason": (
                    "stock description copy of %s: %d stars vs %d"
                    % (owner["name"], x.get("stars") or 0, owner["stars"])),
                "rejection_class": "fork_noise",
            })
            rejected.append(row)
            rej_names.add(key)
            new_rejected += 1

    pending_marked = 0
    for p in pending:
        if p.get("name", "").lower() in clone_names and p.get("status") != "rejected":
            p["status"] = "rejected"
            pending_marked += 1

    # remove page blocks bottom-up so earlier offsets stay valid
    drop = sorted(page_hits.values(), key=lambda t: -t[1])
    for _name, start, end in drop:
        del lines[start:end]

    with open(approved_path, "w", encoding="utf-8") as fh:
        json.dump(keep_approved, fh, indent=2)
        fh.write("\n")
    with open(pending_path, "w", encoding="utf-8") as fh:
        json.dump(pending, fh, indent=2)
        fh.write("\n")
    with open(rejected_path, "w", encoding="utf-8") as fh:
        json.dump(rejected, fh, indent=1)
        fh.write("\n")
    open(index_path, "w", encoding="utf-8").write("\n".join(lines))

    print("removed from approved: %d | new rejected rows: %d | pending marked rejected: %d | page blocks removed: %d"
          % (len(removed), new_rejected, pending_marked, len(drop)))
    print("NEXT: python3 scripts/reconcile_ecosystem_counts.py && python3 scripts/generate_llms_txt.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())

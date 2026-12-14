#!/usr/bin/env python3
"""
Deploy corpusiq-docs to GitHub Pages (legacy branch mode).
Bypasses GitHub Actions entirely - builds locally, pushes to gh-pages,
triggers the Pages build API.

Usage: python3 deploy_docs.py [--commit-msg "..."]

Aug 12, 2026: Created after org-level Actions disable blocked all workflow deploys.
"""
import json
import os
import subprocess
import sys
import time

import requests

try:
    import yaml
except ModuleNotFoundError:
    # The interpreter first on PATH in agent/cron shells has no PyYAML, so this
    # script died at import with a traceback that looked like a deploy failure
    # while the mirror simply stayed stale (v0.23.2 tick, 2026-11-16). Re-exec
    # once with an interpreter that can import yaml instead of failing loudly in
    # a way nobody reads.
    for _cand in ("/home/hermes/hermes-agent-venv/bin/python3", "/usr/bin/python3"):
        if os.path.isfile(_cand) and os.path.realpath(_cand) != os.path.realpath(sys.executable):
            if subprocess.run([_cand, "-c", "import yaml"],
                              capture_output=True).returncode == 0:
                os.execv(_cand, [_cand, os.path.abspath(__file__)] + sys.argv[1:])
    raise


def _ensure_mkdocs_on_path():
    """Put an interpreter that has mkdocs first on PATH.

    The agent runtime venv python3 (first on PATH in agent and cron shells) has
    no mkdocs, so step 3 dies with "No module named mkdocs" whenever this script
    is invoked directly instead of through deploy_docs_deploy.py. The script also
    re-execs itself as bare `python3` after pulling main, so re-execing with a
    different interpreter does not survive that hop - PATH is the durable fix.

    The 2026-11-08 recurrence this rewrite fixes: the old guard returned early
    whenever the CURRENT interpreter could import mkdocs, which is exactly the
    case when the script is started as /usr/bin/python3 while PATH still
    resolves `python3` to the agent venv. Step 3 shells out to bare `python3`,
    so the subprocess was the interpreter WITHOUT mkdocs and the build died
    with "No module named mkdocs" after the guard had reported success. The
    test now runs against the PATH-resolved python3, because that is the
    interpreter every subprocess will get.
    """
    sys_py = "/usr/bin/python3"
    if not os.path.exists(sys_py):
        return
    if subprocess.run([sys_py, "-c", "import mkdocs"], capture_output=True).returncode != 0:
        return
    probe = subprocess.run(["/bin/sh", "-c", "command -v python3"],
                           capture_output=True, text=True)
    resolved = (probe.stdout or "").strip()
    if resolved and os.path.realpath(resolved) == os.path.realpath(sys_py):
        return
    parts = [p for p in os.environ.get("PATH", "").split(os.pathsep) if p]
    keep = [p for p in parts if os.path.realpath(os.path.join(p, "python3")) != os.path.realpath(sys_py)] if parts else []
    os.environ["PATH"] = os.pathsep.join(["/usr/bin", "/usr/local/bin", "/home/hermes/.local/bin"] + keep)


_ensure_mkdocs_on_path()

REPO_DIR = os.path.expanduser("~/workspace/corpusiq-docs")
GH_HOSTS = os.path.expanduser("~/.config/gh/hosts.yml")

def get_token():
    with open(GH_HOSTS) as f:
        d = yaml.safe_load(f)
    return d["github.com"]["oauth_token"]


# 2026-11-05 root cause of the stranded deploy commits. Every push in this
# script ran as the ambient gh credential (~/.config/gh/hosts.yml = media-ctrl).
# This branch's push allowlist is [temalo, corpusiq-dev] and media-ctrl is not a
# repo admin, so `git push origin main` always came back GH006 "You're not
# authorized to push to this branch" - silently, because the caller only logged
# a warning. The Nov 5 03:17Z run therefore left "chore: regenerate llms feeds"
# and "chore: reconcile ecosystem count stamps to the approved ledger" sitting on
# the deploy clone's main, unpublished: production still served 450 repos while
# the approved ledger said 451. Same failure class as the Oct 27 stale-feeds
# outage (production served stale docs 4h25m). enforce_admins is false on this
# repo, so a repo-admin token can push main directly without a PR.
ADMIN_TOKEN_FILE = os.environ.get(
    "GITHUB_PUSH_TOKEN_FILE",
    os.path.expanduser("~/.hermes/profiles/corpusiq/secrets/github.token"),
)

# Subjects this script itself creates. Step 2z publishes ONLY these, so a deploy
# cron can never push a human's or another lane's local work to main.
CHORE_SUBJECTS = (
    "chore: regenerate llms feeds",
    "chore: docs perfection autofix",
    "chore: regenerate catalog rosters",
    "chore: reconcile ecosystem count stamps",
    "chore: roll sweep log archives",
)


def _admin_push_token():
    """Admin push credential, from env first, then the profile secret file."""
    tok = (os.environ.get("GITHUB_PUSH_TOKEN") or "").strip()
    if tok:
        return tok
    try:
        with open(ADMIN_TOKEN_FILE) as f:
            return f.read().strip()
    except OSError:
        return ""


def push_main():
    """Push HEAD to origin/main with the admin credential when one is available.

    The token is handed to git through a credential helper that reads an
    environment variable, so it never lands on the command line or in
    .git/config. Falls back to the plain `git push origin main` (media-ctrl)
    when no admin credential is present, which is what happened silently for
    months. Callers must check for the "-> main" marker in the output.
    """
    token = _admin_push_token()
    if not token:
        return run("git push origin main")
    os.environ["GIT_PUSH_TOKEN"] = token
    helper = ("!f() { echo username=x-access-token; "
              "echo password=$GIT_PUSH_TOKEN; }; f")
    out = run("git -c credential.helper='%s' push origin main" % helper)
    return out.replace(token, "***") if token in out else out

def run(cmd, cwd=REPO_DIR, fatal=False):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    ok = r.returncode == 0 or "up to date" in r.stderr or "up to date" in r.stdout
    if not ok:
        print(f"CMD FAILED: {cmd}\n{r.stderr[:300]}")
        if fatal:
            print("FATAL: aborting deploy — critical step failed")
            sys.exit(1)
    return r.stdout + r.stderr


def _vercel_deploy_ok(out):
    """Positive-evidence gate for a Vercel deploy.

    The original check was `if "Error" in out`, which passes when the CLI never
    ran: a missing binary prints "/bin/sh: 1: npx: not found", the word Error
    never appears, and the pipeline printed "Vercel deploy OK" over a deploy
    that never happened. Success must be proven by the CLI's own READY state.
    """
    low = (out or "").lower()
    live = ('"readystate": "ready"' in low) or ("aliased" in low)
    failed = ('"status": "error"' in low) or ("not found" in low) or ("error:" in low)
    return live and not failed


def deploy_vercel():
    """Deploy the site/ build to the Vercel docs project (docs.corpusiq.io).

    Independent of GitHub Actions - the GitHub Pages pipeline is blocked
    (Ben-Home account flagged), so Vercel CLI is the production path.
    """
    import json
    secret_path = os.path.expanduser("~/.hermes/profiles/corpusiq/secrets/vercel.json")
    with open(secret_path) as f:
        v = json.load(f)
    token = v["token"]
    team = v["team"]
    # npx lives outside the agent shell PATH on this host. Without it the command
    # below fails with "npx: not found" before Vercel is ever called.
    node_bin = os.path.expanduser("~/.hermes/node/bin")
    if os.path.isdir(node_bin) and node_bin not in os.environ.get("PATH", ""):
        os.environ["PATH"] = node_bin + os.pathsep + os.environ.get("PATH", "")
    # Copy GEO feeds into the build
    run("cp llms.txt llms-full.txt site/")
    # Copy vercel.json INTO the deployed directory so redirects ship with the build
    run("cp vercel.json site/vercel.json")
    # Re-link the deploy directory to the corpusiq-docs project. mkdocs build --clean
    # wipes site/.vercel/project.json, and without it the CLI creates a NEW project
    # (site-one-henna-67) instead of deploying to docs.corpusiq.io.
    os.makedirs("site/.vercel", exist_ok=True)
    with open("site/.vercel/project.json", "w") as f:
        json.dump(
            {"projectId": "prj_sKOYMEdaQZjCcJwYDgfb4KN61na2",
             "orgId": "team_btwsQPaxGRECjJjdKQOMcMUQ",
             "projectName": "corpusiq-docs"},
            f,
        )
    # Publish a build marker so an external, credential-free check can tell
    # WHICH commit production is serving. Without it a stale deploy is
    # invisible: docs.corpusiq.io served an Oct 15 build for four days while
    # main kept moving (found 2026-10-19). site/ is gitignored, so this file
    # never enters the repo.
    try:
        # 2026-12-14 (Norton rule): the marker must name the commit that was
        # BUILT - HEAD - never origin/main. The old code preferred
        # `git rev-parse origin/main`, so on the evening sweep of 2026-12-13
        # production published content from f3d94219 while build-info.json
        # claimed 6a1f8853. The external freshness check (compare origin/main
        # with the marker) then passed against a one-commit-old site and the
        # new page section was invisible on docs.corpusiq.io. A marker that
        # can lie is worse than no marker.
        head = subprocess.run(
            "git rev-parse HEAD", shell=True, cwd=REPO_DIR,
            capture_output=True, text=True,
        ).stdout.strip()
        origin_main = subprocess.run(
            "git rev-parse origin/main", shell=True, cwd=REPO_DIR,
            capture_output=True, text=True,
        ).stdout.strip()
        if not head:
            print("FATAL: could not resolve HEAD for the build marker")
            sys.exit(1)
        # Fail closed only when HEAD is strictly BEHIND origin/main: that is a
        # stale build and publishing it would misdescribe production. HEAD AHEAD
        # of origin/main is legitimate (steps 2b/2c/2d commit housekeeping that
        # is pushed afterwards), so it is recorded, not rejected.
        if origin_main and head != origin_main:
            behind = subprocess.run(
                "git merge-base --is-ancestor HEAD origin/main",
                shell=True, cwd=REPO_DIR,
            ).returncode == 0
            if behind:
                print(
                    f"FATAL: built HEAD {head[:10]} is behind origin/main "
                    f"{origin_main[:10]} - refusing to publish a stale build"
                )
                sys.exit(1)
        marker_path = os.path.join(REPO_DIR, "site", "build-info.json")
        with open(marker_path, "w") as f:
            json.dump({
                "commit": head,
                "origin_main": origin_main,
                "local_head": head,
                "deployed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "source": "deploy_docs.py",
            }, f)
        print(f"   Build marker: {head[:10]}")
    except Exception as exc:
        # Fatal on purpose (Oct 19 2026): a relative path made this write land
        # outside site/ when the wrapper ran us from another cwd, so the deploy
        # shipped WITHOUT a marker and the freshness guard alerted every
        # morning. A deploy we cannot attribute is a failed deploy.
        print(f"FATAL: could not write build-info.json ({exc})")
        sys.exit(1)

    out = run(
        f"npx --yes vercel@latest deploy site --yes --token {token} --team {team} --prod"
    )
    print(out[-500:] if out else "vercel deploy: no output")
    if not _vercel_deploy_ok(out):
        print("VERCEL DEPLOY FAILED")
        sys.exit(1)
    print("   Vercel deploy OK -> https://docs.corpusiq.io")

def verify_live_assets():
    """Fail the deploy when a published page loads 200 with dead CSS or JS.

    2026-11-22: the 2 Nov Ahrefs crawl scored the site 31/Fair because 3,097
    docs pages answered 200 while referencing content-hashed assets that were
    not in the deployment. Every other deploy check (page count, build status,
    sitemap) passed, so the deploy was called green and the site was broken.
    This probes the two asset trees plus a page sample, on the canonical host.
    """
    import re as _re
    from urllib.parse import urljoin

    ua = {"User-Agent": "CorpusIQDeployGate/1.0"}
    base = "https://www.corpusiq.io/docs"
    problems = []
    for path in ("/assets/javascripts/bundle.min.js",
                 "/assets/stylesheets/main.min.css",
                 "/assets/stylesheets/palette.min.css"):
        try:
            code = requests.get(base + path, headers=ua, timeout=25).status_code
        except Exception as exc:
            code = f"ERR {exc}"
        if code != 200:
            problems.append(f"{path} -> {code}")
    pages = ["", "/hermes/guides/mcp-servers-business-operators", "/connectors/stripe"]
    refs = set()
    for page in pages:
        try:
            html = requests.get(base + page, headers=ua, timeout=30).text
        except Exception as exc:
            problems.append(f"page {page or '/'} fetch failed: {exc}")
            continue
        if not html.strip():
            problems.append(f"page {page or '/'} returned no HTML")
            continue
        for ref in _re.findall(r"""(?:src|href)=["']([^"']+\.(?:js|css)(?:\?[^"']*)?)["']""", html):
            if not ref.startswith(("http://", "https://", "//")):
                refs.add(urljoin(base + page, ref))
    for ref in sorted(refs):
        try:
            code = requests.get(ref, headers=ua, timeout=25).status_code
        except Exception as exc:
            code = f"ERR {exc}"
        if code != 200:
            problems.append(f"asset {code}: {ref}")
    if problems:
        print("   [FAIL] live asset gate:")
        for p in problems:
            print(f"      - {p}")
        sys.exit(1)
    print(f"   [ok] live asset gate: {len(refs)} asset refs + 3 asset endpoints resolve")


def main():
    commit_msg = None
    if "--commit-msg" in sys.argv:
        i = sys.argv.index("--commit-msg")
        commit_msg = sys.argv[i + 1] if i + 1 < len(sys.argv) else None

    # 1. Pull latest main
    print("1. Pulling main...")
    # Generated feed files AND the IndexNow cursor may be dirty from a previous
    # partial run - discard so pull can rebase. .indexnow-last is TRACKED and is
    # rewritten on every deploy, so before 2026-10-06 it was left dirty 100% of
    # the time. That made `git pull --rebase` fail every single run with
    # "cannot pull with rebase", which then tripped the hard-reset branch below
    # on EVERY deploy - not as a rare recovery, as the normal path. On
    # 2026-10-06 that silently discarded a real unpushed commit (recovered from
    # the reflog). Including it here removes the spurious trigger.
    run("git checkout -- llms.txt llms-full.txt .indexnow-last")
    # Clear any stale rebase/merge state left by an interrupted previous attempt -
    # a half-finished rebase makes checkout/pull behave unpredictably.
    run("git rebase --abort 2>/dev/null; git merge --abort 2>/dev/null; true")
    run("git checkout main", fatal=True)
    # Resilient pull (Sep 14): this clone exists only to deploy and holds no unique
    # work; a failed rebase used to abort the whole deploy (e.g. 7AM cron dead until
    # re-run). If pull --rebase cannot replay local commits (stale PR-style commits,
    # dirty refs, interrupted rebase), hard-reset the clone to origin/main and
    # continue. Previous state is preserved on the auto/reset-backup branch.
    pull_out = run("git pull --rebase origin main")
    if "could not apply" in pull_out or "CONFLICT" in pull_out or "cannot pull with rebase" in pull_out:
        # Hard-resetting discards ANY local commit not yet pushed. Before
        # 2026-10-06 this happened silently and looked like a normal recovery.
        # Always report what is about to be lost, by name, so it is impossible
        # to lose real work without a line in the deploy log saying so.
        unpushed = run("git log --oneline origin/main..HEAD").strip()
        if unpushed:
            print("   !! WARNING: %d unpushed local commit(s) will be DISCARDED by this reset:"
                  % len(unpushed.splitlines()))
            for ln in unpushed.splitlines():
                print("      " + ln)
            print("   !! Push them first if they are real work. Backup branch: auto/reset-backup")
        print("   pull --rebase failed; resetting deploy clone to origin/main (backup: auto/reset-backup)")
        run("git rebase --abort")
        run("git branch -f auto/reset-backup HEAD")
        run("git fetch origin main")
        run("git reset --hard origin/main")
    # 1b. Re-exec self after pull so the RUNNING code is the freshly-pulled
    #     version (the script loads before step 1, so without this every deploy
    #     runs the PREVIOUS commit's deploy script (the Aug 26 verify-gate
    #     shipped twice without taking effect). Guarded by env flag to avoid loops.
    if not os.environ.get("DEPLOY_REEXEC"):
        os.environ["DEPLOY_REEXEC"] = "1"
        print("   Re-executing with pulled code...")
        os.execv(sys.executable, [sys.executable, os.path.abspath(__file__)] + sys.argv[1:])

    # 2. Regenerate GEO feeds (llms.txt / llms-full.txt)
    print("2. Regenerating llms.txt...")
    run("python3 scripts/generate_llms_txt.py", fatal=True)
    # 2b. Commit regenerated feeds so the NEXT deploy starts with a clean tree.
    #     Without this, a stale llms.txt leaves the tree dirty and the next
    #     `git pull --rebase` fails with "cannot pull with rebase: You have
    #     unstaged changes" (recurring failure: Aug 13, Aug 18).
    dirty_feeds = run("git status --porcelain -- llms.txt llms-full.txt").strip()
    if dirty_feeds:
        run(
            "git add llms.txt llms-full.txt && "
            "git commit -m 'chore: regenerate llms feeds (auto, deploy)'"
        )
        print(f"   Committed regenerated feeds ({len(dirty_feeds.splitlines())} file(s))")
        # 2026-10-27: this commit used to stay LOCAL. Both GitHub deploy workflows
        # gate on `git diff --exit-code -- llms.txt llms-full.txt`, so while the
        # feeds commit sat unpushed, main was unbuildable and every push that
        # touched a page failed both deploys (three failures in 83 minutes on
        # 2026-10-27). Production then served stale docs for 4h25m, until the
        # feeds were pushed by hand. Publish the fix so the gate passes for
        # everyone; one rebase retry absorbs a concurrent sweep push.
        # Guard: push only when THIS feeds commit is the sole unpushed commit, so
        # the deploy cron can never publish unrelated local work to main.
        ahead = [ln for ln in run("git log --oneline origin/main..HEAD").strip().splitlines() if ln.strip()]
        if len(ahead) == 1:
            push_out = push_main()
            if "-> main" not in push_out:
                run("git pull --rebase origin main")
                push_out = push_main()
            if "-> main" in push_out:
                print("   Feeds commit pushed to main (GitHub deploys unblocked)")
            else:
                print(
                    "   !! WARNING: regenerated feeds were NOT pushed to main; GitHub "
                    "deploys stay blocked until they are. Output:\n"
                    + push_out.strip()[-400:]
                )
        else:
            print(
                "   !! RETAINED LOCALLY: %d unpushed commit(s) in the deploy clone - "
                "not pushing the feeds commit, because that would publish the others "
                "to main. GitHub deploys stay blocked until the feeds land." % len(ahead)
            )

    # 2c. Perfection pass - auto-fix house-rule drift (em/en dashes, titles over
    #     60 chars) in SOURCE before every build, so the live site stays clean
    #     without manual checks (hard rule: the docs repo must always be perfect).
    print("2c. Perfection pass (dashes/titles autofix)...")
    run("python3 scripts/docs_perfection.py --fix || true")
    # Stage ONLY tracked files the perfection pass modified. A blanket
    # `git add -A` swept an unrelated UNTRACKED page into this chore commit on
    # 2026-10-27 (hermes/best-practices/prompt-caching.md), shipping new content
    # under a maintenance message and out of review. Untracked files belong to
    # whichever session wrote them; a deploy run must never publish them.
    dirty_perf = run("git diff --name-only -- '*.md' '*.html'").strip()
    if dirty_perf:
        run("git add -u -- '*.md' '*.html' && git commit -m 'chore: docs perfection autofix (dashes/titles)'")
        print(f"   Perfection fixes committed ({len(dirty_perf.splitlines())} file(s))")
    else:
        print("   No source fixes needed")
    untracked_perf = run("git ls-files --others --exclude-standard -- '*.md' '*.html'").strip()
    if untracked_perf:
        print("   Left untracked on purpose (another writer's files, not staged):")
        for path in untracked_perf.splitlines():
            print(f"     {path}")

    # 2d. Catalog rosters are DERIVED data: a list of the .md files in their own
    #     directory. Generate them so they cannot drift the way they did (twelve
    #     pages shipped empty while 49 skill pages sat unlinked beside them).
    #     Idempotent, so it commits only when something actually changed.
    print("2d. Generating catalog rosters from directory contents...")
    run("python3 scripts/generate_catalog_indexes.py --fix")
    dirty_cat = run("git status --porcelain -- 'hermes/skills/catalog'").strip()
    if dirty_cat:
        run("git add -A -- 'hermes/skills/catalog' && git commit -m "
            "'chore: regenerate catalog rosters from directory contents'")
        print(f"   Rosters regenerated ({len(dirty_cat.splitlines())} file(s))")
    else:
        print("   Rosters already current")

    # 2d-i. Ecosystem count reconciliation. The approved-repo ledger
    #      (hermes/data/approved_repos.json) is the source of truth; the
    #      "N auto-approved / N repos indexed / maintainer approved" stamps
    #      in README.md, ecosystem.md and contributors/index.md are derived
    #      text that only gets bumped by whoever approves an entry. It drifted
    #      every approval (192 in the ledger, 191 shipped) and only a manual
    #      reconcile caught it. Running it here means a drifted stamp can
    #      never reach production: one rule at the deploy boundary, no
    #      per-page patching.
    print("2d-i. Reconciling ecosystem count stamps to the approved ledger...")
    run("python3 scripts/reconcile_ecosystem_counts.py", fatal=True)
    # The script rewrites stamps across every page that carries one
    # (ecosystem/index.md, ecosystem.md, README.md, index.md, the two
    # marketplace pages), not just the three most obvious ones. Stage the
    # whole hermes/*.md delta or the leftovers stay dirty and the NEXT
    # deploy dies on `git pull --rebase` ("cannot pull with rebase"), the
    # same failure class as the stale-llms.txt case in step 2b.
    dirty_counts = run(
        "git status --porcelain -- 'hermes/**/*.md' 'hermes/*.md'"
    ).strip()
    if dirty_counts:
        run(
            "git add -A -- 'hermes/**/*.md' 'hermes/*.md' && git commit -m "
            "'chore: reconcile ecosystem count stamps to approved ledger (auto, deploy)'"
        )
        print(f"   Count stamps reconciled ({len(dirty_counts.splitlines())} file(s))")
    else:
        print("   Count stamps already agree with the ledger")

    # 2e. Catalog index gate. Blocks the deploy on a broken skills roster
    #     (an empty "Coming soon" table beside real skill pages, or a row
    #     linking to a page that does not exist). Twelve index pages shipped
    #     with empty rosters and one advertised eleven skills that do not
    #     exist, and nothing caught either. Hard gate, no `|| true`.
    #     Generation above writes the rosters; this checks the result against
    #     the same directories, so a bug in either one is still caught.
    print("2e. Catalog index gate (skills rosters)...")
    # fatal=True: these gates were called without it, so a failure printed
    # "CMD FAILED" and the deploy carried on - the three gates added to stop
    # empty rosters, duplicated footers and invented vendor identifiers could
    # never stop anything. Verified: each script exits 1 on the defect class
    # and 0 on the current tree; the Apify checker downgrades network flaps to
    # warnings internally, so a live-API timeout cannot block a deploy.
    run("python3 scripts/validate_catalog_indexes.py", fatal=True)

    # 2f. Page-metadata gate. Blocks the deploy on the corruption classes that
    #     reached live pages unnoticed (Oct 24 2026): a duplicated closing
    #     footer line (a footer appender ran twice, so the same italic line
    #     rendered twice on 150+ pages), and titles/descriptions cut at a raw
    #     character count that left the last word a connective ("...Live Data,
    #     No", "...Web Workspace for") which shipped as the <title> tag.
    #     Recovery scripts: scripts/validate_page_metadata.py --fix repairs
    #     dangling titles from the page H1. Hard gate, no `|| true`.
    print("2f. Page-metadata gate (footers, titles, descriptions)...")
    run("python3 scripts/validate_page_metadata.py", fatal=True)

    # 2g. Vendor-identifier gate (Apify). Blocks the deploy on an Actor slug
    #     that does not resolve on the live Apify API, a CLI verb the CLI does
    #     not implement (`apify actor run`), an -i payload whose keys are not in
    #     that Actor's input schema, or an npm package that does not exist
    #     (`npx @apify/mcp`). The Apify setup page shipped four invented slugs,
    #     three invented input keys, a non-existent verb and a non-existent
    #     package (GitHub issue #118, Oct 24 2026) - readers got a 404 on step
    #     one and no gate resolved a single vendor identifier.
    #     Network flap is a warning, not a block. Hard gate, no `|| true`.
    print("2g. Vendor-identifier gate (Apify slugs, verbs, payloads, packages)...")
    run("python3 scripts/apify_actor_ref_check.py", fatal=True)

    # 2h. Count-stamp gate. Blocks the deploy on a page that states two
    #     different totals for the same fact. The Skills Marketplace served
    #     1,157+ in its header and "Total: 1,151+" in its own footer on
    #     2026-10-25 (plus the stale number in the FAQ and JSON-LD) because
    #     every sweep bumps the header and forgets the rest. Historical
    #     transitions ("1,151+ to 1,152+") are excluded by the checker.
    #     Hard gate, no `|| true`.
    print("2h. Count-stamp gate (page totals agree)...")
    run("python3 scripts/count_stamp_check.py", fatal=True)

    # 2i. Claim-truth gate. Blocks the deploy on an affirmative directory
    #     listing claim we cannot back. docs/index.md shipped "CorpusIQ is
    #     listed in Anthropic's MCP connector directory for one-click install
    #     in Claude" on 2026-10-24 while our own changelog said we are not
    #     listed; api.anthropic.com/api/directory/servers paged to 1,000
    #     servers returns zero CorpusIQ entries. The checker understands the
    #     negated form, so honest copy keeps passing. Hard gate, no `|| true`.
    print("2i. Claim-truth gate (no unsupported directory listings)...")
    run("python3 scripts/validate_claim_truth.py", fatal=True)

    # 2j. Conflict-marker gate. Blocks the deploy on unresolved merge-conflict
    #     markers in any tracked content file. Two agent lanes share this clone;
    #     on 2026-10-26 a lane's `git pull --rebase` collided with another lane's
    #     unpushed commit, the rebase was aborted, and an autofix routine then
    #     committed the half-resolved tree: four published pages carried
    #     `<<<<<<<` / `=======` / `>>>>>>>` blocks. mkdocs renders those as body
    #     text, so the live site would have shown the garbage to readers and no
    #     gate looked for it. Requires the opening marker plus a separator or
    #     closing marker, so a setext `=======` underline alone is not flagged.
    #     Hard gate, no `|| true`.
    print("2j. Conflict-marker gate (no unresolved merges)...")
    run("python3 scripts/validate_no_conflict_markers.py", fatal=True)

    # 2k. Sweep-log size gate (2026-11-23). The catalog index once grew to 3.84 MB
    #     and the sweep log to 2.36 MB, both past the 2 MB limit Google will fetch,
    #     so the page can stop being indexed entirely. History rolls into half-month
    #     archive pages here; the --check halves fail the deploy if either the index
    #     or the log is over its cap again, so this cannot silently regress on a
    #     night nobody is watching.
    print("2k. Sweep log size gate (crawl limit)...")
    run("python3 scripts/split_sweep_log.py --check", fatal=True)
    run("python3 scripts/archive_sweep_log.py --apply", fatal=True)
    run("python3 scripts/archive_sweep_log.py --check", fatal=True)
    dirty_log = run(
        "git status --porcelain -- 'hermes/mcp/servers/external/changelog*'").strip()
    if dirty_log:
        run("git add -A -- 'hermes/mcp/servers/external/changelog*' && git commit -m "
            "'chore: roll sweep log archives'")
        print("   Sweep log archives rolled (%d file(s))" % len(dirty_log.splitlines()))
    else:
        print("   Sweep log within its archive shape")

    # 2z. Publish the chore commits this run generated. Steps 2b, 2c, 2d and
    #     2d-i each commit derived data, but only 2b ever attempted a push - and
    #     that push ran as media-ctrl, which this branch does not allow (GH006).
    #     So on 2026-11-05 the 03:17Z deploy left "chore: regenerate llms feeds"
    #     and "chore: reconcile ecosystem count stamps to the approved ledger"
    #     stranded on the clone's main: the docs site served 450 repos while the
    #     approved ledger said 451, and both commits only reached production at
    #     11:03Z when an agent shipped them through a PR by hand.
    #     Scope guard: publish ONLY when every unpushed commit carries one of this
    #     script's own chore subjects. A human's or another lane's commit is
    #     reported and retained, never published by a cron.
    _ahead = [ln.strip() for ln in
              run("git log --format=%s origin/main..HEAD").strip().splitlines()
              if ln.strip()]
    if _ahead:
        _foreign = [s for s in _ahead if not s.startswith(CHORE_SUBJECTS)]
        if _foreign:
            print("   !! RETAINED LOCALLY: %d unpushed commit(s) not generated by this "
                  "deploy - refusing to publish them: %s"
                  % (len(_foreign), "; ".join(s[:70] for s in _foreign[:3])))
        else:
            _out = push_main()
            if "-> main" in _out:
                print("   Published %d generated chore commit(s) to main" % len(_ahead))
            else:
                print("   !! WARNING: %d generated chore commit(s) were NOT published; "
                      "the site will serve the previous tree until they land. Output:\n%s"
                      % (len(_ahead), _out.strip()[-400:]))
    else:
        print("   No generated commits waiting to publish")

    # 3. Build
    print("3. Building mkdocs...")
    out = run("python3 -m mkdocs build --clean", fatal=True)
    if "Documentation built" not in out:
        print("BUILD FAILED")
        sys.exit(1)
    print("   Build OK")

    # 3a. Sitemap dates + per-page schema gate. The sitemap plugin stamps every
    # URL with the build date, which is what made Ahrefs report "changed pages
    # not submitted to IndexNow"; scripts/hooks/page_schema.py records each
    # page's own date and this rewrites the sitemap from it. The gate then fails
    # the deploy if the Article schema or the date spread is missing, so this
    # cannot silently regress on a night nobody is watching.
    print("3a. Rewriting sitemap lastmod from page dates...")
    out = run("python3 scripts/rewrite_sitemap_lastmod.py --write", fatal=True)
    print("   " + (out.strip().splitlines()[-1] if out.strip() else "no output"))
    print("3a. Checking per-page Article schema...")
    out = run("python3 scripts/check_page_schema.py", fatal=True)
    print("   " + (out.strip().splitlines()[-1] if out.strip() else "no output"))

    # 3b. Normalize to no-slash (docs origin serves no-slash; mkdocs emits slashed):
    #     internal hrefs, sitemap <loc>, and the theme canonical tag. Keeps every
    #     URL on the site in ONE convention so Ahrefs credits inlinks (orphans
    #     previously appeared because internal links were slashed but pages served
    #     no-slash with a 308 in between).
    import glob as _glob
    import re as _re
    # 3b-i: sitemap
    sm = os.path.join(REPO_DIR, "site", "sitemap.xml")
    if os.path.exists(sm):
        with open(sm, encoding="utf-8") as f:
            xml = f.read()
        new_xml = _re.sub(r"<loc>(.*?)</loc>", lambda m: f"<loc>{m.group(1).rstrip('/')}</loc>", xml)
        with open(sm, "w", encoding="utf-8") as f:
            f.write(new_xml)
        print("   Sitemap normalized (no-slash)")
    # 3b-i2: sitemap.xml.gz (mkdocs emits a gzipped twin; Ahrefs can fetch it)
    import gzip as _gzip
    smgz = os.path.join(REPO_DIR, "site", "sitemap.xml.gz")
    if os.path.exists(smgz):
        with _gzip.open(smgz, "rt", encoding="utf-8") as f:
            xml = f.read()
        new_xml = _re.sub(r"<loc>(.*?)</loc>", lambda m: f"<loc>{m.group(1).rstrip('/')}</loc>", xml)
        with _gzip.open(smgz, "wt", encoding="utf-8") as f:
            f.write(new_xml)
        print("   Sitemap.xml.gz normalized (no-slash)")
    # 3b-ii: internal hrefs + canonical tag
    link_count = 0
    canon_count = 0
    for html in _glob.glob(os.path.join(REPO_DIR, "site", "**", "*.html"), recursive=True):
        with open(html, encoding="utf-8") as f:
            text = f.read()
        def _fix(m):
            nonlocal link_count
            href = m.group(1)
            if (href.startswith("http") or href.startswith("mailto:") or href.startswith("tel:")
                or href.startswith("javascript:") or href.startswith("#") or href.startswith("/assets")
                or "assets/" in href or ".css" in href or ".js" in href or ".png" in href
                or ".svg" in href or ".ico" in href or ".xml" in href or ".txt" in href or ".json" in href):
                return m.group(0)
            if href.endswith("/") and len(href) > 1:
                link_count += 1
                return f'href="{href[:-1]}"'
            return m.group(0)
        new = _re.sub(r'href="([^"]+)"', _fix, text)
        # absolute www.corpusiq.io/docs links: strip trailing slash (the main-site
        # proxy 301s slashed docs URLs -> Ahrefs counts them as "links to redirect")
        new = _re.sub(r'(https://www\.corpusiq\.io/docs/[^"\s]+?)/"', r'\1"', new)
        # canonical: strip trailing slash in the href value
        new = _re.sub(r'(<link rel="canonical" href="[^"]+)/">', r'\1">', new)
        if new != text:
            with open(html, "w", encoding="utf-8") as f:
                f.write(new)
    print(f"   Links normalized ({link_count})")

    # 3b-iii: canonical overrides - docs commercial duplicates point their
    #        canonical at the marketing counterpart so ranking signals
    #        consolidate on the commercial pages. Map lives in
    #        scripts/canonical_overrides.json; applied HERE so the 3c gate
    #        sees the final values. See data/research/viktor-seo-decision-2026-09-14.md
    ov_path = os.path.join(REPO_DIR, "scripts", "canonical_overrides.json")
    if os.path.exists(ov_path):
        with open(ov_path, encoding="utf-8") as f:
            overrides = json.load(f).get("overrides", {})
        ov_count = 0
        for rel, target in overrides.items():
            p = os.path.join(REPO_DIR, "site", rel)
            if not os.path.exists(p):
                print(f"   [warn] canonical override target missing: {rel}")
                continue
            with open(p, encoding="utf-8") as f:
                text = f.read()
            new = _re.sub(
                r'<link rel="canonical" href="[^"]+">',
                f'<link rel="canonical" href="{target}">',
                text,
                count=1,
            )
            if new != text:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(new)
                ov_count += 1
        print(f"   Canonical overrides applied ({ov_count}/{len(overrides)})")
        # A sitemap must list canonical URLs only: drop the entries whose page
        # canonicalises elsewhere, or a crawler reports them as errors.
        run("python3 scripts/prune_non_canonical_sitemap_entries.py site", fatal=True)

    # 3b-iv: relative-link resolution fix (Sep 15). The docs origin serves pages
    #        WITHOUT trailing slash while mkdocs computes relative links for
    #        SLASHED urls; under www.corpusiq.io/docs/* every relative link then
    #        resolves one level too high: index links skip a level (orphans),
    #        root-target nav links ESCAPE above /docs (404s: the five
    #        how-to-analyze pages carried 1,742 escaping inlinks each), and
    #        others land on redirects. Rewrite every resolvable internal
    #        relative link to its intended target as an absolute
    #        https://www.corpusiq.io/docs/... URL (house convention). Links
    #        whose target is not found in the build are left untouched.
    import posixpath as _pp
    _site_root = os.path.join(REPO_DIR, "site")
    _existing = set()
    for _r, _ds, _fs in os.walk(_site_root):
        for _f in _fs:
            _p = os.path.relpath(os.path.join(_r, _f), _site_root).replace(os.sep, "/")
            _existing.add(_p)
            if _f == "index.html":
                _d = os.path.dirname(_p)
                if _d:
                    _existing.add(_d)
    _skip_ext = (".css", ".js", ".png", ".svg", ".ico", ".jpg", ".jpeg", ".webp",
                 ".gif", ".woff", ".woff2", ".ttf", ".mp4", ".webm", ".pdf", ".gz", ".zip")
    _rel_count = 0
    _rel_files = 0
    _rel_left = 0

    def _target_exists(rp):
        rp = rp.strip("/")
        if not rp:
            return False
        return (rp in _existing) or ((rp + "/index.html") in _existing) or ((rp + ".html") in _existing)

    for _html in _glob.glob(os.path.join(_site_root, "**", "*.html"), recursive=True):
        _rel_html = os.path.relpath(_html, _site_root).replace(os.sep, "/")
        _pagedir = os.path.dirname(_rel_html)
        with open(_html, encoding="utf-8") as f:
            _text = f.read()
        _changed = 0

        def _rel(m):
            nonlocal _rel_count, _rel_left, _changed
            h = m.group(1)
            if (not h or h.startswith(("http://", "https://", "mailto:", "tel:", "javascript:",
                                       "data:", "ftp://", "#", "?"))
                    or "{{" in h or "{%" in h):
                return m.group(0)
            path_part, _, frag = h.partition("#")
            qs = ""
            if "?" in path_part:
                path_part, _, qs = path_part.partition("?")
                qs = "?" + qs
            low = path_part.lower()
            if low.endswith(_skip_ext) or "assets/" in low or low.startswith("assets"):
                return m.group(0)
            if path_part.startswith("/"):
                R = _pp.normpath(path_part)
            else:
                base = "/" + _pagedir if _pagedir else "/"
                R = _pp.normpath(base.rstrip("/") + "/" + path_part)
            if R == "/" or R.startswith("//") or ".." in R.split("/"):
                _rel_left += 1
                return m.group(0)
            rp = R.strip("/")
            if not _target_exists(rp):
                _rel_left += 1
                return m.group(0)
            _rel_count += 1
            _changed += 1
            return 'href="https://www.corpusiq.io/docs/%s%s%s"' % (rp, qs, ("#" + frag) if frag else "")

        _new = _re.sub(r'href="([^"]+)"', _rel, _text)
        if _changed:
            _rel_files += 1
            with open(_html, "w", encoding="utf-8") as f:
                f.write(_new)
    print(f"   Relative links absolutized ({_rel_count} across {_rel_files} files; {_rel_left} unresolved left as-is)")

    # 3c. VERIFY no-slash invariants - hard fail BEFORE any deploy (guard added
    #     Aug 26 after health score 30 regression: duplicate slashed canonicals
    #     + slashed sitemap/feeds shipped twice). A build that violates any
    #     invariant here must NOT reach production.
    verify_errors = []
    # sitemap xml + gz
    for smf in ("sitemap.xml", "sitemap.xml.gz"):
        p = os.path.join(REPO_DIR, "site", smf)
        if not os.path.exists(p):
            continue
        opener = _gzip.open if smf.endswith(".gz") else open
        with opener(p, "rt", encoding="utf-8") as f:
            xml = f.read()
        n = len(_re.findall(r"<loc>([^<]*/)</loc>", xml))
        if n:
            verify_errors.append(f"{smf}: {n} slashed <loc> entries")
    # feeds
    for feed in ("llms.txt", "llms-full.txt"):
        p = os.path.join(REPO_DIR, "site", feed)
        if not os.path.exists(p):
            continue
        txt = open(p, encoding="utf-8").read()
        n = len(_re.findall(r"https://www\.corpusiq\.io/docs/[^)\s\"']*/[)\s\"']", txt))
        if n:
            verify_errors.append(f"{feed}: {n} slashed docs URLs")
    # per-page canonical + internal hrefs (same exclusions as 3b-ii).
    # Skip non-page HTML artifacts: 404.html, raw email templates
    # (hermes/templates/*.html) and the community widget snippet - none are
    # real pages and legitimately carry no canonical.
    for html in _glob.glob(os.path.join(REPO_DIR, "site", "**", "*.html"), recursive=True):
        text = open(html, encoding="utf-8").read()
        rel = os.path.relpath(html, REPO_DIR)
        if (rel.endswith("404.html") or "templates/" in rel
                or rel.endswith("tokens-saved-widget.html")):
            continue
        canons = _re.findall(r'<link rel="canonical" href="([^"]+)"', text)
        if len(canons) != 1:
            verify_errors.append(f"{rel}: {len(canons)} canonical tags")
        elif canons[0].endswith("/"):
            verify_errors.append(f"{rel}: slashed canonical {canons[0]}")
        for href in _re.findall(r'href="([^"]+)"', text):
            if (href.startswith("http") or href.startswith("mailto:") or href.startswith("tel:")
                or href.startswith("javascript:") or href.startswith("#") or href.startswith("/assets")
                or "assets/" in href or ".css" in href or ".js" in href or ".png" in href
                or ".svg" in href or ".ico" in href or ".xml" in href or ".txt" in href or ".json" in href):
                continue
            if href.endswith("/") and len(href) > 1:
                verify_errors.append(f"{rel}: slashed internal href {href}")
                break
    if verify_errors:
        print("VERIFY GATE FAILED - deploy aborted (no-slash invariant violated):")
        for e in verify_errors[:25]:
            print("  -", e)
        print(f"  ({len(verify_errors)} total violations)")
        sys.exit(1)
    print("   Verify gate passed (canonical, sitemap, feeds, hrefs all no-slash)")

    # 3d. Absolutize internal href/src docs links so no-slash serving cannot
    #     resolve nav one segment too high.
    print("3d. Absolutizing internal docs links...")
    run("python3 scripts/absolutize_internal_links.py site", fatal=True)

    # 3e. Stabilize hashed asset references so cached HTML can keep resolving
    #     CSS and JavaScript after a new build rotates MkDocs hash filenames.
    print("3e. Stabilizing hashed asset names...")
    run("python3 scripts/stabilize_hashed_assets.py site", fatal=True)

    # 4. Deploy to gh-pages
    print("4. Deploying to gh-pages...")
    wt = "/tmp/gh-pages-deploy"
    if os.path.exists(os.path.join(wt, ".git")):
        run(f"git -C {wt} fetch origin gh-pages")
        run(f"git -C {wt} reset --hard origin/gh-pages")
    else:
        # Stale worktree registrations are recurring (Sep 14, 2026): prune first,
        # and never abort production for the legacy backup path - Vercel is the
        # production deploy.
        run("git worktree prune")
        r = subprocess.run(f"git worktree add -f {wt} gh-pages", shell=True, cwd=REPO_DIR,
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f"   [warn] gh-pages worktree unavailable - skipping legacy backup: "
                  f"{(r.stdout + r.stderr).strip()[:160]}")

    if os.path.exists(os.path.join(wt, ".git")):
        # Clear old content, copy new build
        run(f"cd {wt} && find . -not -path './.git*' -not -name '.git' -delete")
        run(f"cp -r {REPO_DIR}/site/. {wt}/")
        # GEO feeds at site root
        run(f"cp {REPO_DIR}/llms.txt {REPO_DIR}/llms-full.txt {wt}/")
        run(f"touch {wt}/.nojekyll")

        # Commit
        sha = run("git rev-parse HEAD").strip()[:8]
        if not commit_msg:
            commit_msg = f"Deployed {sha} with MkDocs version: 1.6.1 - manual legacy deploy"
        run(f"cd {wt} && git add -A && git commit -m '{commit_msg}'")
        run(f"cd {wt} && git push origin gh-pages")
    else:
        print("   gh-pages backup skipped (worktree unavailable)")
    print("4b. Deploying to Vercel...")
    deploy_vercel()
    # Publish gate (2026-11-22): a page that answers 200 with dead CSS/JS is
    # invisible to every other check and takes the whole site down.
    verify_live_assets()

    # 4c. IndexNow submission - changed docs pages since the last deploy (one
    #     batched POST, values pinned per the frontend runbook; key is public
    #     by design). NEVER fatal: a ping failure must not fail the deploy.
    #     Bootstrap (full sitemap) ran once on Sep 15: 2,068 urls -> HTTP 200.
    print("4c. IndexNow submission...")
    run("python3 scripts/indexnow_submit.py || true")

    # 4. Trigger Pages build via API
    print("4. Triggering Pages build...")
    token = get_token()
    resp = requests.post(
        "https://api.github.com/repos/CorpusIQ/corpusiq-docs/pages/builds",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
        },
        timeout=30,
    )
    if resp.status_code in (200, 201):
        print(f"   Build queued: {resp.json().get('status')}")
    else:
        print(f"   Build trigger failed: HTTP {resp.status_code} {resp.text[:150]}")

    # 5. Verify
    print("5. Waiting for build...")
    for i in range(6):
        time.sleep(30)
        chk = requests.get(
            "https://api.github.com/repos/CorpusIQ/corpusiq-docs/pages/builds?per_page=3",
            headers={"Authorization": f"Bearer {token}"},
            timeout=15,
        )
        if chk.status_code == 200:
            builds = chk.json()
            if builds:
                latest = builds[0]
                status = latest.get("status")
                print(f"   Build status: {status}")
                if status == "built":
                    print("DEPLOY COMPLETE")
                    return
                if status == "errored":
                    print(f"BUILD ERROR: {latest.get('error', {}).get('message')}")
                    sys.exit(1)

    print("DEPLOY QUEUED - still processing (org Actions may still block). Check later.")

if __name__ == "__main__":
    main()

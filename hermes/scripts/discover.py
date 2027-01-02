#!/usr/bin/env python3
"""
Hermes Ecosystem Discovery Engine
Nightly GitHub search for Hermes-related repositories with automated scoring.
Runs 10 PM - 2 AM Arizona time.

Usage:
    python3 discover.py                    # Full discovery run
    python3 discover.py --dry-run          # Show what would be added
    python3 discover.py --score-only REPO  # Score a single repo
"""
import json
import os
import re
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime, timezone, timedelta
from pathlib import Path

# ── Config ──────────────────────────────────────────────────
AZ_TZ = timezone(timedelta(hours=-7))  # Arizona = UTC-7 (no DST)
REPO_ROOT = Path(__file__).resolve().parents[1]
# Fall back to the legacy fixed clone only if this copy has no data root
# (keeps every existing runner working unchanged). The published directory is
# the sentinel: the old `ecosystem.md` twin is gone (collision closed Nov 3
# 2026), and pointing this check at it would silently retarget every run to
# /tmp the moment it disappeared.
if not (REPO_ROOT / "ecosystem" / "index.md").exists():
    REPO_ROOT = Path("/tmp/corpusiq-docs/hermes")
DATA_DIR = REPO_ROOT / "data"
TOKEN_PATH = Path(os.path.expanduser("~/.hermes/profiles/corpusiq/secrets/github.token"))
UNAUTH_MODE = "UNAUTHENTICATED"

# Database files
APPROVED_DB = DATA_DIR / "approved_repos.json"
PENDING_DB = DATA_DIR / "pending_review.json"
REJECTED_DB = DATA_DIR / "rejected_repos.json"
CONTRIBUTORS_DB = DATA_DIR / "contributors.json"
REVIEW_LOG = DATA_DIR / "review_log.json"

# ── Search Queries ──────────────────────────────────────────
SEARCH_QUERIES = [
    # Core hermes repos
    ("hermes-agent+in:name,description+sort:updated", "core"),
    ("hermes+mcp+in:name,description+sort:updated", "mcp"),
    ("hermes+skill+plugin+in:name,description+sort:updated", "skills"),
    ("hermes-agent+fork:true+sort:updated", "forks"),
    ("hermes+integration+connector+sort:updated", "integrations"),
    ("hermes+ui+dashboard+desktop+web+sort:updated", "ui"),
    ("hermes+deployment+docker+production+sort:updated", "deployment"),
    ("hermes+memory+knowledge+brain+sort:updated", "memory"),
    ("hermes+benchmark+evaluation+sort:updated", "benchmarks"),
    ("hermes+research+paper+sort:updated", "research"),
    ("hermes+tutorial+guide+example+sort:updated", "tutorials"),
    ("hermes+sdk+library+client+sort:updated", "sdks"),
    ("hermes+autonomous+agent+production+sort:updated", "production"),
    ("hermes+video+content+social+sort:updated", "content"),
    ("hermes+discord+telegram+slack+whatsapp+sort:updated", "messaging"),
    ("nousresearch+hermes+sort:updated", "official"),
    ("openclaw+hermes+migration+sort:updated", "migration"),
    ("hermes+security+governance+sort:updated", "security"),
    ("hermes+api+rest+graphql+sort:updated", "apis"),
    ("hermes+example+demo+starter+sort:updated", "examples"),
]

# ── Scoring Criteria ────────────────────────────────────────
_SCRATCH_CLONE_RE = re.compile(r"^tmp-.+__\d+-\d{10,}-[0-9a-f]{8}$")
# Checkout paths of the form ``<prefix>__<owner>_<repo>``
# (e.g. ``dsh-u-20261026-nousresearch__hermes-agent``) are throwaway copies of an
# upstream repo: the right-hand side of ``__`` names the source slug. No real
# project is named ``owner__repo``; 4 such rows had reached pending_review by
# 2026-10-25 while 0 reached the approved database.
_SCRATCH_COPY_RE = re.compile(r"^.{0,80}__[a-z0-9][a-z0-9._-]*$", re.I)
_CLONE_SOURCE_SLUGS = ("hermes-agent", "hermes_agent", "hermes")

# ── Intake relevance floor (2026-12-02) ─────────────────────
# The 2026-12-02 intake audit measured the queue, not the score: all 15 of that
# night's finds had 0-1 stars, one was a literal test repo, four carried no
# Hermes/Nous reference anywhere, yet six still scored HIGH_PRIORITY at 52-59
# because generic agent keywords ("agent", "mcp", "autonomous") carry points on
# their own. Scoring cannot fix that from the inside, so the floor sits above it:
# a find either names Hermes/Nous/OpenClaw somewhere a human would read it, or
# it has earned >= 10 stars of real adoption. Everything else is noise that no
# reviewer can ever act on, and it compounds the backlog nightly.
_HERMES_SIGNALS = ("hermes", "nousresearch", "nous research", "nous-research", "openclaw")
_TEST_NAME_MARKERS = ("test-repo", "test_repo", "testrepo", "test-repository", "my-test-repo")
_TEST_DESC_MARKERS = ("test repository", "test repo", "repo for testing", "testing purposes", "initial commit")


def has_hermes_signal(repo):
    """True when the repo names Hermes/Nous/OpenClaw in name, description or topics."""
    blob = " ".join(
        [
            (repo.get("full_name") or ""),
            (repo.get("name") or ""),
            (repo.get("description") or ""),
            " ".join(repo.get("topics") or []),
        ]
    ).lower()
    return any(sig in blob for sig in _HERMES_SIGNALS)


def is_test_shell(repo):
    """True for empty placeholder repos ('test-repo', 'initial commit')."""
    full_name = (repo.get("full_name") or "").lower()
    short = full_name.split("/")[-1] if full_name else ""
    if any(marker in short for marker in _TEST_NAME_MARKERS):
        return True
    desc = (repo.get("description") or "").strip().lower()
    return any(desc == marker or desc.startswith(marker) for marker in _TEST_DESC_MARKERS)


def fails_relevance_floor(repo):
    """True when a find must be rejected at intake instead of queued for review."""
    if is_test_shell(repo):
        return True
    stars = repo.get("stargazers_count", 0) or 0
    if not has_hermes_signal(repo) and stars < 10:
        return True
    # Zero stars and no description: there is nothing for a reviewer to read, so
    # the row can only ever sit in the queue. Measured at 124 rows of the 3,360
    # already pending (2026-12-02) - the single largest unreviewable class.
    if stars == 0 and not (repo.get("description") or "").strip():
        return True
    return False



def is_scratch_artifact(repo):
    """True for machine-generated scratch clones that are not real projects.

    GitHub tooling (and agents building throwaway checkouts) create repos named
    like ``tmp-NousResearch_hermes-agent__390-1792900871-def88b8d``: an ephemeral
    clone path with a unix timestamp and a hash suffix, no description, no stars,
    no forks. They match the "hermes-agent" keyword and therefore score into the
    review queue where they can never be catalogued. Reject at the source so the
    review queue only carries things a human can act on (2 such rows reached
    pending_review on 2026-10-24).
    """
    name = repo.get("name") or ""
    full_name = repo.get("full_name") or ""
    short = full_name.split("/")[-1] if full_name else name
    if _SCRATCH_CLONE_RE.match(short):
        return True
    # ``<prefix>__<owner>_<upstream>`` checkout paths are never real projects.
    if _SCRATCH_COPY_RE.match(short):
        suffix = short.rsplit("__", 1)[-1].lower()
        # Checkout tooling appends a date stamp to the source slug
        # (``...__hermes-agent-20261029``). Strip it before matching, otherwise the
        # dated variant scores into pending_review where it can never be catalogued.
        suffix = re.sub(r"[-_.]?\d{6,}$", "", suffix)
        if any(suffix == slug or suffix.endswith(slug) or suffix.startswith(slug) for slug in _CLONE_SOURCE_SLUGS):
            return True
    lowered = short.lower()
    looks_scratch = lowered.startswith(("tmp-", "tmp_", "test-", "test_"))
    no_content = (
        not (repo.get("description") or "").strip()
        and not repo.get("stargazers_count")
        and not repo.get("forks_count")
    )
    return looks_scratch and no_content


def score_repo(repo):
    """Score a repo 0-100 based on relevance, quality, activity, docs, adoption, uniqueness."""
    score = 0
    reasons = []

    if is_scratch_artifact(repo):
        return 0, ["scratch_artifact"]

    # 1. Relevance (0-30): Name/description/topics match
    desc = repo.get("description") or ""
    name_lower = (repo.get("name", "") + " " + desc).lower()
    topics = [t.lower() for t in repo.get("topics", [])]

    hermes_keywords = ["hermes", "hermes-agent", "hermes agent", "nousresearch"]
    if any(k in name_lower for k in hermes_keywords):
        if "hermes-agent" in name_lower or "hermes agent" in name_lower:
            score += 25
            reasons.append("direct_hermes_reference")
        elif "hermes" in name_lower:
            score += 18
            reasons.append("hermes_mention")
    elif any(k in " ".join(topics) for k in ["hermes-agent", "hermes"]):
        score += 12
        reasons.append("hermes_topic")

    # Additional relevance signals
    if any(t in topics for t in ["mcp", "agent", "ai-agent", "autonomous-agent"]):
        score += 5
        reasons.append("agent_ecosystem")

    # 2. Quality (0-20): Stars + description quality
    stars = repo.get("stargazers_count", 0)
    if stars > 1000:
        score += 15
        reasons.append("high_stars_1000+")
    elif stars > 100:
        score += 10
        reasons.append("moderate_stars_100+")
    elif stars > 10:
        score += 5
        reasons.append("some_stars_10+")
    else:
        score += 2

    desc = repo.get("description") or ""
    if len(desc) > 80:
        score += 5
        reasons.append("detailed_description")

    # 3. Activity (0-15): Recently updated
    updated = repo.get("updated_at", "")
    if updated:
        try:
            updated_date = datetime.fromisoformat(updated.replace("Z", "+00:00"))
            days_ago = (datetime.now(timezone.utc) - updated_date).days
            if days_ago < 7:
                score += 15
                reasons.append("active_week")
            elif days_ago < 30:
                score += 10
                reasons.append("active_month")
            elif days_ago < 90:
                score += 5
                reasons.append("active_quarter")
            else:
                score += 1
                reasons.append("stale")
        except:
            score += 3

    # 4. Documentation (0-15): Has readme, wiki, homepage
    if repo.get("has_wiki", False):
        score += 3
    if repo.get("homepage"):
        score += 5
        reasons.append("has_homepage")
    if repo.get("has_issues", False):
        score += 2
    # Topic richness as proxy for documentation
    if len(topics) > 10:
        score += 3
    elif len(topics) > 5:
        score += 2

    # 5. Adoption (0-15): Forks + watchers
    forks = repo.get("forks_count", 0)
    if forks > 50:
        score += 10
    elif forks > 10:
        score += 7
    elif forks > 1:
        score += 4

    watchers = repo.get("watchers_count", 0)
    if watchers > 50:
        score += 5
    elif watchers > 10:
        score += 3

    # 6. Uniqueness (0-5): Bonus for niche/specialized
    if any(t in topics for t in ["benchmark", "evaluation", "research", "security", "operator"]):
        score += 5
        reasons.append("niche_specialized")

    return min(score, 100), reasons


def score_to_tier(score):
    """Convert score to tier."""
    if score >= 70:
        return "AUTO_APPROVE", "gold"
    elif score >= 50:
        return "HIGH_PRIORITY", "green"
    elif score >= 30:
        return "REVIEW", "yellow"
    else:
        return "LOW_PRIORITY", "gray"


# ── Database Operations ─────────────────────────────────────
def load_db(path):
    """Load a JSON database file."""
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return []


def save_db(path, data):
    """Save a JSON database file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)


def merge_save_db(path, data, key=lambda e: json.dumps(e, sort_keys=True, default=str)):
    """Union-save a database so a concurrent writer's rows are never dropped.

    The discovery lane runs at 21, 22, 03, 04 and 04:30, so two runs can overlap,
    and a second clone (or an operator re-run) can commit while a run is still
    searching. A plain save then writes a stale base + this run's finds and
    silently deletes whatever the other writer committed in the meantime (observed
    2026-10-24 22:05: five queued repos and their log rows lost). Merge with what
    is on disk at save time: our rows win on conflict, anything unknown is kept.
    """
    if path.exists():
        try:
            existing = load_db(path)
        except Exception:
            existing = []
        if isinstance(existing, list):
            have = {key(e) for e in data}
            extra = [e for e in existing if key(e) not in have]
            if extra:
                data = list(data) + extra
    save_db(path, data)
    return len(data)


def sync_contributors(submissions, approved_count):
    """Write the submission tally to the published contributors page.

    There used to be two surfaces: contributors.md and contributors/index.md,
    and only the second is emitted by mkdocs. The twin is gone (collision closed
    Nov 3 2026), so there is one target and no possible drift.
    """
    import re
    today = datetime.now(AZ_TZ).strftime("%Y-%m-%d")
    row_re = re.compile(
        r"(\| \[@?CorpusIQ\]\(https://github\.com/CorpusIQ\) \| )(\d+)( \| )(\d+)( \|)"
    )
    targets = [
        REPO_ROOT / "contributors" / "index.md",
    ]
    touched = []
    for path in targets:
        if not path.exists():
            continue
        text = path.read_text()
        new_text = row_re.sub(
            lambda m: m.group(1) + str(submissions) + m.group(3)
            + str(approved_count) + m.group(5),
            text,
        )
        new_text = re.sub(
            r"(\*Last updated: )\d{4}-\d{2}-\d{2}(\. Powered by)",
            lambda m: m.group(1) + today + m.group(2),
            new_text,
        )
        new_text = re.sub(
            r"(?m)^(last_updated: )\d{4}-\d{2}-\d{2}$",
            lambda m: m.group(1) + today,
            new_text,
        )
        # Last Active column: the maintainer row carries two dates and only the
        # trailing one means "last active". Without this the row sat a day behind
        # the page dates on every run.
        new_text = re.sub(
            r"(\| \[@?CorpusIQ\]\(https://github\.com/CorpusIQ\) \| \d+ \| \d+ \| [^|]+ \| \d{4}-\d{2}-\d{2} \| )\d{4}-\d{2}-\d{2}( \|)",
            lambda m: m.group(1) + today + m.group(2),
            new_text,
        )
        if new_text != text:
            path.write_text(new_text)
            touched.append(path.name)
    # data/contributors.json is the machine-readable tally the dashboards and the
    # dup-fire consistency battery read. It was never written here, so four
    # consecutive pipeline runs each needed a hand reconcile after the markdown
    # surfaces had already moved. Write it from the same call that writes them.
    if CONTRIBUTORS_DB.exists():
        try:
            entries = load_db(CONTRIBUTORS_DB)
        except Exception:
            entries = []
        touched_json = False
        for entry in entries:
            if entry.get("github_user") == "CorpusIQ":
                entry["submissions"] = submissions
                entry["approved"] = approved_count
                entry["last_contribution"] = today
                touched_json = True
        if touched_json:
            save_db(CONTRIBUTORS_DB, entries)
            touched.append(CONTRIBUTORS_DB.name)
    return touched


def is_duplicate(repo_full_name, approved, pending, rejected):
    """Check if repo already exists in any database."""
    all_names = set()
    for db in [approved, pending, rejected]:
        for r in db:
            all_names.add(r.get("name", "").lower())
    return repo_full_name.lower() in all_names


# ── Category resolution ─────────────────────────────────────
# A queued row inherited the SEARCH BUCKET that found it, which is not the same
# thing as what the repo is. The ``nousresearch+hermes`` query returns every
# repository that merely MENTIONS Nous Research, so third-party projects were
# queued as "official" (2026-11-06 fire: gisc/make-it-harder, a personal
# tutoring plugin, landed as official alongside the org's own repos). The
# bucket also mis-files by discovery order rather than by nature: a memory tool
# found by the skills query files under skills, and the same tool found by the
# memory query files under memory.
OFFICIAL_OWNERS = ("nousresearch", "corpusiq")

_TOPIC_BUCKETS = (
    ("mcp", ("mcp", "model-context-protocol", "model context protocol")),
    ("memory", ("memory", "knowledge", "brain", "rag", "second-brain")),
    ("skills", ("skill", "skills", "plugin", "plugins", "prompt")),
    ("ui", ("ui", "dashboard", "desktop", "webui", "frontend")),
    ("deployment", ("deployment", "docker", "kubernetes", "infra", "helm")),
    ("messaging", ("discord", "telegram", "slack", "whatsapp", "messaging")),
    ("security", ("security", "governance", "guardrail", "audit")),
)


def resolve_category(query_category, full_name, repo):
    """Turn the search bucket into a category that describes the repo.

    Only the ``official`` bucket is ownership-sensitive: it is kept for repos
    owned by Nous Research or CorpusIQ and re-bucketed from topics and
    description for everyone else, so third-party software can never be
    catalogued as official. Every other bucket is returned unchanged.

    Pure function of its arguments - no network - so it can be exercised
    directly::

        resolve_category("official", "gisc/make-it-harder", {...})  # -> "skills"
        resolve_category("official", "NousResearch/hermes-agent", {})  # -> "official"
    """
    if query_category != "official":
        return query_category
    owner = (full_name.split("/")[0] if "/" in full_name else "").lower()
    if owner in OFFICIAL_OWNERS:
        return "official"
    haystack = " ".join(
        [str(t) for t in (repo.get("topics") or [])]
        + [repo.get("description") or "", repo.get("name") or ""]
    ).lower()
    for bucket, hints in _TOPIC_BUCKETS:
        if any(h in haystack for h in hints):
            return bucket
    return "core"


def find_near_duplicates(repo, approved):
    """Find repos with similar names/descriptions."""
    name = repo.get("name", "").lower()
    desc = (repo.get("description") or "").lower()
    near = []
    for r in approved:
        r_name = r.get("name", "").lower()
        r_desc = (r.get("description") or "").lower()
        # Check name similarity (simple substring)
        if name in r_name or r_name in name:
            near.append(r.get("name"))
        # Check description overlap
        elif desc and r_desc:
            common = set(desc.split()) & set(r_desc.split())
            if len(common) > 5:
                near.append(r.get("name"))
    return near


# ── Discovery Engine ────────────────────────────────────────
def discover_repos(token, dry_run=False):
    """Main discovery function: search GitHub, score, categorize."""
    print(f"🔍 Hermes Ecosystem Discovery - {datetime.now(AZ_TZ).strftime('%Y-%m-%d %H:%M %Z')}")
    print(f"{'='*60}")

    # Load databases
    approved = load_db(APPROVED_DB)
    pending = load_db(PENDING_DB)
    rejected = load_db(REJECTED_DB)
    review_log = load_db(REVIEW_LOG)

    print(f"📊 Loaded: {len(approved)} approved, {len(pending)} pending, {len(rejected)} rejected")

    new_finds = []
    all_seen = set()

    for q_idx, (query, category) in enumerate(SEARCH_QUERIES):
        if q_idx > 0:
            # Pace queries: unauthenticated search allows 10 req/min (6s spacing).
            # 7s margin keeps us safe in both auth modes.
            time.sleep(7.0)
        url = f"https://api.github.com/search/repositories?q={query}&per_page=10"
        headers = {
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "CorpusIQ-Hermes-Discovery/1.0"
        }
        if token and token != UNAUTH_MODE:
            headers["Authorization"] = f"token {token}"
        req = urllib.request.Request(url, headers=headers)

        try:
            data = json.loads(urllib.request.urlopen(req).read())
            items = data.get("items", [])
        except urllib.error.HTTPError as e:
            # GitHub flags high-frequency search tokens as "spammy" (422) or rate-limits
            # them (403). Fall back to unauthenticated search for the rest of the run.
            if token and token != UNAUTH_MODE and e.code in (403, 422):
                try:
                    unauth_headers = dict(headers)
                    unauth_headers.pop("Authorization", None)
                    req2 = urllib.request.Request(url, headers=unauth_headers)
                    data = json.loads(urllib.request.urlopen(req2).read())
                    items = data.get("items", [])
                    token = UNAUTH_MODE  # switch auth mode for rest of run
                    print(f"\n🔁 {category:15s}: authenticated search blocked ({e.code}) - switched to unauthenticated")
                except Exception as e2:
                    print(f"  ❌ Search failed: {e} | fallback also failed: {e2}")
                    continue
            else:
                print(f"  ❌ Search failed: {e}")
                continue
        except Exception as e:
            print(f"  ❌ Search failed: {e}")
            continue

        print(f"\n📡 {category:15s} → {len(items)} results")

        for repo in items:
            full_name = repo["full_name"]
            if full_name in all_seen:
                continue
            all_seen.add(full_name)

            if is_duplicate(full_name, approved, pending, rejected):
                continue

            score, reasons = score_repo(repo)
            if "scratch_artifact" in reasons:
                # Machine-generated scratch clone: never enters the review queue.
                review_log.append({
                    "repo": full_name,
                    "score": 0,
                    "tier": "REJECTED",
                    "action": "skipped_scratch",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                })
                print(f"  🗑️  scratch: {full_name} (not a project)")
                continue
            if fails_relevance_floor(repo):
                # No Hermes/Nous signal and no adoption: a reviewer can never act
                # on it. Reject at intake so the pending queue only carries real
                # candidates (see the intake relevance floor note above).
                review_log.append({
                    "repo": full_name,
                    "score": score,
                    "tier": "REJECTED",
                    "action": "skipped_no_relevance",
                    "reasons": reasons,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                })
                print(f"  🚫 no relevance: {full_name} (score {score}, no hermes/nous signal, <10 stars)")
                continue
            tier, color = score_to_tier(score)
            near = find_near_duplicates(repo, approved)

            entry = {
                "name": full_name,
                "url": repo["html_url"],
                "description": repo.get("description", ""),
                "stars": repo.get("stargazers_count", 0),
                "forks": repo.get("forks_count", 0),
                "language": repo.get("language", ""),
                "topics": repo.get("topics", []),
                "updated_at": repo.get("updated_at", ""),
                "category": resolve_category(category, full_name, repo),
                "score": score,
                "tier": tier,
                "score_reasons": reasons,
                "near_duplicates": near,
                "discovered_at": datetime.now(timezone.utc).isoformat(),
                "status": "pending"
            }

            # Skip self - don't add our own repo to the ecosystem
            if full_name == "CorpusIQ/corpusiq-docs":
                continue

            new_finds.append(entry)

            if tier == "AUTO_APPROVE" and not dry_run:
                desc_text = (repo.get('description') or '')[:60]
                print(f"  ✅ AUTO: {full_name} (score: {score}) - {desc_text}")
            elif tier == "HIGH_PRIORITY":
                desc_text = (repo.get('description') or '')[:60]
                print(f"  📌 HIGH: {full_name} (score: {score}) - {desc_text}")
            else:
                print(f"  📋 {tier}: {full_name} (score: {score})")

    # Process findings
    auto_approved = [r for r in new_finds if r["tier"] == "AUTO_APPROVE"]
    needs_review = [r for r in new_finds if r["tier"] != "AUTO_APPROVE"]

    print(f"\n{'='*60}")
    print(f"📊 Summary: {len(new_finds)} new repos found")
    print(f"   ✅ Auto-approved: {len(auto_approved)} (score >= 70)")
    print(f"   📋 Needs review: {len(needs_review)}")

    if dry_run:
        print("\n⚠️  DRY RUN - no changes made")
        return new_finds

    # Update databases
    for entry in auto_approved:
        entry["status"] = "approved"
        entry["approved_at"] = datetime.now(timezone.utc).isoformat()
        approved.append(entry)

    for entry in needs_review:
        pending.append(entry)

    # Add to review log
    for entry in new_finds:
        review_log.append({
            "repo": entry["name"],
            "score": entry["score"],
            "tier": entry["tier"],
            "action": "auto_approved" if entry["tier"] == "AUTO_APPROVE" else "pending_review",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    # Save
    merged_approved = merge_save_db(APPROVED_DB, approved, key=lambda e: e.get("url") or e.get("name"))
    merged_pending = merge_save_db(PENDING_DB, pending, key=lambda e: e.get("url") or e.get("name"))
    merged_log = merge_save_db(REVIEW_LOG, review_log)

    print(f"\n💾 Saved: {merged_approved} approved, {merged_pending} pending, {merged_log} log entries")

    # Keep the submission tally in lockstep on BOTH contributors surfaces.
    synced = sync_contributors(merged_pending, merged_approved)
    if synced:
        print(f"👥 contributors synced ({merged_pending} submissions, {merged_approved} approved): {', '.join(synced)}")

    # New approved repos belong in ecosystem/index.md, the published page
    if auto_approved:
        print(f"\n📝 {len(auto_approved)} new repos ready for ecosystem integration")
        print("   ⚠️  INTEGRATE INTO hermes/ecosystem/index.md (the PUBLISHED page).")

    # Write a report file for the agent to use when updating the directory.
    # ALWAYS write it, including zero-approval runs: a stale report from a
    # previous night silently misdescribes the run that just happened.
    report = {
        "run_time": datetime.now(timezone.utc).isoformat(),
        "new_approved": auto_approved,
        "integration": {
            "published_file": "hermes/ecosystem/index.md",
            "note": (
                "Add every approved repo to hermes/ecosystem/index.md - it is the "
                "page users see at /hermes/ecosystem/. The old ecosystem.md twin "
                "is gone (collision closed Nov 3 2026); there is no mirror to keep."
            ),
        },
        "stats": {
            "total_found": len(new_finds),
            "auto_approved": len(auto_approved),
            "pending_review": len(needs_review),
            "total_approved": len(approved),
            "total_pending": len(pending),
        },
    }
    save_db(DATA_DIR / "latest_discovery_report.json", report)

    return new_finds


def score_single_repo(repo_url, token):
    """Score a single repo (for community submissions)."""
    # Extract owner/repo from URL
    parts = repo_url.replace("https://github.com/", "").strip("/").split("/")
    if len(parts) < 2:
        return {"error": "Invalid GitHub URL"}
    owner, repo_name = parts[0], parts[1]

    url = f"https://api.github.com/repos/{owner}/{repo_name}"
    req = urllib.request.Request(url, headers={
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "CorpusIQ-Hermes-Scorer/1.0"
    })

    try:
        repo = json.loads(urllib.request.urlopen(req).read())
        score, reasons = score_repo(repo)
        tier, color = score_to_tier(score)
        return {
            "name": repo["full_name"],
            "url": repo["html_url"],
            "description": repo.get("description", ""),
            "stars": repo.get("stargazers_count", 0),
            "score": score,
            "tier": tier,
            "reasons": reasons,
        }
    except Exception as e:
        return {"error": str(e)}


# ── CLI ─────────────────────────────────────────────────────
if __name__ == "__main__":
    token = open(TOKEN_PATH).read().strip()

    if len(sys.argv) > 1 and sys.argv[1] == "--no-auth":
        discover_repos(UNAUTH_MODE)
    elif len(sys.argv) > 1 and sys.argv[1] == "--dry-run":
        discover_repos(token, dry_run=True)
    elif len(sys.argv) > 2 and sys.argv[1] == "--score-only":
        result = score_single_repo(sys.argv[2], token)
        print(json.dumps(result, indent=2))
    else:
        discover_repos(token)

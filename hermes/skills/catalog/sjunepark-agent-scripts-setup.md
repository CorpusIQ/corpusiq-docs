---
title: "Agent Scripts - Shared Agent Skills and Tooling Setup"
description: "sjunepark/agent-scripts: 2.7K combined installs across 78 listings; shared agent instructions, reusable skills and hooks for local coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sjunepark-agent-scripts-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "github workflow", "repo hygiene"]
---

# Agent Scripts - Setup Guide

**Source:** [sjunepark/agent-scripts](https://www.skills.sh/sjunepark/agent-scripts) via skills.sh - 2.7K combined installs across 78 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-12-27, one skill per `skills/<name>/SKILL.md` folder (20 skill folders) plus desktop plugins, hooks and the sjskills Go CLI, 350 files.
**Category:** Agent tooling and workflow skills (GitHub and PR workflow, code review, documentation, planning and repo hygiene)
**Quality Tier:** 🟠 Orange. 20 of 78 sampled skills, 3 scanners each: 49 Pass, 10 Warn, 1 Fail.

sjunepark/agent-scripts is a personal coding-agent toolkit: shared agent instructions, reusable skills, desktop plugins, lifecycle hooks, and the sjskills Go CLI that installs and reconciles skills across machines. The indexed catalog spans GitHub and PR workflow, code review, documentation, planning, and repo hygiene, with each skill shipping its own SKILL.md, agents metadata and eval fixtures.

The install index outruns the current tree: skills.sh indexes 78 listings, while the repo now ships 20 skill folders. Several well-known listings such as agents-md-writer, teach, code-review, create-pr and progress carry install counts but no current directory, having been removed or renamed across 2026.

## Installation

The skills.sh listing command is:

```bash
npx skills add sjunepark/agent-scripts
```

The README does not carry that command: it installs and manages skills through the sjskills Go CLI, starting from a project manifest and reviewing every plan before applying:

```bash
sjskills init dev go
sjskills plan
sjskills apply
```

For local development the README lists skills from the checkout with `bunx skills add ./skills --list` and validates them with `scripts/validate-skills`. Global changes are inspected read-only with `bin/sjskills plan --global` and only applied against a reviewed JSON plan artifact and its SHA-256.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agents-md-writer | 118 | Design or audit AGENTS.md, CLAUDE.md and other agent rules files and their hierarchies. |
| teach | 115 | Explain the design and behavior of source code and code or document changes, for understanding rather than review. |
| summarize | 97 | Run the steipete/summarize CLI to summarize URLs, files, YouTube links and podcasts with LLM models. |
| skills-cli | 85 | Discover and manage agent skills with bunx skills (skills.sh), including install scope and agent targeting. |
| next-goal | 75 | Select the next substantial goal and optionally prepare and commit its plan, or spawn a Codex task. |
| explore-repo | 74 | Inspect external Git source at pinned refs or compare upstream behavior through the ~/.repos cache. |
| code-review | 74 | Review changes against intended behavior, constraints and design, or run the review pass after a change. |
| address-pr-feedback | 73 | Address GitHub PR feedback from human or bot reviewers end to end, including stacked PR chains. |
| harmonize-docs | 72 | Reconcile repository documentation and plans, repo-wide or within a change or topic. |
| interview | 71 | Resolve open decisions or consequential gaps in a request through an informed interview. |
| change-explainer | 71 | Explain a code or document diff, commit, range or version comparison to a cold reader. |
| merge-branch | 70 | Plan, perform or audit a local Git merge, rebase a feature branch or resolve conflicts. |
| architecture-md-writer | 70 | Create, update, review or split ARCHITECTURE.md files that are missing, stale or over-detailed. |
| create-pr | 69 | Create or update GitHub PRs with gh, including stacked bases and review controls. |
| progress | 67 | Manage and brief repo-local plans, task queues, handoffs, status and durable goal contracts. |

The remaining 63 indexed listings range from 1 to 64 installs.

## Why This Matters for Hermes Agents

A coding agent spends much of its time on the same meta-work as the code: reviewing diffs, reconciling docs, addressing PR feedback, explaining changes, and keeping plans current. This catalog packages those chores as small, explicit-invocation skills, so a Hermes agent gets a consistent workflow for each one instead of improvising per task.

The drift between the install index and the current tree is the notable caveat: the 78 indexed listings describe the cumulative history of the repo, not what ships today. Builders should treat the 20 in-tree folders as the live catalog and confirm any other listing still exists before depending on it.

The sjskills CLI is the more interesting dependency: it reconciles a declared skill set against managed roots, quarantines undeclared skills, and gates global changes behind a reviewed JSON plan plus its SHA-256. That is a useful pattern for anyone running Hermes across machines.

## Usage

| You say | What happens |
|---|---|
| "Review my PR before I merge" | Loads code-review and checks the diff against intended behavior and constraints. |
| "Address the reviewer comments on this PR" | Loads address-pr-feedback and works through human and bot feedback end to end. |
| "Open a PR for this branch" | Loads create-pr and opens or updates the PR with gh, including a stacked base. |
| "Reconcile the docs with this change" | Loads harmonize-docs and aligns documentation and plans with the change set. |
| "What changed in this dependency between versions?" | Loads explore-repo and compares upstream source at pinned refs through the ~/.repos cache. |
| "Explain this diff to me" | Loads change-explainer and walks a cold reader through the change. |
| "Plan the next goal for this repo" | Loads next-goal and selects, plans and optionally commits the next substantial goal. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sjunepark/agent-scripts/main/skills/explore-repo/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/sjunepark/agent-scripts/main/skills/harmonize-docs/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agents-md-writer | Pass | Pass | Pass |
| teach | Pass | Pass | Pass |
| summarize | Warn | Pass | Warn |
| skills-cli | Pass | Warn | Warn |
| next-goal | Pass | Pass | Pass |
| explore-repo | Pass | Pass | Warn |
| code-review | Pass | Pass | Warn |
| address-pr-feedback | Pass | Pass | Fail |
| harmonize-docs | Pass | Pass | Pass |
| interview | Pass | Pass | Pass |
| change-explainer | Pass | Pass | Pass |
| merge-branch | Pass | Pass | Warn |
| architecture-md-writer | Pass | Pass | Pass |
| create-pr | Pass | Pass | Warn |
| progress | Pass | Pass | Pass |
| windows-cleanup | Pass | Pass | Warn |
| codex-cleanup | Pass | Pass | Warn |
| clarify | Pass | Pass | Pass |
| doc-comment-writer | Pass | Pass | Pass |
| distill-response | Pass | Pass | Pass |

The sample covers 20 of 78 indexed listings, with 49 Pass, 10 Warn and 1 Fail across the three scanners. The single Fail lands on address-pr-feedback (Snyk); summarize and skills-cli each carry two Warns, and six further Snyk Warns sit on explore-repo, code-review, merge-branch, create-pr, windows-cleanup and codex-cleanup. The other 58 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 2,714 combined installs across 78 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-12-27. Counts drift over time.
- Only 20 of the 78 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index outruns the tree: listings such as agents-md-writer, teach, summarize, code-review and create-pr carry install counts but no matching directory in the current repo, having been removed or renamed during 2026.
- The repository ships no LICENSE file, so treat the skills as source-available pending the author's licensing terms.
- The README manages skills through the sjskills Go CLI and a project manifest, not through npx.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [Wispbit Skills - Code Review Standards Setup](/hermes/skills/catalog/wispbit-skills-setup)
- [Jackchuka Skills - GitHub Chores and Daily Loop Setup](/hermes/skills/catalog/jackchuka-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs: the repo treats skills/ as a catalog, not a list to install globally.
- Treat skill-registry.json as the source of truth for install scope before syncing anything.
- Run sjskills plan (read-only) before sjskills apply; global apply needs the reviewed plan artifact and its SHA-256.
- Confirm a listing still exists in the tree before depending on it, since many indexed names were removed or renamed.
- Run scripts/validate-skills before committing skill changes to catch broken frontmatter and links.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

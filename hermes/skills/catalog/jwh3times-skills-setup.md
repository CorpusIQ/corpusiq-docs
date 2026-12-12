---
title: "jwh3times Skills - PR and Session Workflow Setup"
description: "Setup guide for jwh3times/skills: 10.2K combined installs across 13 listings; PR lifecycle, CI triage and session handoff for Claude Code and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jwh3times-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "pull requests", "ci", "session handoff"]
---

# jwh3times Skills - Setup Guide

**Source:** [jwh3times/skills](https://www.skills.sh/jwh3times/skills) via skills.sh - 10.2K combined installs across 13 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)

**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-12. Skills mirrored under `.agents/skills/`, `.claude/skills/`, and `skills/`, each a SKILL.md with `settings/` files; `scripts/` holds the build and sync tooling, and `docs/agents/` holds per-repository settings.

**Category:** PR lifecycle, CI triage, and session handoff workflow

**Quality Tier:** 🟠 Community - 2 Fail cells and 8 Warn cells across 10 sampled verdicts (end-session and records-audit fail Snyk).

jwh3times/skills is a suite of agent skills shared across the author's repositories for Claude Code and Codex. Each skill body is identical in every repository; what differs lives in the repository's `docs/agents/` settings files, which each skill proposes and writes on its first run. The collection covers the delivery loop end to end: opening a PR, landing it, reviewing Dependabot bumps, triaging red CI, proving tests, auditing records, and closing or handing off a session.

The design is deliberately coordinated: land and dependabot both read red CI through ci-triage, open-pr and end-session run docs-updater scoped to a branch's diff, and handoff writes a handoff document that lets-go resumes. Re-running the same install command is the update; the README warns never to run `npx skills update`.

## Installation

```bash
npx skills add jwh3times/skills -s end-session -s handoff -s lets-go -s open-pr -s land -s dependabot -s docs-updater -s what-next -s test-prover -s ci-triage -s records-audit -s tldr -a codex --copy -y
node scripts/sync-agents.mjs   # mirror .agents/skills/ into .claude/skills/, write the AGENTS.md blocks
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| docs-updater | 957 | Bring the repository docs in line with the code, fixing (or, in check mode, reporting) where they disagree. |
| end-session | 956 | Close out a session: capture learnings, update issues, the board, follow-ups, and docs, and clean the workspace. |
| lets-go | 945 | Resume the repository's active handoff, bring the checkout to its state, and continue the work. |
| handoff | 943 | Hand the session to the next one via a handoff document, then close out with end-session. |
| what-next | 891 | Report what to work on next, ranked, and recommend the one command to run. |
| land | 861 | Merge a named PR: catch it up, wait for checks, merge, and confirm tags, deploys, and closed issues. |
| dependabot | 819 | Review open Dependabot PRs, read CI first, and reach an evidence-based verdict; never merges on its own. |
| test-prover | 769 | Prove new tests catch what they were written for, in a scratch worktree, before committing. |
| records-audit | 769 | Audit the board, trackers, follow-up wiki, and changelog against each other, read-only, naming the fix for each finding. |
| ci-triage | 769 | Diagnose a red CI run read-only and classify each failure as known red, infra, flake, real, or unknown. |
| open-pr | 743 | Take a finished branch to an open PR: release level, docs, changelog, follow-ups, and fast checks. |
| tldr | 605 | Catch the user up in about ten lines: what the session did, what waits on them, and the next step. |

The remaining 1 indexed listing is ship (190 installs), which has no directory in the current tree, so its behavior is not documented in the repository.

## Why This Matters for Hermes Agents

Autonomous agents are weakest at the edges of a change: opening the PR, waiting for green, merging, and closing the loop with docs and follow-ups. This collection encodes those edges as skills. open-pr and land take a branch through release level, docs, changelog, and checks to a merge; ci-triage reads a red run and classifies the failure with evidence instead of guessing; dependabot reviews bumps with CI first and never merges on its own.

The test-prover and records-audit skills add the verification discipline most agents skip. test-prover proves new tests actually catch their bug by running each alone and reverting the fix in a scratch worktree; records-audit cross-checks the board, trackers, follow-ups, and changelog and names the fix for each finding. Together they turn a coding agent into one that lands reviewed, documented, proven changes.

## Usage

| You say | What happens |
|---|---|
| "Review the open Dependabot PRs" | dependabot reads CI first and reaches an evidence-based verdict per bump, then hands named PRs to land. |
| "Why did CI go red on my PR?" | ci-triage reads the failing step and log and classifies the failure with evidence. |
| "Merge #12 when it's green" | land catches the PR up with main, waits for checks, merges, and confirms the release tag and deploys. |
| "End the session" | end-session captures learnings and brings issues, the board, follow-ups, and docs up to date. |
| "Hand off to my other machine" | handoff writes a handoff document and marks it active; lets-go resumes it on the next machine. |
| "Prove my new tests actually catch the bug" | test-prover runs each test alone and confirms it goes red with the fix reverted, in a scratch worktree. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/jwh3times/skills/main/skills/ci-triage/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Two Fail cells (end-session and records-audit on Snyk) and eight Warn cells across the 10 sampled skills.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| docs-updater | Pass | Pass | Warn |
| end-session | Pass | Pass | Fail |
| lets-go | Pass | Pass | Warn |
| handoff | Pass | Pass | Warn |
| what-next | Pass | Pass | Warn |
| land | Pass | Pass | Warn |
| dependabot | Pass | Pass | Warn |
| test-prover | Pass | Pass | Warn |
| records-audit | Pass | Pass | Fail |
| ci-triage | Pass | Pass | Warn |

The sample covers 10 of the 13 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 10,217 combined installs across 13 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-12. Counts drift over time.
- The `ship` listing carries 190 installs and has no directory in the current tree, so its behavior is not documented in the repository.
- Never run `npx skills update`; re-running the install command is the documented update path.
- The CLI installs only skills; several skills' defaults also call scripts under `scripts/` that a repository must copy.
- Two of 10 sampled verdicts carry a Fail cell (end-session and records-audit), so review those pages on skills.sh before production use.
- The last-pushed date (2026-12-12) is one day after the Dec 11 sweep date, likely a timezone artifact.

## Related

- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [CodeRabbit Skills - AI Code Review Setup Guide](/hermes/skills/catalog/coderabbit-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install land with ci-triage and dependabot with land and ci-triage; the README documents these as required neighbours.
- Run `node scripts/sync-agents.mjs` after install to mirror the skills into `.claude/skills/` and write the shared AGENTS.md blocks.
- Let records-audit run weekly; what-next flags when the last audit is more than a week old.
- Read `docs/design.md` before changing the install flow; it explains why `npx skills update` is avoided.
- Review the two Snyk Fail skills (end-session, records-audit) before production use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

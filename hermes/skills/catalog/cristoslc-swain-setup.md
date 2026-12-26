---
title: "Swain Skills - Spec-Driven AI Project Governance Setup"
description: "cristoslc/swain: 2.0K combined installs across 41 listings; skills for governing AI agent projects via versioned decision artifacts in git."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cristoslc-swain-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "project governance", "spec-driven development", "task tracking"]
---

# Swain Skills - Setup Guide

**Source:** [cristoslc/swain](https://www.skills.sh/cristoslc/swain) via skills.sh - 2.0K combined installs across 41 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `release` branch, last pushed 2026-07-24, one skill per folder under `skills/<name>/SKILL.md` plus a `bin/swain` launcher, 4,853 files.
**Category:** AI project governance and spec-driven development (artifact lifecycle, task tracking, session management, git worktrees)
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 37 Pass, 17 Warn, 6 Fail.

Swain captures an operator's decisions as versioned artifacts in git so AI agents stop guessing between sessions. Instead of re-explaining settled context, decisions live on disk as markdown (Vision, Initiative, Epic, Spec, Spike, ADR, Persona, Runbook, Design, Journey) with lifecycle phases tracked through commits. swain-doctor and swain-init auto-run at session start to check project health and restore context, and swain-sync commits with conventional messages and cuts releases.

The README ships one skill per folder under `skills/` on the `release` branch, invoked as `/swain-<name>` or routed automatically by the `swain` meta-router. Two indexed listings, swain-stage and swain-status, no longer carry a standalone SKILL.md in the current tree (swain-status was absorbed into swain-session).

## Installation

Install every skill with the skills CLI:

```bash
npx skills add cristoslc/swain
```

The installer detects which agent platforms you have (Claude Code, Cursor, Codex and others) and installs skills only for those platforms. After installing, run `/swain-init` in your first session to set up governance rules and task tracking. Requirements are Git and Node.js; `jq` is needed for status and settings parsing, with optional `uv`, `gh`, `fswatch` and the vendored `tk` ticket backend.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swain-do | 129 | Turn approved specs into tracked implementation plans with tasks, dependencies, bookmarks and decisions. |
| swain-release | 126 | Cut a release: changelog from conventional commits, version bump and a git tag. |
| swain-update | 125 | Pull the latest swain skills and reconcile governance and config. |
| swain-design | 125 | Create and transition documentation artifacts (Vision, Epic, Spec, ADR, Design and more) through lifecycle phases. |
| swain-doctor | 123 | Session-start health checks: governance rules, permissions and stale state, with auto-repair. |
| swain | 122 | Meta-router that loads the matching swain-* sub-skill for a request. |
| swain-search | 116 | Collect web, file and media sources into reusable research troves for spikes and ADRs. |
| swain-init | 115 | One-time project onboarding and per-session entry: context restoration, focus lane and session state. |
| swain-help | 110 | Contextual help and onboarding for the swain skill ecosystem. |
| swain-session | 108 | Session lifecycle and project status dashboard: epics, progress, next steps and blockers. |
| swain-keys | 103 | Per-project SSH or GPG keys for git signing and forge authentication. |
| swain-retro | 92 | Structured retrospectives at EPIC completion or on demand. |
| swain-sync | 88 | Fetch, merge or rebase, commit with a conventional message and push. |
| swain-security-check | 75 | Run gitleaks, osv-scanner/trivy and semgrep into one severity-bucketed security report. |
| swain-stage | 68 | Stage hooks and review interaction; listed by skills.sh with no SKILL.md in the current release tree. |
| swain-status | 62 | Status dashboard, absorbed into swain-session; no standalone SKILL.md remains. |

The remaining 25 indexed listings range from 3 to 61 installs.

## Why This Matters for Hermes Agents

Swain targets the failure mode agent builders hit most: the model ships code but loses the reasoning that justified it. By capturing decisions as diffable markdown artifacts in git, swain gives a Hermes agent a durable record of what was decided and why, so it does not re-derive context or silently drift. The session loop (swain-init restores context, swain-doctor checks health, swain-sync commits) makes each session build on the last instead of starting over. The artifact lifecycle, from Proposed through Ready to In Progress to Complete, gives downstream work an explicit state machine to check against. Worktree isolation means agent changes land in a linked worktree and merge back through trunk, keeping the main branch reviewable. The security and sync skills close the loop with scans and conventional commits. The tradeoff is ceremony: swain is opinionated and in early development, so it suits teams that want governance more than raw speed.

## Usage

| You say | What happens |
|---|---|
| "Where are we at in this project?" | Loads swain-session and shows active epics, progress, blockers and next steps. |
| "Set me up for this repo" | Loads swain-init for onboarding, then swain-doctor to check governance and health. |
| "Write a spec for X and plan the implementation" | Loads swain-design to create the artifact, then swain-do to decompose it into tracked tasks. |
| "Research this topic before I write an ADR" | Loads swain-search to collect and cache sources into a reusable trove. |
| "Commit and push my work" | Loads swain-sync to fetch, merge or rebase, commit with a conventional message and push. |
| "Cut a release" | Loads swain-release to generate a changelog, bump the version and tag it. |
| "Run a security scan" | Loads swain-security-check to run gitleaks, dependency scanners and semgrep into one report. |

## Verification

Confirm the README and a sample skill file exist on the `release` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cristoslc/swain/release/README.md | head -30
curl -fsSL https://raw.githubusercontent.com/cristoslc/swain/release/skills/swain-design/SKILL.md | head -12
```

After installing, run `/swain-init` and confirm the `.swain/init.json` marker is written; each skill's SKILL.md frontmatter carries its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swain-do | Pass | Pass | Pass |
| swain-release | Pass | Warn | Pass |
| swain-update | Warn | Pass | Warn |
| swain-design | Pass | Pass | Warn |
| swain-doctor | Pass | Warn | Pass |
| swain | Fail | Pass | Fail |
| swain-search | Warn | Warn | Warn |
| swain-init | Fail | Pass | Warn |
| swain-help | Pass | Pass | Pass |
| swain-session | Pass | Pass | Warn |
| swain-keys | Pass | Pass | Warn |
| swain-retro | Warn | Pass | Pass |
| swain-sync | Pass | Warn | Warn |
| swain-security-check | Pass | Pass | Fail |
| swain-stage | Fail | Pass | Pass |
| swain-status | Warn | Pass | Warn |
| swain-push | Pass | Pass | Pass |
| swain-roadmap | Pass | Pass | Pass |
| swain-dispatch | Warn | Pass | Fail |
| swain-teardown | Pass | Pass | Pass |

The sample covers 20 of 41 indexed listings, with 37 Pass, 17 Warn and 6 Fail across the three scanners. Fail cells land in the swain meta-router (Gen Agent Trust Hub and Snyk), swain-init, swain-security-check, swain-stage and swain-dispatch. The other 21 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 2,021 combined installs across 41 indexed listings; 2 GitHub stars; MIT; last pushed 2026-07-24. Counts drift over time.
- Only 20 of the 41 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- swain-stage and swain-status are indexed but no longer ship a standalone SKILL.md in the current release tree (swain-status was absorbed into swain-session).
- Swain is in early development: the README flags rough edges and shifting APIs, and swain-box isolation is experimental.
- Install commands use the `release` branch, not `main`; keep raw fetches on `release`.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [writing-plans + subagent-driven-development Setup Guide](/hermes/skills/catalog/writing-plans-subagent-development-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/swain-init` once per project; after that the per-session fast path restores context without redoing onboarding.
- Ask for outcomes, not skill names: the `swain` meta-router picks the right sub-skill.
- Let swain-doctor auto-repair rather than reviewing every health change by hand; it is idempotent.
- Read the worktree model before letting agents merge: swain-sync merges and pushes to trunk from a linked worktree.
- Re-check the security pages for the 21 unsampled listings before adopting them in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

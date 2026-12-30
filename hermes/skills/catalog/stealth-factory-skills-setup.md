---
title: "Stealth Factory Skills - Releases, PRs and Review Setup"
description: "stealth-factory/skills: 0.8K combined installs across 22 listings; studio agent skills for releases, PRs, reviews and i18n in Claude Code and Cursor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stealth-factory-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "release automation", "pr workflow", "code review", "nextjs i18n"]
---

# Stealth Factory Skills - Setup Guide

**Source:** [stealth-factory/skills](https://www.skills.sh/stealth-factory/skills) via skills.sh - 0.8K combined installs across 22 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-26, one skill per folder under `skills/<name>/SKILL.md`, 128 files.
**Category:** Software delivery and code review (releases, PRs, review, git workflow, Next.js i18n)
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 48 Pass, 11 Warn, 1 Fail.

Stealth Company publishes the agent skills its studio uses daily, packaged for Claude Code, Cursor and other skills.sh-compatible agents. Each skill is a folder under `skills/` with a `SKILL.md` (frontmatter name plus a trigger description) whose body loads only when relevant, with optional reference docs, scripts and templates alongside.

The suite concentrates on shipping software safely: semantic-release automation, production release gating, PR automation and multi-agent review, alongside git hygiene (branch cleanup, merge conflicts, conventional commits) and Next.js locale routing.

## Installation

```bash
npx skills add stealth-factory/skills
npx skills add stealth-factory/skills --list
npx skills add stealth-factory/skills --skill safari26-liquid-glass
npx skills add stealth-factory/skills --all -g
```

Manage installed skills with `npx skills list`, `npx skills update` and `npx skills remove`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| safari26-liquid-glass | 61 | How iOS 26 Safari's Liquid Glass status and address bars interact with web content, and the viewport and keyboard facts behind them. |
| semantic-release-automation | 46 | Automate versioning, changelog, tags, GitHub Releases and npm publishing from Conventional Commits with semantic-release. |
| skill-publishing | 45 | Author and publish agent skills for the skills.sh and npx skills ecosystem, from SKILL.md format to multi-skill repo layout. |
| nextjs-locale-standalone | 45 | Add locale-prefixed i18n routing to a single Next.js App Router site with a middleware, locale layout and toggle. |
| multi-agent-codebase-audit | 44 | Audit a whole codebase with a fleet of agents: map, partition, fan out reviewers, reduce and report with a coverage ledger. |
| production-release-gating | 43 | Stop every push to main from shipping to prod; deploy only on a real release with three named gating patterns. |
| nextjs-locale-monorepo | 42 | The same locale routing factored into a shared workspace package every app in a Turborepo monorepo consumes. |
| autonomous-pr-driver | 42 | Drive a PR to merge-ready, resolving bot review findings until it declares good-to-merge and pauses. |
| agents-md-setup | 42 | Set up a project's agent instructions as one source of truth, AGENTS.md as the real file with CLAUDE.md symlinked. |
| dual-agent-review | 41 | Review a change set with two or more independent AI reviewers in parallel, then merge, dedupe and triage findings. |
| resolve-merge-conflicts | 40 | Resolve git merge and rebase conflicts non-destructively, preserving both sides, and hand off when unsafe. |
| meaningful-linear-issues | 40 | Create complete, analytics-ready Linear issues in one pass with project, priority, estimate, labels and assignee. |
| git-trunk-branch-and-pr-automation | 40 | Trunk-based git workflow with enforced branch naming and squash-merge PR titles, plus stacked-PR handling. |
| conventional-commits | 40 | The Conventional Commits format and how machine-readable history drives version bumps and changelogs. |
| pooled-release | 38 | Cut fewer, batched releases (a release train) instead of one per merge, on demand or on a cadence. |
| code-complexity-stats-pr | 38 | Post code size and a COCOMO cost-to-build estimate as a sticky comment on every PR using scc. |

The remaining 6 indexed listings range from 1 to 24 installs.

## Why This Matters for Hermes Agents

Each skill encodes a rule the studio learned shipping: never delete a branch open PRs target as their base, never trust a green check that means the reviewer never looked, and deploy only on a real release. For a Hermes agent these are guardrails that prevent the quiet failures of automated delivery.

The suite is layered. semantic-release-automation is the foundation; pooled-release and production-release-gating build on it by changing only the trigger. The review skills (dual-agent-review, multi-agent-codebase-audit) fan out subagents and hand back a report of what was fixed and why, which is the pattern a builder wants before merging.

## Usage

| You say | What happens |
|---|---|
| "Set up automated releases for this repo" | Loads semantic-release-automation and wires the .releaserc plugin pipeline and Actions workflow. |
| "Stop every merge from shipping to prod" | Loads production-release-gating and adds a release-triggered, promotion-branch or build-skip gate. |
| "Drive this PR to merge-ready" | Loads autonomous-pr-driver, runs the bot-review loop and pauses once the PR is good-to-merge. |
| "Review my diff with two agents" | Loads dual-agent-review, runs reviewers in parallel and reports what was fixed and what was ignored. |
| "Resolve these merge conflicts" | Loads resolve-merge-conflicts and resolves hunk-by-hunk, preserving both sides' intent. |
| "Add locale routing to my Next.js site" | Loads nextjs-locale-standalone and wires middleware, locale layout and a toggle. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/stealth-factory/skills/main/skills/safari26-liquid-glass/SKILL.md | head -8
```

After installing, check the skill landed under the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| safari26-liquid-glass | Pass | Pass | Pass |
| semantic-release-automation | Warn | Pass | Warn |
| skill-publishing | Pass | Warn | Pass |
| nextjs-locale-standalone | Pass | Pass | Pass |
| multi-agent-codebase-audit | Pass | Pass | Pass |
| production-release-gating | Pass | Pass | Pass |
| nextjs-locale-monorepo | Pass | Pass | Warn |
| autonomous-pr-driver | Pass | Pass | Warn |
| agents-md-setup | Pass | Pass | Pass |
| dual-agent-review | Pass | Pass | Fail |
| resolve-merge-conflicts | Pass | Pass | Pass |
| meaningful-linear-issues | Pass | Pass | Pass |
| git-trunk-branch-and-pr-automation | Pass | Warn | Warn |
| conventional-commits | Pass | Pass | Pass |
| pooled-release | Pass | Pass | Warn |
| code-complexity-stats-pr | Pass | Pass | Pass |
| fable-style-reasoning | Pass | Pass | Pass |
| vercel-deployment-password-gate | Pass | Pass | Warn |
| vercel-preview-cleanup | Pass | Pass | Warn |
| branch-cleanup | Pass | Pass | Warn |

The sample covers 20 of 22 indexed listings with 48 Pass, 11 Warn and 1 Fail across the three scanners. The single Fail lands in dual-agent-review (Snyk). The other two listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-29: 782 combined installs across 22 indexed listings; 4 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- Only 20 of the 22 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The release and PR workflows assume GitHub and GitHub Actions; several skills are GitHub-specific.
- Low install counts across the board (1 to 61) reflect a small, studio-internal audience; treat as community code.

## Related

- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [Niekcandaele Skills - Development Flow Suite Setup](/hermes/skills/catalog/niekcandaele-skills-setup)
- [Bhagyamudgal Skills - Development Workflow Suite Setup](/hermes/skills/catalog/bhagyamudgal-skills-setup)
- [Dot Agent Skills - Coding Agent Workflow Setup](/hermes/skills/catalog/siviter-xyz-dot-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short list routes faster.
- Layered release skills build on semantic-release-automation, so install that first.
- Ask for the result, not the skill name; the description is the trigger.
- Pair dual-agent-review with resolve-merge-conflicts for a full review-then-merge loop.
- Read a skill's SKILL.md before relying on it; reference docs and templates load only on demand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Wkentaro Agent Skills - GitHub and Review Workflow Setup"
description: "Setup guide for wkentaro/agent-skills: 5.8K combined installs across 46 listings; recommit, review-fix, GitHub labels and session workflow skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wkentaro-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "git", "github", "code review"]
---

# Wkentaro Agent Skills - GitHub and Review Workflow Setup

**Source:** [wkentaro/agent-skills](https://www.skills.sh/wkentaro/agent-skills) via skills.sh - 5.8K combined installs across 46 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 1 star, no license, `main` branch, last pushed 2026-11-29. Skills live under `skills/<category>/<name>/SKILL.md`, with engineering and general categories in the repo tree.

**Category:** GitHub and code-review workflow

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 44 Pass, 13 Warn, 3 Fail.

wkentaro/agent-skills is a single-owner suite of 46 agent skills focused on the mechanical parts of an agent's git and GitHub day: cleaning up commit history, running review-and-fix rounds, applying GitHub labels, processing pull requests and issues, and managing session state such as daily recaps and new-session dispatch.

The repository ships no README (raw README.md returns 404), so there is no upstream install or usage prose to quote; the skill list and per-skill descriptions come from the repo tree and the individual SKILL.md files. Skills are laid out as `skills/<category>/<name>/SKILL.md`, with engineering and general categories, alongside AGENTS.md, CLAUDE.md and CONTEXT.md files.

## Installation

Any agent via the skills CLI:

```bash
npx skills add wkentaro/agent-skills
```

Or a single skill:

```bash
npx skills add wkentaro/agent-skills --skill recommit
```

The repo has no README to document alternative install routes, so the skills CLI is the documented path. Verify individual SKILL.md files directly on the `main` branch before relying on a skill in production.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| setup-github-labels | 380 | Apply and document the canonical GitHub issue and pull-request label set in a repository. |
| recommit | 376 | Reshape a branch's commits into a clean, logical sequence without changing the final committed tree. |
| hear-me | 373 | Listening workflow for hear-me. |
| review-fix | 370 | Run review-and-fix rounds on a working change until clean. |
| ask-exemplar | 366 | Consult the accepted standard and strongest exemplars for a decision, plan or diff, then return a source-grounded recommendation. |
| ask-me-again | 250 | Ask pending or upcoming questions as native interactive choices. |
| sending-pull-request | 248 | Pull request submission workflow for sending-pull-request. |
| where-am-i | 201 | Session and context lookup workflow for where-am-i. |
| dispatch-new-session | 171 | Launch a task in a new Herdr tab after choosing the agent harness and model. |
| daily-recap | 171 | Reconstruct the day's work sessions as a reviewable summary of completed, ongoing and blocked work. |
| simplify | 168 | Simplify changed code without changing intended behavior, for cleanup focused on reuse and complexity. |
| writing-code | 167 | Code authoring workflow for writing-code. |
| writing-social-posts | 166 | Social media post writing workflow for writing-social-posts. |
| show-before-after | 148 | Build a side-by-side before/after HTML page with numbered annotations to show a visual change. |
| competitive-advantage | 137 | Competitive analysis workflow for competitive-advantage. |
| coin | 137 | Decision-making workflow for coin. |
| to-html | 136 | HTML conversion workflow for to-html. |
| process-prs | 136 | Pull request processing workflow for process-prs. |
| process-issues | 136 | Issue processing workflow for process-issues. |
| kaizen-codebase | 136 | Continuous codebase improvement workflow for kaizen-codebase. |
| implement-issues | 136 | Issue implementation workflow for implement-issues. |

The remaining 25 indexed listings range from 1 to 129 installs.

## Why This Matters for Hermes Agents

An agent that edits code in a real repository spends a large share of its time on git and GitHub mechanics: tidying commits before review, fixing review feedback, labeling issues, batching PR triage and writing up the day. These skills turn those repeat steps into named, callable workflows, so a Hermes agent can run a clean review loop instead of hand-rolling prompts each time.

The name-level mapping is unusually direct: "recommit" cleans history, "review-fix" runs fix rounds, "setup-github-labels" applies the canonical label set, and "process-prs" and "process-issues" batch triage. Operators get repeatable git hygiene without maintaining their own prompt library.

The trade-off is validation: this is a one-star, README-less, license-less single-owner repo. The skills are easy to audit because each SKILL.md is small and the tree is plain, but a team should treat it as trust-on-first-use and re-check the skills.sh security pages before wiring any of the session or PR skills into production.

## Usage

| You say | What happens |
|---|---|
| "Clean up this branch's commits" | recommit reshapes the commit sequence into a logical history without changing the final tree. |
| "Review and fix this change" | review-fix runs review-and-fix rounds on the working change until clean. |
| "Set up GitHub labels for this repo" | setup-github-labels applies and documents the canonical issue and PR label set. |
| "Recap what I did today" | daily-recap reconstructs the day's sessions as a reviewable summary. |
| "Start a new task in a fresh session" | dispatch-new-session launches a task in a new Herdr tab after choosing harness and model. |
| "Show me the visual diff" | show-before-after builds a side-by-side before/after HTML page with numbered annotations. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/wkentaro/agent-skills/main/skills/engineering/recommit/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| setup-github-labels | Pass | Pass | Pass |
| recommit | Pass | Pass | Pass |
| hear-me | Pass | Pass | Pass |
| review-fix | Pass | Pass | Warn |
| ask-exemplar | Pass | Pass | Warn |
| ask-me-again | Pass | Pass | Pass |
| sending-pull-request | Pass | Pass | Warn |
| where-am-i | Pass | Pass | Pass |
| dispatch-new-session | Fail | Warn | Fail |
| daily-recap | Pass | Pass | Fail |
| simplify | Pass | Pass | Pass |
| writing-code | Pass | Pass | Pass |
| writing-social-posts | Pass | Pass | Warn |
| show-before-after | Pass | Pass | Warn |
| competitive-advantage | Pass | Pass | Pass |
| coin | Warn | Pass | Warn |
| to-html | Warn | Pass | Pass |
| process-prs | Pass | Warn | Warn |
| process-issues | Pass | Pass | Warn |
| kaizen-codebase | Pass | Pass | Warn |

The sample covers 20 of 46 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 5,850 combined installs across 46 indexed listings; 1 GitHub star; no license; last pushed 2026-11-29. Counts drift over time.
- Security verdicts cover only 20 of 46 listings; dispatch-new-session carries two Fail cells (Gen Agent Trust Hub and Snyk) and daily-recap carries one Snyk Fail, with 13 Warn cells across the sample.
- The repository ships no README (raw README.md returns 404), so upstream install and usage prose is unavailable.
- The repo has no LICENSE file, so there is no stated reuse license.
- One GitHub star and a single-owner repo means there is little community validation behind these skills; audit each SKILL.md before adopting it.

## Related

- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)
- [Odyssey4Me Agent Skills - Workspace and Git Suite Setup](/hermes/skills/catalog/odyssey4me-agent-skills-setup)
- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single skill (for example recommit) first, then add review-fix and setup-github-labels as your git loop solidifies.
- recommit is safe to run before every review or merge since it reshapes history without changing the final committed tree.
- The suite is README-less, so read each SKILL.md directly on the `main` branch before relying on a skill in production.
- Treat dispatch-new-session and daily-recap with care: both carry Fail verdicts in this snapshot, so re-check their skills.sh security pages first.
- Pair process-prs and process-issues to batch triage incoming pull requests and issues.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

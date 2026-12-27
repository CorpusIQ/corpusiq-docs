---
title: "rstack - Evidence-Driven Agent Development Stack"
description: "michaelshimeles/rstack: 3.2K combined installs across 7 listings; skills and an AGENTS.md workflow for isolation, evidence and reviewed PRs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/michaelshimeles-rstack-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "agent workflow", "code review", "evidence", "greptile"]
---

# rstack - Setup Guide

**Source:** [michaelshimeles/rstack](https://www.skills.sh/michaelshimeles/rstack) via skills.sh - 3.2K combined installs across 7 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 1,661 stars, no LICENSE file, `main` branch, last pushed 2026-12-24, one skill per top-level folder (`<skill>/SKILL.md` with scripts and references) plus an `AGENTS.md` workflow file, 34 files.
**Category:** Agent development workflow (Git worktrees, service layer, evidence, PR review)
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 15 Pass, 4 Warn, 2 Fail.

rstack is a developer agent stack from michaelshimeles: seven agent skills plus an `AGENTS.md` workflow that tells a coding agent how to take a change from a clean branch to a reviewed pull request. The skills cover worktree isolation, service-layer architecture, evidence-driven testing, before/after screenshots, AI-tell removal, and Greptile review loops, and are written for Claude Code, Cursor, Codex and other agents that load `SKILL.md` folders.

The workflow is a chain: isolate the edit in a Git worktree, follow the project's existing architecture (or the service-layer default), prove each runtime change with recorded evidence, then ship a PR with before/after proof and Greptile review until the change scores 5/5. Read-only reviews skip the whole chain, and small documentation edits get an isolated branch with content checks only.

## Installation

Install all seven skills with the skills CLI, or one skill by name:

```bash
npx skills add michaelshimeles/rstack
npx skills add michaelshimeles/rstack --skill new-feature
```

The `stageshow` skill is external and lives in benjitaylor/skills rather than this repo; install it with `npx skills add benjitaylor/skills --skill stageshow`. Useful flags: `--list` shows skills without installing, `-s <name>` picks skills, `-a <agent>` picks an agent, and `-g` installs at user level. To install by hand, clone the repo and copy the skill folders into your agent's skills directory. The workflow itself lives in `AGENTS.md`: copy it into the repo root the agent will work in and replace its checks section with that repo's checks.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| code-structure | 585 | Extract shared operations into a service layer and decide what belongs in actions vs shared services. |
| evidence-driven-testing | 507 | Record visual proof while testing UI behavior with an annotated recording, headless captures and measured output. |
| before-and-after | 465 | Capture before and after screenshots of pages or elements and output a PR-ready markdown table. |
| new-feature | 457 | Isolate repository edits in a Git worktree before starting a feature, fix or documentation change. |
| unslop | 442 | Cut AI tells from text an agent writes or edits for people before committing, posting or sending. |
| greploop | 366 | Address Greptile feedback on a PR, MR or changelist through bounded review and fix cycles. |
| greploop-apps | 365 | Run the greploop workflow with the alternate @greptile-apps trigger when the normal trigger refuses a large PR. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The stack encodes the parts of shipping that agents most often skip: working on a clean worktree instead of `main`, respecting the project's existing architecture, and proving a change actually fixed the problem. For a builder wiring a Hermes agent into a codebase, these are the exact behaviors that keep a long-running agent from polluting shared branches or opening PRs nobody can review.

Evidence-driven testing is the standout: it records the failure before the fix and the success after, for UI changes and for non-UI changes with measured output pairs. That turns "it works now" into something a reviewer can verify without rerunning the agent, which is the difference between a trustworthy agent and a chatty one.

The Greptile loop closes the loop on review: the agent keeps iterating until the current commit scores 5/5 with no unresolved actionable findings, or hits an iteration cap, and reports the real score rather than claiming success. For teams that already run Greptile, this makes the agent converge on reviewable code instead of stopping at "PR opened."

## Usage

| You say | What happens |
|---|---|
| "Add a new export feature" | Loads new-feature, creates a worktree and branch from origin/main, then follows code-structure to place the logic. |
| "Prove this bug is fixed" | Loads evidence-driven-testing and records the failing behavior before the fix and the passing behavior after. |
| "Show me the UI change" | Loads before-and-after, captures both screenshots and pastes a PR-ready comparison table. |
| "Run Greptile on my PR" | Loads greploop and cycles through review and fix until the change hits 5/5 or the cap. |
| "Clean up my commit message" | Loads unslop and strips AI tells from the message and PR body before posting. |
| "Review this large PR" | Loads greploop-apps, which reruns the greploop workflow through the @greptile-apps trigger. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/michaelshimeles/rstack/main/code-structure/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/michaelshimeles/rstack/main/evidence-driven-testing/SKILL.md | head -5
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| code-structure | Pass | Pass | Pass |
| evidence-driven-testing | Pass | Pass | Warn |
| before-and-after | Pass | Pass | Fail |
| new-feature | Pass | Pass | Fail |
| unslop | Pass | Pass | Pass |
| greploop | Pass | Pass | Warn |
| greploop-apps | Warn | Pass | Warn |

The sample covers all 7 indexed listings, with 15 Pass, 4 Warn and 2 Fail across the three scanners. The two Fail cells land in before-and-after and new-feature (both Snyk), and greploop-apps carries a Warn on the Gen Agent Trust Hub scanner. Review the Snyk findings for those skills before relying on them in production.

## Limitations

- Snapshot data, verified 2026-12-27: 3,187 combined installs across 7 indexed listings; 1,661 GitHub stars; no LICENSE file; last pushed 2026-12-24. Counts drift over time.
- The repo has no top-level license file; only the vendored skills ship one (before-and-after is PolyForm Shield, greploop and unslop are MIT).
- evidence-driven-testing needs Python 3 and ffmpeg with libx264 and the ass filter; the Playwright headless helper needs Node 20+.
- greploop needs Greptile installed on the repo and an authenticated gh, glab or p4; it records each trigger and rejects stale checks.
- greploop-apps has no implementation of its own and only works with greploop installed beside it.
- The `stageshow` skill is listed in the README but lives in benjitaylor/skills, not this repo.

## Related

- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup)
- [Old Coder - Evidence-First Development Setup](/hermes/skills/catalog/amazingang-old-coder-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Copy AGENTS.md into each repo the agent works in and swap in that repo's checks; Claude Code needs a CLAUDE.md containing `@AGENTS.md`.
- Approve the worktree and branch before any edit; never let the agent build on `main`.
- Pair evidence-driven-testing with every runtime change so reviewers can verify the fix without rerunning the agent.
- Run unslop over the PR title and body before posting; it targets the AI tells reviewers notice first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Gil Skills - Engineering Workflow Suite Setup"
description: "gil-1/skills: 3.0K combined installs across 14 listings; workflow skills for ticket delivery, review loops, and codebase audits in large repos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gil-1-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "codex", "code review", "ticket delivery"]
---

# Gil Skills - Setup Guide

**Source:** [gil-1/skills](https://www.skills.sh/gil-1/skills) via skills.sh - 3.0K combined installs across 14 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-21, skills under `skills/engineering/` plus internal skills under `skills/in-progress/`, 57 files.
**Category:** Engineering workflow / Codex and Claude Code (ticket delivery, review loops, cleanup audits, architecture reports)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 35 Pass, 6 Warn, 1 Fail.

Gil Skills composes Matt Pocock's engineering skills into focused loops for managing large codebases: ticket delivery, review and fix passes, Codex PR review handling, project structure audits, cleanup audits, and architecture reports.

The repo installs through its own updater rather than the skills CLI: `npm run skills:update` synchronizes the published Matt Pocock, Gil, and Lavish skills into a shared `~/.agents/skills` cache and links them into Claude Code, Codex, and OpenCode. That means the indexed set can outrun the repo tree, which matters when reading the install counts.

## Installation

Clone and run the updater:

```bash
git clone https://github.com/Gil-1/skills.git
cd skills
npm run skills:update
```

Preview the exact plan with `npm run skills:update:dry-run`. For local development, `npm run link` installs the Matt Pocock dependencies first and then links this repo's skills for all detected agents. The README carries no `npx skills add` line; `npx skills add gil-1/skills` is the skills.sh listing command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| project-folder-structure | 402 | Audit and improve project or workspace organization with constraint-first structure rules. |
| codebase-cleanup-audit | 398 | Map legacy, unused, duplicate, stale and overcomplicated pieces before cleanup. |
| project-architecture-report | 380 | Create a standalone HTML report mapping structure, flows, dependencies, risks and gaps. |
| codex-pr-review | 377 | Run Codex validation on an existing PR and loop until it approves, blocks, or times out. |
| review-fix | 373 | Review code changes and fix actionable findings, then verify the result. |
| handle-tickets | 359 | Orchestrate implementation-ready tickets through review, Codex validation and PR publication. |
| codex-local-review | 349 | Apply Codex's P0-P3 review rubric to local changes read-only, with prioritized findings. |
| state-machine-sweep | 92 | Find all implicit state machines in an app and make the best decision for each. |
| clean-tests | 70 | Sort tests into echo, coupled, duplicate or needed, keeping only those that catch a distinct bug. |
| clean-comments | 70 | Sort code comments, delete or move each to an ADR, and ban new ones with a lint rule. |
| clean-adrs | 70 | Check every ADR against the code and the other ADRs, then delete, merge or rewrite each. |
| prd-to-prod-autopilot | 33 | Indexed listing with no counterpart in the current tree; pulled in by the repo updater. |
| architecture-autopilot | 24 | Indexed listing with no counterpart in the current tree; pulled in by the repo updater. |
| worktree-pr-review | 9 | Indexed listing with no counterpart in the current tree; pulled in by the repo updater. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The value here is composition: instead of hand-wiring a review loop, Gil Skills packages the whole sequence (ticket in, code out, reviewed, merged) as one skill per stage, built on top of Matt Pocock's primitives. A Hermes agent can load the one stage it is stuck on rather than re-deriving the workflow.

The cleanup family (clean-tests, clean-comments, clean-adrs) is a genuine differentiator: each skill sorts items into explicit categories and acts on each, which is a disciplined way to prune a legacy codebase without guessing.

The updater design is also instructive for builders: it pins a tested skills CLI version, installs from three sources, and removes skills a source no longer publishes while leaving other agents' skills alone, so a maintained skill set stays reproducible.

## Usage

| You say | What happens |
|---|---|
| "Deliver these tickets" | Loads handle-tickets and runs tickets through review, Codex validation and PR publication. |
| "Review and fix this branch" | Loads review-fix, reviews the change and repairs actionable findings. |
| "Wait for Codex review on this PR" | Loads codex-pr-review and loops until Codex approves, blocks, or times out. |
| "Map this codebase" | Loads project-architecture-report and produces a standalone HTML report. |
| "Clean up my tests" | Loads clean-tests and removes tests that do not catch a distinct real bug. |
| "Dedupe these ADRs" | Loads clean-adrs and merges or deletes decisions that are stale or obvious. |
| "Review my local changes" | Loads codex-local-review and returns prioritized P0-P3 findings without editing. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Gil-1/skills/main/skills/engineering/review-fix/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Gil-1/skills/main/skills/engineering/project-folder-structure/SKILL.md | head -12
```

After cloning, run `npm run skills:update:dry-run` to preview the plan, and read a SKILL.md frontmatter `description` to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| project-folder-structure | Pass | Pass | Pass |
| codebase-cleanup-audit | Pass | Pass | Warn |
| project-architecture-report | Pass | Pass | Pass |
| codex-pr-review | Pass | Pass | Warn |
| review-fix | Pass | Pass | Pass |
| handle-tickets | Pass | Warn | Warn |
| codex-local-review | Pass | Pass | Pass |
| state-machine-sweep | Pass | Pass | Pass |
| clean-tests | Pass | Pass | Fail |
| clean-comments | Pass | Pass | Pass |
| clean-adrs | Pass | Pass | Pass |
| prd-to-prod-autopilot | Pass | Warn | Pass |
| architecture-autopilot | Pass | Warn | Pass |
| worktree-pr-review | Pass | Pass | Pass |

The sample covers all 14 indexed listings. One skill (clean-tests) carries a Snyk Fail and six carry Warns; every skill passes Gen Agent Trust Hub. These are prompt-and-workflow skills with no installable dependencies, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 3,006 combined installs across 14 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-21. Counts drift over time.
- The repository has no LICENSE file.
- Three indexed listings (prd-to-prod-autopilot, architecture-autopilot, worktree-pr-review) have no counterpart in the current `skills/` tree; the README's updater pulls them from upstream Matt Pocock and Lavish sources.
- Installation runs a custom updater rather than the skills CLI, and it also installs upstream Matt Pocock and Lavish skills into the shared cache.
- Skills under `skills/in-progress/` are internal and are not included in the updater.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [difit - Local Diff Viewer and Review Skills](/hermes/skills/catalog/difit-diff-review-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Stark AI Agent Skills - Engineering Workflow Kit](/hermes/skills/catalog/stark-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npm run skills:update:dry-run` first to preview exactly what the updater will change.
- Install and authenticate the GitHub CLI before using codex-pr-review or PR publishing.
- Run `/setup-matt-pocock-skills` once per project for the Matt Pocock dependency workflows.
- Use review-fix for a fix-and-verify pass, and codex-pr-review for waiting on automated Codex review.
- Keep `skills/in-progress/` out of production; those skills are excluded from the updater.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

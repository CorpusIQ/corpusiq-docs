---
title: "CoBrew Skills - Standardized Coding Workflow Setup"
description: "buiducnhat/cobrew: 4.3K combined installs across 17 listings; standardized workflow skills that plan, build, fix and review code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/buiducnhat-cobrew-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "planning", "code review"]
---

# CoBrew Skills - Setup Guide

**Source:** [buiducnhat/cobrew](https://www.skills.sh/buiducnhat/cobrew) via skills.sh - 4.3K combined installs across 17 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 49 stars, no LICENSE file, `main` branch, last pushed 2026-07-06, workflow skills under `plugins/cobrew/skills/` with Codex and Claude Code plugin manifests (41 files).
**Category:** Coding workflow / planning and review skills
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 49 Pass, 1 Warn, 1 Fail.

CoBrew installs standardized AI workflow skills for coding agents. It ships the same skills through two paths: plugin bundles for Codex and Claude Code, and a direct skills CLI install for every other agent. The README documents ten workflow skills (ask, fix, review, brainstorm, docs, execute-plan, git-commit, quick-implement, visualize and write-plan) and gives recommended sequences that chain them together.

The skills.sh index lists 17 entries with a combined 4,346 installs. Nine of those have a directory in the current plugin tree; the other eight (bootstrap, git-commit, and the as-* and cb-* variants) carry install counts but no counterpart directory in the tree. The core loop is brainstorm to write-plan to execute-plan for ambiguous or high-risk work, and quick-implement or fix for small or broken tasks.

## Installation

The README offers three install paths. The plugin marketplaces are recommended for Codex and Claude Code:

```bash
codex plugin marketplace add buiducnhat/cobrew
```

```bash
claude plugin marketplace add buiducnhat/cobrew
```

Inside an interactive Claude Code session the same marketplace add is a slash command: `/plugin marketplace add buiducnhat/cobrew`.

For other agents, install the skills directly with the skills CLI:

```bash
npx skills add buiducnhat/cobrew
```

Requirements are Node.js 18+ and network access for the plugin marketplace or skills CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| brainstorm | 632 | Collaborative discovery and design framing for ambiguous or high-risk work. |
| execute-plan | 565 | Execute an approved plan exactly, with resumable phase checklists and verification checkpoints. |
| write-plan | 531 | Create execution-ready implementation plans for complex or high-risk changes. |
| docs | 503 | Create or refresh project documentation in docs/ synced to the codebase. |
| quick-implement | 443 | Rapid implementation for small, low-risk, well-defined changes. |
| ask | 308 | Structured clarification and requirements gathering before any action. |
| fix | 284 | Diagnose and fix bugs with root-cause analysis and verification. |
| review | 283 | Review uncommitted git changes into a report with severity levels and a verdict. |
| bootstrap | 191 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |
| as-fix | 134 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |
| as-review | 130 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |
| git-commit | 128 | Conventional commit messages from staged or unstaged changes (README); no directory in the current tree. |
| as-ask | 128 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |
| visualize | 68 | Create source-adjacent HTML visualizations for docs, plans, charts and Mermaid diagrams. |
| cb-review | 6 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |
| cb-fix | 6 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |
| cb-ask | 6 | Listed on skills.sh with no directory in the current plugins/cobrew/skills/ tree. |

No indexed listings fall below the threshold; all 17 appear above.

## Why This Matters for Hermes Agents

CoBrew packages a planning discipline that coding agents otherwise improvise. It codifies the brainstorm, plan and execute loop that turns an ambiguous ask into a phased, resumable plan with verification checkpoints, then hands that plan to a fresh context for execution. The transferable pieces are the phase checklist and the summary and report templates that track status across a long implementation.

The review and fix skills close the loop with severity-scored reports and root-cause fixes, while docs and visualize keep the codebase and its plans legible. For a builder wiring Hermes into a repository workflow, the recommended sequences (brainstorm to write-plan to execute-plan; quick-implement for small changes; fix for concrete errors) are a sound default for how an agent should route work by risk. Just note the index-vs-tree drift: eight listings carry install counts but no directory in the current tree, so confirm what you are actually installing.

## Usage

| You say | What happens |
|---|---|
| "Plan the migration to JWT auth" | write-plan writes phased plan files under docs/.plans/ and tells you to clear and run execute-plan. |
| "Brainstorm dark mode support" | brainstorm collects requirements and writes a design brief under docs/.brainstorms/. |
| "/fix TypeError at checkout.ts:42" | fix diagnoses the root cause, applies and verifies a patch, or routes to write-plan if scope grows. |
| "/review" | review reads uncommitted changes and returns a severity-scored report with an approval verdict. |
| "/docs" | docs creates or refreshes documentation under docs/ synced to the current codebase. |
| "/visualize docs/.plans/x/SUMMARY.md" | visualize renders the plan as a source-adjacent HTML diagram. |
| "Add a tooltip to the submit button" | quick-implement applies the small change directly without a formal plan. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/buiducnhat/cobrew/main/plugins/cobrew/skills/review/SKILL.md | head -12
```

Confirm the skill layout before install: the nine in-tree skills live at `plugins/cobrew/skills/<name>/SKILL.md`, with the Codex and Claude Code manifests at `plugins/cobrew/.codex-plugin/plugin.json` and `plugins/cobrew/.claude-plugin/plugin.json`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| brainstorm | Pass | Pass | Pass |
| execute-plan | Pass | Pass | Pass |
| write-plan | Pass | Pass | Pass |
| docs | Pass | Pass | Pass |
| quick-implement | Pass | Pass | Pass |
| ask | Pass | Pass | Pass |
| fix | Pass | Pass | Pass |
| review | Pass | Pass | Pass |
| bootstrap | Pass | Pass | Pass |
| as-fix | Pass | Pass | Pass |
| as-review | Pass | Pass | Pass |
| git-commit | Pass | Pass | Pass |
| as-ask | Pass | Pass | Pass |
| visualize | Pass | Pass | Warn |
| cb-review | Pass | Pass | Fail |
| cb-fix | Pass | Pass | Pass |
| cb-ask | Pass | Pass | Pass |

The sample covers all 17 indexed listings. Every scanner cell passes except visualize (Snyk Warn) and cb-review (Snyk Fail). The repository ships no LICENSE file, so treat it as community code and review the skill content before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 4,346 combined installs across 17 indexed listings; 49 GitHub stars; no LICENSE file; last pushed 2026-07-06. Counts drift over time.
- The skills.sh index outruns the tree: bootstrap, git-commit and the as-* and cb-* variants carry install counts but no directory under plugins/cobrew/skills/ in the current tree.
- The README documents ten first-party skills, but the current tree holds nine directories; git-commit is documented without a directory.
- cb-review carries a Snyk Fail and visualize a Snyk Warn; the repository also ships no LICENSE file.
- There is no separate root skills/ source tree; the plugin bundle is checked in directly under plugins/cobrew/.

## Related

- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Stark AI Agent Skills - Engineering Workflow Kit](/hermes/skills/catalog/stark-ai-agent-skills-setup)
- [Wkentaro Agent Skills - GitHub and Review Workflow Setup](/hermes/skills/catalog/wkentaro-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Chain brainstorm, write-plan and execute-plan for ambiguous work; run execute-plan in a fresh context as the README recommends.
- Use quick-implement only for narrow, low-risk changes and escalate to write-plan when scope or risk grows.
- Use fix for concrete errors and let it escalate to write-plan for complex bugs.
- Keep visualize for turning dense plans and markdown into shareable HTML diagrams.
- Confirm a listing exists under plugins/cobrew/skills/ before assuming an indexed name maps to a directory.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Workflow Skills - Agent Workflow Skills Setup"
description: "klausborges/workflow-skills: 1.8K combined installs across 17 listings; workflow skills for planning, implementation, review and git."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/klausborges-workflow-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "planning", "code review"]
---

# Workflow Skills - Setup Guide

**Source:** [klausborges/workflow-skills](https://www.skills.sh/klausborges/workflow-skills) via skills.sh - 1.8K combined installs across 17 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-11-20, one skill per folder (`skills/<name>/SKILL.md` with a `skill.toml` and generated references), 89 files.
**Category:** Agent workflow skills for planning, implementation, review, diagnosis, codebase explanation, handoffs and git
**Quality Tier:** 🟡 Yellow. 17 of 17 sampled skills, 3 scanners each: 49 Pass, 2 Warn, 0 Fail.

klausborges/workflow-skills is a personal set of agent workflow skills for planning, implementation, review, the lean pass, diagnosis, codebase explanation, handoffs, UI design and git. The README calls it "mostly a set of rails i kept wanting back", inspired by matt pocock's skills, superpowers and vercel labs skills, and built to work with the skills CLI.

The collection is designed to load small: each skill ships a SKILL.md plus generated references, and shared conventions live in `skills/_shared/` and are copied into each skill's `references/` directory so skills stay installable on their own. The repo is a Rust workspace for validation, but installed skills do not require Rust.

## Installation

Install the whole collection for Claude Code and Codex:

```bash
npx skills add klausborges/workflow-skills --skill '*' -a claude-code codex -y
```

Install one skill by name:

```bash
npx skills add klausborges/workflow-skills --skill plan-work -a claude-code codex -y
```

The README also documents local install via `mise run install` and `npx skills add . --list` for working from a checkout.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| explain-codebase | 128 | Map how an unfamiliar code area works, read-only. |
| improve-architecture | 116 | Run the lean pass and owner-requested simplifications. |
| plan-work | 115 | Write plans of decisions, phases and a gate, plus throwaway probes. |
| diagnose-issue | 115 | Find the cause of a bug or failing test, read-only unless a fix is authorized. |
| review-work | 114 | Read-only review of plans, changes and stacks. |
| write-handoff | 113 | Write lane briefs, handoffs, compaction prompts and night-shift reports. |
| use-workflow | 113 | Explain the work loop, its routes and how to use these skills. |
| plan-prototype | 113 | Build the smallest throwaway prototype needed to answer a planning question. |
| implement-work | 113 | Execute a decided brief, red before green. |
| git-conventions | 112 | Apply remotes, commits, PRs and stacks, worktrees from creation to removal. |
| explain-workflow | 112 | Explain how to invoke the workflow skills for a concrete situation. |
| coding-standards | 112 | Apply design, test and evidence standards to a change. |
| simplify-work | 111 | Simplify a bounded code or documentation area without changing behavior. |
| commit-work | 111 | Write a conventional commit message from the diff and commit when asked. |
| manage-worktrees | 110 | Create, reuse and remove git worktrees for isolated checkouts. |
| manage-pr | 110 | Open and update PRs and gh stacks, and restack after a merge. |

The remaining 1 indexed listing is design-ui (1 install), which sets design tokens and a core component set before screens.

## Why This Matters for Hermes Agents

Workflow discipline is what turns a capable agent into a predictable one. These skills encode a small planning-to-handoff loop: plan the decisions first, implement red before green, review read-only, and hand off with a written record. A Hermes agent that loads them gets a consistent route through a task instead of improvising one per session.

The skills stay deliberately small, and the README ships token-count comparisons against matt pocock's skills and superpowers to make the point: each skill loads only its own SKILL.md plus packaged references, so you can keep a full workflow stack without a heavy context budget.

For multi-session or multi-agent work, the handoff and git skills are the useful core: write-handoff produces lane briefs and compaction prompts, while commit-work, manage-pr and manage-worktrees cover the git mechanics that often get skipped under time pressure.

## Usage

| You say | What happens |
|---|---|
| "How do I use the workflow skills for this task?" | Loads use-workflow and explains the next prompt to run, without starting work. |
| "Use plan-work to plan this feature" | Loads plan-work and writes a plan of decisions, phases and a gate. |
| "Implement this brief" | Loads implement-work and executes the brief red before green. |
| "Explain how this code path works" | Loads explain-codebase and maps the code area read-only. |
| "Diagnose this failing test" | Loads diagnose-issue and finds the cause without fixing it. |
| "Review this change" | Loads review-work and does a read-only review of the change. |
| "Run a lean pass on this stack" | Loads improve-architecture and proposes simplifications. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/klausborges/workflow-skills/main/skills/plan-work/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/klausborges/workflow-skills/main/skills/review-work/SKILL.md | head -8
```

After installing, confirm the skill folders appear in the agent's skills directory and read each SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| explain-codebase | Pass | Pass | Pass |
| improve-architecture | Pass | Pass | Pass |
| plan-work | Pass | Pass | Pass |
| diagnose-issue | Pass | Pass | Pass |
| review-work | Pass | Pass | Warn |
| write-handoff | Pass | Pass | Pass |
| use-workflow | Pass | Pass | Pass |
| plan-prototype | Pass | Pass | Pass |
| implement-work | Pass | Pass | Warn |
| git-conventions | Pass | Pass | Pass |
| explain-workflow | Pass | Pass | Pass |
| coding-standards | Pass | Pass | Pass |
| simplify-work | Pass | Pass | Pass |
| commit-work | Pass | Pass | Pass |
| manage-worktrees | Pass | Pass | Pass |
| manage-pr | Pass | Pass | Pass |
| design-ui | Pass | Pass | Pass |

The sample covers 17 of 17 indexed listings, with 49 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land in review-work and implement-work, both on the Snyk scanner. All 17 listings were sampled, so the security picture here is complete.

## Limitations

- Snapshot data, verified 2026-12-26: 1,819 combined installs across 17 indexed listings; 1 GitHub star; MIT; last pushed 2026-11-20. Counts drift over time.
- Six indexed listings (plan-prototype, explain-workflow, simplify-work, commit-work, manage-worktrees, manage-pr) have no counterpart in the current tree; they were consolidated into git-conventions, use-workflow, plan-work and improve-architecture in October 2026 refactors.
- design-ui sits at 1 install, far below the rest of the collection, and is the only listing below the 110-install table cutoff.
- Shared references are generated into each skill's references/ directory, so standalone installs carry some duplication.
- Local validation needs Rust and mise; installed skills do not, but the repo tooling assumes a mise-managed environment.

## Related

- [Research-Plan-Implement Skills - Agent Workflow Setup](/hermes/skills/catalog/maibornwolff-acf-research-plan-implement-skills-setup)
- [Swain Skills - Spec-Driven AI Project Governance Setup](/hermes/skills/catalog/cristoslc-swain-setup)
- [Filip Stack - Agent Workflow Skills Setup](/hermes/skills/catalog/filipgutica-filip-stack-setup)
- [Hyfdev Skills - Adversarial Review and Dev Workflows Setup](/hermes/skills/catalog/hyfdev-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with use-workflow: it is the router that explains which skill to reach for next.
- Be explicit when the agent does not pick up the workflow: "use plan-work to plan this feature".
- Use write-handoff for anything that moves between sessions, lanes or people.
- Fork the repo if your planning or review language differs, and rewrite the shared references instead of the skills.
- Installed skills need no Rust, so skip the repo tooling unless you are validating changes locally.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

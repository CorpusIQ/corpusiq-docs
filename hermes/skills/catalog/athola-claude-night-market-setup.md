---
title: "Claude Night Market - Claude Code Plugin Marketplace Setup"
description: "Setup guide for athola/claude-night-market: 11.5K combined installs across 96 listings; a Claude Code plugin marketplace for git, PR, and review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/athola-claude-night-market/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "plugins", "code review"]
---

# Claude Night Market - Setup Guide

**Source:** [athola/claude-night-market](https://www.skills.sh/athola/claude-night-market) via skills.sh - 11.5K combined installs across 96 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 358 stars, MIT license, `master` branch, last pushed 2026-12-12. 23 plugins across four layers, shipping 199 skills, 134 commands, and 57 agents.

**Category:** Claude Code plugin marketplace (git workflows, code review, spec-driven development, TDD hooks)

**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 53 Pass, 3 Warn, 4 Fail.

Claude Night Market is a plugin marketplace for Claude Code: you install only the plugins you need to run git workflows, code review, spec-driven development, and autonomous agents from inside a Claude Code session. The 23 plugins sit in four layers. Foundation holds leyline (auth, quotas, error patterns, trust verification), sanctum (git, commits, PR prep, sessions), and imbue (TDD enforcement, proof-of-work, scope guarding). Utility holds conserve (context and token optimization), conjure (delegation to external model CLIs), hookify (a behavioral rules engine), egregore (autonomous agent orchestration), herald (notifications), and oracle (local ML inference). Domain holds the day-to-day plugins: pensive (code and architecture review), attune (project lifecycle), spec-kit (spec-driven development), parseltongue (Python), minister (GitHub issues and DORA metrics), memory-palace (knowledge organization), archetypes (architecture paradigms), gauntlet (codebase learning), phantom (computer use), scribe (documentation and slop detection), scry (recordings), tome (research), and cartograph (codebase visualization). Meta holds abstract (skill authoring, hook development, and evaluation).

The 96 listings indexed on skills.sh span TDD enforcement hooks, git and PR workflows, spec-driven development, code review, documentation and AI-slop detection, project lifecycle, maintenance automation, context optimization, research, and multi-LLM delegation. It ships 199 skills, 134 commands, and 57 agents, and requires Claude Code 2.1.16+ with Python 3.9+ for hooks.

## Installation

```bash
# Add the marketplace, then install the plugins you want
/plugin marketplace add athola/claude-night-market
/plugin install sanctum@claude-night-market    # Git workflows
/plugin install pensive@claude-night-market    # Code review
/plugin install spec-kit@claude-night-market   # Spec-driven dev
```

Run `claude --init-only` once after installing: it runs the plugins' Setup hooks, then exits. Updates are not automatic for third-party marketplaces. Requires Claude Code 2.1.16+ and Python 3.9+ for hooks. If the Skill tool is unavailable, read skill files directly at `plugins/{plugin}/skills/{skill-name}/SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| project-planning | 255 | Convert a specification into a phased, dependency-ordered implementation plan. |
| slop-detector | 185 | Detect AI-generated writing patterns in prose before publishing docs. |
| code-quality-principles | 185 | Apply KISS, YAGNI, and SOLID principles when refactoring or reviewing code. |
| bloat-detector | 166 | Detect codebase bloat via dead code, duplication, complexity, and doc-bloat scans. |
| doc-generator | 163 | Generate or remediate documentation with human-quality writing. |
| project-brainstorming | 162 | Guide project ideation via Socratic questioning to produce a validated brief. |
| shell-review | 150 | Audit shell scripts for correctness, safety, and portability. |
| rigorous-reasoning | 149 | Apply an anti-sycophancy checklist to override agreement bias. |
| project-specification | 144 | Transform project briefs into testable specifications with user stories and acceptance criteria. |
| delegation-core | 140 | Delegate execution to external CLIs (Gemini, Qwen, MiniMax, GLM, Muse, Codex, OpenCode, Glimmer). |
| war-room | 138 | Convene a multi-LLM expert panel to pressure-test hard-to-reverse decisions. |
| skills-eval | 138 | Evaluate Claude skill quality through auditing and review. |
| computer-control | 133 | Automate desktop GUI workflows through the computer use API with screenshots. |
| style-learner | 131 | Extract writing style patterns from exemplar text into a reusable profile. |
| memory-palace-architect | 131 | Design memory palace structures with spatial layouts and domain organization. |
| architecture-paradigm-modular-monolith | 130 | Modular monolith with enforced internal boundaries for service-level autonomy. |

The remaining 80 indexed listings range from 104 to 128 installs.

Three listing names differ from their skill or command names in the tree: war-room is the war-room-playbook skill, skills-eval is the skills-eval-playbook skill, and shell-review is a pensive command.

## Why This Matters for Hermes Agents

A Claude Code session is only as disciplined as the hooks and gates steering it. Night Market turns that into something installable: imbue blocks implementation writes that lack a failing test, hookify and conserve auto-approve safe commands while halting or warning on `rm -rf`, `git push --force`, and production-shaped targets, and conserve refuses reads on `.env`, `.netrc`, credential files, and SSH keys. For a Hermes agent working in a Claude Code environment, the value is a marketplace where you pull in one plugin at a time rather than adopting a whole opinionated stack, and where each plugin carries its own tests and docs. The review and spec plugins give the loop shape: attune walks a feature from brainstorm to specify to plan to execute, pensive runs multi-discipline code review, and spec-kit drives spec-driven development. Delegation plugins (conjure) fan out to external model CLIs under the credentials you configured, and the slop detectors keep docs free of AI-generated filler before they ship.

## Usage

| You say | What happens |
|---|---|
| "Add the Night Market marketplace" | `/plugin marketplace add athola/claude-night-market` registers the marketplace for installs. |
| "Install code review" | `/plugin install pensive@claude-night-market` installs the pensive plugin. |
| "Review this PR" | `/full-review` runs a multi-discipline review pass. |
| "Clean up the duplication" | `/refine-code` removes duplication and dead code. |
| "Prepare a pull request" | `/prepare-pr` runs quality gates and drafts a description. |
| "Catch me up" | `/catchup` rebuilds context from recent git history after a break. |
| "Pressure-test this decision" | `/attune:war-room` convenes the multi-LLM expert panel. |

## Verification

Add the marketplace and one plugin, run the init-only pass, then probe one shipped SKILL.md on the `master` branch before reviewing (returns 200):

```bash
/plugin marketplace add athola/claude-night-market
/plugin install pensive@claude-night-market
claude --init-only
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/athola/claude-night-market/master/plugins/attune/skills/project-planning/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

The sample covers 20 of the 96 indexed listings; the four Fail cells all fall on Snyk (bloat-detector, delegation-core, computer-control, precommit-setup).

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| project-planning | Pass | Pass | Pass |
| slop-detector | Pass | Pass | Pass |
| code-quality-principles | Pass | Pass | Pass |
| bloat-detector | Pass | Pass | Fail |
| doc-generator | Pass | Pass | Pass |
| project-brainstorming | Warn | Pass | Pass |
| shell-review | Pass | Pass | Pass |
| rigorous-reasoning | Pass | Pass | Pass |
| project-specification | Pass | Pass | Pass |
| delegation-core | Pass | Pass | Fail |
| war-room | Pass | Pass | Warn |
| skills-eval | Warn | Pass | Pass |
| computer-control | Pass | Pass | Fail |
| style-learner | Pass | Pass | Pass |
| memory-palace-architect | Pass | Pass | Pass |
| architecture-paradigm-modular-monolith | Pass | Pass | Pass |
| architecture-paradigms | Pass | Pass | Pass |
| response-compression | Pass | Pass | Pass |
| precommit-setup | Pass | Pass | Fail |
| methodology-curator | Pass | Pass | Pass |

## Limitations

- Snapshot data, verified December 12, 2026: 11,495 combined installs across 96 indexed listings; 358 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.
- The install index outruns the shipped skill set: 96 listings are indexed on skills.sh, but the What It Provides table above covers the 16 highest-install listings and the other 80 range from 104 to 128 installs.
- Listing names and tree names drift for a few entries: war-room indexes the war-room-playbook skill, skills-eval indexes skills-eval-playbook, and shell-review is a command rather than a SKILL.md.
- Only 20 of 96 listings were sampled for security verdicts; the other 76 have no published verdicts here.
- Requires Claude Code 2.1.16+ (higher for some plugins) and Python 3.9+ for hooks; updates are not automatic for third-party marketplaces.

## Related

- [DonnFelker Plugin Marketplace - Dev Workflow Skills Setup](/hermes/skills/catalog/donnfelker-plugin-marketplace-setup)
- [Majestic Marketplace - Archived Plugin Collection Setup](/hermes/skills/catalog/majestic-marketplace-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins you need; each installs independently and dependencies pull their shared runtime automatically.
- Run `claude --init-only` once after installing so the Setup hooks fire before your first task.
- Use `/attune:mission` to run a feature end to end through brainstorm, specify, plan, and execute phases.
- Review any plugin before installing: plugins run inside your session and can read or edit your repo, run shell commands, and call external services.
- Keep `master` in raw URLs: this repo's default branch is `master`, not `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Solatis Claude Config - Claude Code Workflow Setup"
description: "solatis/claude-config: 1.1K combined installs across 12 listings; Claude Code skills for planning, review and context hygiene in LLM-assisted coding."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/solatis-claude-config-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "planning", "code review", "context hygiene"]
---

# Solatis Claude Config - Setup Guide

**Source:** [solatis/claude-config](https://www.skills.sh/solatis/claude-config) via skills.sh - 1.1K combined installs across 12 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 915 stars, MIT license, `main` branch, last pushed 2026-12-23, skills in `skills/<name>/SKILL.md` folders each with a CLAUDE.md and README.md, plus agents, conventions and a Python planning library, 372 files.
**Category:** Claude Code workflow (planning, review cycles, context hygiene and cost-aware delegation)
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 26 Pass, 7 Warn, 0 Fail.

solatis/claude-config is the personal Claude Code workflow of a backend engineer, packaged as skills and conventions that force planning before execution, keep context focused, and catch mistakes before they compound. The suite is built on the observation that LLM-assisted code rots faster than hand-written code because the model does not know what it does not know.

The repository encodes four principles: context hygiene (just-in-time CLAUDE.md indexes plus README files for invisible knowledge), planning before execution, review cycles with quality gates, and cost-effective delegation to smaller models. The 12 indexed listings include 11 skills with counterparts in the current tree; solution-design carries an install count but no matching directory in the repository.

## Installation

The GitHub README installs by cloning the repository into the Claude Code configuration directory rather than via the skills CLI:

```bash
# Per-project
git clone https://github.com/solatis/claude-config .claude

# Global (new setup)
git clone https://github.com/solatis/claude-config ~/.claude

# Global (existing ~/.claude)
cd ~/.claude
git remote add workflow https://github.com/solatis/claude-config
git fetch workflow
git merge workflow/main --allow-unrelated-histories
```

The GitHub README carries no `npx skills add` line. The skills.sh listing command for installing it that way is `npx skills add solatis/claude-config`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codebase-analysis | 602 | Orchestrate codebase understanding and repository orientation. |
| problem-analysis | 220 | Root-cause investigation and problem analysis. |
| arxiv-to-md | 32 | Convert arXiv papers to LLM-consumable markdown. |
| decision-critic | 31 | Stress-test decisions and reasoning before committing. |
| cc-history | 27 | Analyze Claude Code conversation history files. |
| doc-sync | 25 | Synchronize docs across a repository. |
| deepthink | 24 | Structured reasoning for open-ended analytical questions. |
| incoherence | 23 | Detect and resolve incoherence between docs, code and specs. |
| refactor | 22 | Refactoring analysis, technical debt review and code quality. |
| planner | 22 | Interactive planning and execution for complex tasks. |
| prompt-engineer | 20 | Optimize prompts with explicit pattern attribution. |
| solution-design | 4 | No counterpart in the current skills/ tree; treat as an unverified listing. |

No indexed listings fall below the table cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

The central claim of this suite is that LLM-assisted code accumulates technical debt because the model cannot see what it is missing. The skills address that by forcing a plan to be written before execution, keeping each task's context minimal, and running every milestone through a review cycle before the next one starts.

For a Hermes agent, the transferable pieces are the discipline, not the specific tools: just-in-time context (small auto-loaded indexes plus on-demand detail), plans that survive a context reset, and quality gates that run at every stage. The planner and review skills model a small multi-agent loop where a technical writer checks clarity and a quality reviewer checks completeness before work is accepted.

## Usage

| You say | What happens |
|---|---|
| "Explore this codebase before I change it" | Loads codebase-analysis and maps the repository. |
| "Think through this trade-off" | Loads deepthink and reasons through the question with self-verification. |
| "Write a plan for this feature" | Loads planner and runs the plan through review cycles before execution. |
| "Root-cause this bug" | Loads problem-analysis and investigates the failure. |
| "Stress-test this decision" | Loads decision-critic and challenges the reasoning. |
| "Sync the docs after this refactor" | Loads doc-sync and reconciles the documentation. |
| "Review this refactor for debt" | Loads refactor and returns prioritized recommendations. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/solatis/claude-config/main/skills/codebase-analysis/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/solatis/claude-config/main/skills/problem-analysis/SKILL.md | head -8
```

After cloning, check the skills appear under `.claude/skills/` and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codebase-analysis | Pass | Warn | Pass |
| problem-analysis | Pass | Pass | Pass |
| arxiv-to-md | Warn | Warn | Warn |
| decision-critic | Warn | Pass | Pass |
| cc-history | Pass | Pass | Pass |
| doc-sync | Pass | Pass | Pass |
| deepthink | Pass | Warn | Pass |
| incoherence | Pass | Pass | Pass |
| refactor | Pass | Pass | Pass |
| planner | Pass | Pass | Pass |
| prompt-engineer | not parsed | not parsed | not parsed |
| solution-design | Warn | Pass | Pass |

The sample covers all 12 indexed listings with 26 Pass, 7 Warn and 0 Fail across the three scanners. arxiv-to-md carries Warn on all three scanners, and codebase-analysis, decision-critic, deepthink and solution-design carry one Warn each. prompt-engineer was not parsed by any scanner, so its verdicts are unknown.

## Limitations

- Snapshot data, verified 2026-12-29: 1,052 combined installs across 12 indexed listings; 915 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- solution-design carries an install count but has no matching directory in the current skills/ tree, so its behavior is unverified.
- The GitHub README installs by cloning into the Claude Code config directory; it carries no `npx skills add` line.
- The workflow is opinionated and written by a backend engineer; the author notes it is untested for frontend work.
- prompt-engineer's three scanners all returned "not parsed", so there is no sampled verdict for that skill.

## Related

- [Claude Settings - Claude Code Configuration Setup](/hermes/skills/catalog/jmsktm-claude-settings-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)
- [Claude Code Showcase - Project Config Skills Setup](/hermes/skills/catalog/chriswiles-claude-code-showcase-setup)
- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start non-trivial work with a plan written to a file; it survives a context reset and keeps the reasoning alive.
- Use codebase-analysis before proposing a solution on an unfamiliar repository.
- Reach for deepthink on open-ended analytical questions; save problem-analysis and decision-critic for clearly scoped questions.
- After cloning, the CLAUDE.md indexes load automatically; keep them small so context stays focused.
- Only install this into a real Claude Code setup; it is a workflow, not a drop-in library.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

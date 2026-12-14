---
title: "Desplega AI Toolbox - Agent Workflow Toolkit Setup"
description: "Setup guide for desplega-ai/ai-toolbox: 5.5K combined installs across 36 listings; research, planning, TDD and agent workflow tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/desplega-ai-toolbox-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "agent workflow", "research", "planning", "tdd"]
---

# Desplega AI Toolbox - Agent Workflow Toolkit Setup

**Source:** [desplega-ai/ai-toolbox](https://www.skills.sh/desplega-ai/ai-toolbox) via skills.sh - 5.5K combined installs across 36 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 38 stars, no LICENSE file, `main` branch, last pushed 2026-12-11. Catalog skills live under `cc-plugin/base/skills/<name>/SKILL.md` and `cc-plugin/file-review/skills/<name>/SKILL.md`, with plugins, hooks and agents in `cc-plugin/`.

**Category:** Agent workflow (research, planning, TDD and implementation)

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

desplega-ai/ai-toolbox is a monorepo of AI and developer tools built by desplega.ai and intended to be developed and used by agents. Each subdirectory is a standalone tool with its own README; the catalog skills concentrate in the cc-plugin Claude Code plugin, which bundles a base agentic coding pattern (research, plan, implement) plus file-review for inline comment review.

The 36 indexed listings span the full agent workflow loop: researching, planning, tdd-planning and implementing on the front, then qa, verifying, reviewing and a family of workflow skills (phase-running, step-running, v-planning, v-implementing). The suite is notable for covering the whole loop from one source rather than a single task.

## Installation

Any agent via the skills CLI:

```bash
npx skills add desplega-ai/ai-toolbox
```

Or a single skill:

```bash
npx skills add desplega-ai/ai-toolbox --skill researching
```

Claude Code via the plugin marketplace (from the repo README):

```
/plugin marketplace add desplega-ai/ai-toolbox
/plugin install desplega@desplega-ai-toolbox
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| researching | 329 | Comprehensive codebase research that documents the code as-is with parallel sub-agents and synthesized findings. |
| planning | 325 | Creating detailed technical plans through interactive research and iteration. |
| tdd-planning | 319 | Test-driven planning workflow for tdd-planning. |
| implementing | 314 | Executing approved technical plans phase by phase with verification checkpoints. |
| wts-expert | 306 | WTS expert workflow for wts-expert. |
| ask-user | 291 | Conventions for user questions: AskUserQuestion format, autonomy modes and when to open file-review. |
| improve-agents-md | 287 | Improving AGENTS.md files for improve-agents-md. |
| qa | 287 | Quality assurance workflow for qa. |
| brainstorming | 286 | Interactive idea exploration through Socratic Q&A into lightweight pre-PRD documents. |
| reviewing | 284 | Structured critique of research, plan and brainstorm documents. |
| learning | 284 | Compounding knowledge across projects and teams via tiered backends. |
| phase-running | 283 | Executing individual plan phases as background sub-agents. |
| verifying | 282 | Verification workflow for verifying. |
| questioning | 282 | Questioning workflow for questioning. |
| v-planning | 280 | V planning workflow for v-planning. |
| v-implementing | 280 | V implementation workflow for v-implementing. |
| step-running | 279 | Step execution workflow for step-running. |
| script-builder | 143 | Building scripts workflow for script-builder. |

The remaining 18 indexed listings range from 1 to 45 installs.

## Why This Matters for Hermes Agents

Agent workflow skills usually arrive piecemeal, and stitching research, planning, implementation and review together is manual. This monorepo ships the whole loop as one installable plugin, so an agent can move from "research this codebase" to "implement the plan" without re-discovering tooling at each step.

The base plugin maps cleanly to jobs: /desplega:research documents code, /desplega:create-plan produces a plan, and /desplega:implement-plan runs it. For a builder wiring an agent to a repo, that means one source covers the recurring phases instead of four.

The workflow skills (phase-running, step-running, v-planning, v-implementing) push plan execution into sub-agents and phases, which matters when context is the constraint on long implementation runs.

For operators, the suite also carries qa, verifying and reviewing, so quality checks live in the same catalog as the build steps, and file-review adds inline comment review for the handoff back to a human.

## Usage

| You say | What happens |
|---|---|
| "Research this codebase" | researching spawns parallel sub-agents to document the code as-is and synthesizes a research document. |
| "Create an implementation plan" | planning produces a detailed technical plan through interactive research and iteration. |
| "Implement this plan" | implementing executes the approved plan phase by phase with verification checkpoints. |
| "Ask the user a question" | ask-user applies the AskUserQuestion format and autonomy modes and decides when to open file-review. |
| "Brainstorm an idea" | brainstorming runs Socratic Q&A and writes a lightweight pre-PRD document that feeds research. |
| "Review my plan" | reviewing critiques the research, plan or brainstorm document for completeness and gaps. |
| "Run phase 3 of the plan" | phase-running executes that plan phase as a background sub-agent. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/desplega-ai/ai-toolbox/main/cc-plugin/base/skills/researching/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| researching | Pass | Pass | Warn |
| planning | Pass | Pass | Warn |
| tdd-planning | Pass | Pass | Pass |
| implementing | Pass | Pass | Warn |
| wts-expert | Pass | Pass | Pass |
| ask-user | Pass | Pass | Pass |
| improve-agents-md | Pass | Pass | Pass |
| qa | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Pass |
| reviewing | Pass | Pass | Pass |
| learning | Pass | Pass | Fail |
| phase-running | Pass | Pass | Pass |
| verifying | Pass | Pass | Pass |
| questioning | Pass | Pass | Warn |
| v-planning | Pass | Pass | Pass |
| v-implementing | Pass | Pass | Pass |
| step-running | Pass | Pass | Pass |
| script-builder | Warn | Pass | Pass |
| process-review | Pass | Pass | Pass |
| swarm-expert | Pass | Pass | Warn |

The sample covers 20 of 36 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 5,454 combined installs across 36 indexed listings; 38 GitHub stars; no LICENSE file; last pushed 2026-12-11. Counts drift over time.
- Security verdicts cover only 20 of 36 sampled listings; learning carries a Snyk Fail, researching, planning, implementing, questioning and swarm-expert carry Snyk Warns, and script-builder carries a Gen Agent Trust Hub Warn.
- The repository ships no LICENSE file, so reuse and redistribution terms are unclear.
- Ten of the 18 listed skills have no captured description in this snapshot, so their Use For cells are name-level rather than behavior-grounded.
- Install counts are thin (most skills sit in the low hundreds) and the repo has only 38 stars, so individual skills carry little independent community signal.

## Related

- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [TStack - Agentic Coding Workflow Skills](/hermes/skills/catalog/tstack-setup)
- [Odyssey4Me Agent Skills - Workspace and Git Suite Setup](/hermes/skills/catalog/odyssey4me-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The skills compose as a pipeline: researching, then planning, then implementing, then reviewing, matching the repo's /research, /create-plan and /implement-plan commands.
- For Claude Code, install the plugin via the marketplace (/plugin install desplega@desplega-ai-toolbox) to get the bundled hooks, agents and skills together.
- Only the cc-plugin skills are catalog listings; the other monorepo tools (ai-tracker, brain, cc-what, file-review) are standalone projects with their own READMEs.
- Start with researching and planning, then pull in qa and verifying as repeat quality jobs surface.
- The repo has no LICENSE file; confirm reuse terms with desplega.ai before vendoring the code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

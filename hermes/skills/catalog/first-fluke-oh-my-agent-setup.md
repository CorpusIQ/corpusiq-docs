---
title: "Oh My Agent (OMA) - Agent Team and Skill Suite Setup"
description: "first-fluke/oh-my-agent: 3.8K combined installs across 79 listings; specialist-role agent skills and team workflows for Claude Code, Codex and Cursor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/first-fluke-oh-my-agent-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "coding agents", "claude code", "codex"]
---

# Oh My Agent (OMA) - Setup Guide

**Source:** [first-fluke/oh-my-agent](https://www.skills.sh/first-fluke/oh-my-agent) via skills.sh - 3.8K combined installs across 79 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 1,558 stars, NOASSERTION license (the README badge shows MITNC-1.0), main branch, last pushed 2027-01-02, skills under `skills/` and `.agents/skills/` plus `.claude-plugin/` domain presets, 7,056 files.
**Category:** Multi-agent specialist-role skills and team workflows for coding agents
**Quality Tier:** 🟠 Orange. 20 of 79 sampled skills, 3 scanners each: 39 Pass, 10 Warn, 11 Fail.

oh-my-agent (oma) turns Claude Code, Codex CLI, Cursor and other coding agents into a team: a planner splits the work, engineers build in parallel, a reviewer checks the result and a debugger fixes the root cause. The suite ships specialist roles (PM, architect, backend, frontend, mobile, database and infra engineers, QA, refactor, docs and research) plus slash-command workflows and domain skills that load only when a task needs them.

The indexed listings cover the oma-* specialist skills and the wider team-workflow skills; skills.sh indexes 79 listings while the repository's own catalog is larger. Installation is a single curl script that sets up the oma CLI and the portable `.agents/` directory, or a global npm, bun or brew install.

## Installation

```bash
curl -fsSL https://raw.githubusercontent.com/first-fluke/oh-my-agent/main/apps/cli/install.sh | bash
```

The script installs bun if it is missing, installs the `oma` command globally (`bun install --global oh-my-agent`), then starts the interactive setup. You can also install directly with `npm install --global oh-my-agent` or `brew install oh-my-agent`, then pick a skill preset with `oma install --preset engineer` (or `researcher`, `marketing`). After setup, run `oma doctor` and open your agent to type `/oma-mode build a TODO app with login`.

To load one skill instead of the whole team, run `bunx skills use first-fluke/oh-my-agent@oma-qa` in the agent's terminal, swapping the skill name for the one you need.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| oma-qa | 119 | Review changes for correctness, security, accessibility and performance; bug fixes route to oma-debug. |
| oma-pm | 116 | Turn product requirements into scoped tasks with dependencies and acceptance criteria. |
| oma-debug | 111 | Diagnose a reproducible failure, fix its cause and verify the regression. |
| oma-backend | 111 | Implement server APIs, authentication and data access; schema and query tuning route to oma-db. |
| oma-frontend | 109 | Build web UI in React, Next.js or Angular: components, pages, styles, forms and state. |
| oma-db | 109 | Design schemas and migrations, tune queries, or plan vector retrieval and database work. |
| oma-design | 104 | Define or review a visual system, DESIGN.md or redesign direction: typography, layout, color, motion. |
| oma-architecture | 104 | Evaluate system boundaries and architectural tradeoffs, design reviews and ADRs. |
| oma-brainstorm | 103 | Explore goals, constraints and alternative approaches before choosing a design. |
| oma-dev-workflow | 101 | Configure dev tasks, git hooks, CI/CD and release automation. |
| oma-mobile | 100 | Implement Flutter, React Native, native Swift or native Kotlin Android apps. |
| oma-pdf | 98 | Extract PDF text, headings, tables and images into Markdown with opendataloader-pdf. |
| oma-tf-infra | 97 | Create or review Terraform infrastructure: cloud resources, IAM, networking and state. |
| oma-scm | 96 | Manage Git branches, merges, conflicts, commits and release baselines. |
| oma-recap | 94 | Summarize AI conversation histories for a date or period; daily work recaps. |
| oma-hwp | 94 | Read HWP, HWPX, HWPML, DOCX, XLSX and PPTX files into Markdown with kordoc; reads only. |

The remaining 63 indexed listings range from 1 to 93 installs.

## Why This Matters for Hermes Agents

A coding agent that tries to do everything in one pass produces long, unfocused work. The oma team splits the job by role, so a Hermes agent can hand planning to a PM, building to engineers and checking to a reviewer, the same way a human team would. Each specialist skill is small and task-scoped, which keeps the active skill list short and routing reliable.

The test gates matter for builders who run agents unattended: the reviewer checks the diff, the debugger reproduces and fixes the root cause, and work only moves on after the gate passes. That turns "the agent did something" into "the agent verified something", which is the property most agent deployments are missing.

For agents running locally, the no-key path is large: the domain skills for UI, APIs, schemas, Terraform, CI, security, git and observability load by themselves when a task names them, with no external service to sign up for.

## Usage

| You say | What happens |
|---|---|
| "Review this diff for bugs and missing checks" | Loads oma-qa and checks correctness, security, accessibility and performance, citing the affected lines. |
| "Turn this feature request into tasks" | Loads oma-pm and decomposes requirements into scoped tasks with dependencies and acceptance criteria. |
| "Reproduce this test failure and fix the cause" | Loads oma-debug, reproduces the failure, fixes the root cause and runs the affected checks. |
| "Build a TODO app with login" | The /oma-mode workflow splits the job across planner, engineers, reviewer and debugger. |
| "Summarize what I did today across tools" | Loads oma-recap and produces a dated cross-tool activity summary. |
| "Set up CI and git hooks for this repo" | Loads oma-dev-workflow and configures development tasks, hooks and release automation. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/first-fluke/oh-my-agent/main/skills/oma-qa/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/first-fluke/oh-my-agent/main/skills/oma-pm/SKILL.md | head -8
```

After installing, run `oma doctor` to confirm the skills are present and read a skill's SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| oma-qa | Pass | Pass | Warn |
| oma-pm | Pass | Pass | Warn |
| oma-debug | Pass | Pass | Fail |
| oma-backend | Pass | Pass | Fail |
| oma-frontend | Warn | Pass | Fail |
| oma-db | Pass | Pass | Warn |
| oma-design | Pass | Pass | Fail |
| oma-architecture | Pass | Pass | Warn |
| oma-brainstorm | Pass | Pass | Pass |
| oma-dev-workflow | Pass | Pass | Fail |
| oma-mobile | Pass | Pass | Pass |
| oma-pdf | Pass | Pass | Fail |
| oma-tf-infra | Pass | Pass | Fail |
| oma-scm | Pass | Pass | Warn |
| oma-recap | Pass | Pass | Warn |
| oma-hwp | Fail | Pass | Fail |
| oma-translation | Warn | Pass | Fail |
| oma-search | Pass | Pass | Warn |
| oma-observability | Pass | Pass | Warn |
| oma-image | Pass | Pass | Fail |

The sample covers 20 of 79 indexed listings, with 39 Pass, 10 Warn and 11 Fail across the three scanners. The 11 Fail cells land in oma-debug, oma-backend, oma-frontend, oma-design, oma-dev-workflow, oma-pdf, oma-tf-infra, oma-hwp, oma-translation and oma-image, on Snyk or the Gen Agent Trust Hub. The other 59 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 3,771 combined installs across 79 indexed listings; 1,558 GitHub stars; NOASSERTION; last pushed 2027-01-02. Counts drift over time.
- GitHub reports NOASSERTION while the README badge shows MITNC-1.0, a non-standard license; read the LICENSE file before commercial reuse.
- Only 20 of the 79 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills.sh index counts 79 listings while the repository's own catalog is larger, so the exact catalog size differs by source.
- The installer pre-selects the Aside browser MCP and AgentMemory and can register a git commit-msg hook; deselect them or set OMA_NO_AGENTMEMORY=1 if you do not want them.

## Related

- [Oh My ClaudeCode - Agent Workflow Suite Setup](/hermes/skills/catalog/oh-my-claudecode-setup)
- [Oh My Hermes (OMH) Suite - Multi-Agent Orchestration](/hermes/skills/catalog/oh-my-hermes-omh-suite-setup)
- [Oh My OpenAgent Skills - OmO Agent Workflow Suite](/hermes/skills/catalog/oh-my-openagent-setup)
- [The Claude Protocol - Multi-Agent Orchestration Setup](/hermes/skills/catalog/avivk5498-the-claude-protocol-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one preset at a time with `oma install --preset`; a short skill list loads faster and routes more reliably.
- Run `oma doctor` after setup; it shows installed skills and warns when hooks cannot find the `oma` command.
- Ask for the result, not the skill name; the oma planner picks the right roles and skills for the task.
- Start with a read-only task before team workflows; the first five minutes should not mutate the repository.
- Load a single skill with `bunx skills use first-fluke/oh-my-agent@oma-qa` for a scoped review without the full team.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

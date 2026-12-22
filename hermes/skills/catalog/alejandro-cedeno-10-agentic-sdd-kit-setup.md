---
title: "Agentic SDD Kit - Spec-Driven Development Harness Setup"
description: "alejandro-cedeno-10/agentic-sdd-kit: 0.8K combined installs across 6 listings; Spec-Driven Development harness with OpenSpec workflow and hooks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alejandro-cedeno-10-agentic-sdd-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "sdd", "openspec"]
---

# Agentic SDD Kit - Setup Guide

**Source:** [alejandro-cedeno-10/agentic-sdd-kit](https://www.skills.sh/alejandro-cedeno-10/agentic-sdd-kit) via skills.sh - 0.8K combined installs across 6 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-07-07, six skills under `plugins/sdd-harness/skills/<name>/SKILL.md` plus an agent, a command, hooks and a workflow (24 files).
**Category:** Spec-driven development / software engineering workflow
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 4 Warn, 0 Fail.

The Agentic SDD Kit is a project- and stack-agnostic Spec-Driven Development harness for Claude Code. It packages an OpenSpec feature-lifecycle dynamic workflow (route, clarify, validated spec, human approval gate, implement, validate, forced greptile review, signed PR) together with the six skills, an SDD enforcer subagent, and hooks that block code before an approved spec.

Nothing is tied to a specific company or repo: the kit auto-detects Python versus JS/TS tooling, delegates end-to-end evals to a per-project script, and takes every environment-specific value (trunk branch, GitHub account, reviewer) as an argument. The README carries no `npx skills` line; installation is via the Claude Code plugin marketplace or an interactive CLI installer that wires up the dependency plugins.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add alejandro-cedeno-10/agentic-sdd-kit
```

Just the harness plugin, one command via the built-in `claude` CLI:

```bash
claude plugin marketplace add alejandro-cedeno-10/agentic-sdd-kit
claude plugin install sdd-harness@agentic-sdd-kit
```

Full setup (installs the dependency plugins, copies the workflow and records a default reviewer):

```bash
git clone https://github.com/alejandro-cedeno-10/agentic-sdd-kit.git
cd agentic-sdd-kit
node bin/install.mjs
```

The installer needs Node 18 or newer, the OpenSpec CLI (`npm i -g openspec`) and a greptile CLI; caveman is a required dependency plugin.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sdd-constitution | 131 | Author or update the project constitution (openspec/project.md) that the flow honors. |
| sdd-clarify | 131 | Ask load-bearing clarifying questions before writing any spec or code. |
| sdd-verify | 130 | Surface-aware verification: chrome-devtools MCP for frontend, Playwright for API. |
| sdd-context-intake | 130 | Turn pasted tickets, docs or notes into a well-formed feature brief. |
| pre-pr-greptile | 130 | Run greptile review, triage findings and apply safe fixes before `gh pr create`. |
| sdd-checklist | 129 | Generate and run a requirements-quality checklist against a spec before approval. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

The kit is built around a constraint most agent workflows dodge: a background workflow cannot prompt the user mid-run. Its answer is to bail and return questions for the main loop to relay, which is why `sdd-clarify` runs first and why the human approval gate is a bail rather than a prompt. That pattern, making every "ask" an explicit stop, is the right way to design multi-step agent automation that stays reviewable.

The spec gate plus a human approval stop before implementation is the load-bearing idea. Code is blocked by hooks until a spec is approved, so the agent cannot drift into un-reviewed changes, and the greptile review is forced rather than silently degraded to a fallback reviewer.

It is also a good model of a small skill set: six focused skills, each modeled on a GitHub Spec-Kit command, each with a clear trigger phrase. For builders wiring their own SDD loop, the intake-to-verify split is easy to copy.

## Usage

| You say | What happens |
|---|---|
| "Add user authentication" | `sdd-clarify` asks the load-bearing questions, then hands a well-formed goal to the flow. |
| "Here is the ticket, read it" | `sdd-context-intake` ingests the context and synthesizes a feature brief. |
| "Author the project constitution" | `sdd-constitution` writes or updates openspec/project.md. |
| "Grade this spec before I approve" | `sdd-checklist` runs a requirements-quality checklist against the change. |
| "Create the PR" | `pre-pr-greptile` runs greptile review, verifies it matches the diff and applies safe fixes first. |
| "Verify my change actually works" | `sdd-verify` checks the frontend or API surface in the running app. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alejandro-cedeno-10/agentic-sdd-kit/main/plugins/sdd-harness/skills/sdd-constitution/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/alejandro-cedeno-10/agentic-sdd-kit/main/plugins/sdd-harness/skills/sdd-clarify/SKILL.md | head -12
```

After full setup, run `node bin/install.mjs --dry-run` to see the steps it will perform without changing anything.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sdd-constitution | Pass | Pass | Pass |
| sdd-clarify | Pass | Pass | Pass |
| sdd-verify | Pass | Pass | Warn |
| sdd-context-intake | Pass | Pass | Warn |
| pre-pr-greptile | Pass | Pass | Warn |
| sdd-checklist | Pass | Pass | Warn |

The sample covers all 6 indexed listings, with 14 Pass, 4 Warn and 0 Fail. There are no Fails; four skills carry a Snyk Warn and Gen Agent Trust Hub plus Socket are Pass everywhere. The kit references third-party plugins (engram, caveman, chrome-devtools-mcp) that install from their own marketplaces under their own licenses.

## Limitations

- Snapshot data, verified 2026-12-21: 781 combined installs across 6 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-07-07. Counts drift over time.
- The harness targets Claude Code with the Workflow tool; other hosts can read the skill files but not the full dynamic workflow.
- It requires several dependencies: OpenSpec CLI, greptile (default reviewer), and the caveman plugin, plus Node 18 or newer.
- The README carries no `npx skills` line; the `npx skills add` command above is the skills.sh listing form.
- The repo has 0 GitHub stars and last pushed 2026-07-07, so treat it as a low-adoption project with an older last update.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [Goal Workflow Skills - AI-Driven Dev Workflow Setup](/hermes/skills/catalog/smallnest-goal-workflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/sdd-constitution` once per repo when onboarding SDD, before launching any feature flow.
- For small changes, skip the harness and go straight through `/opsx:propose` and `/opsx:apply`.
- Pass `--dry-run` to the installer first to preview the dependency installs.
- Approve the spec explicitly at the human gate; the workflow will not proceed until you re-launch with `specApproved: true`.
- Give greptile a bounded fix round rather than letting the review loop run indefinitely.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

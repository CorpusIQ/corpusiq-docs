---
title: "Atomic Skills - Verifiable Coding Agent Runtime Setup"
description: "bastani-inc/atomic: 7.4K combined installs across 67 listings; a verifiable coding agent runtime with skills for specs, review, docs and frontend work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bastani-inc-atomic-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "coding agent runtime", "orchestration", "spec-driven"]
---

# Atomic Skills - Setup Guide

**Source:** [bastani-inc/atomic](https://www.skills.sh/bastani-inc/atomic) via skills.sh - 7.4K combined installs across 67 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 898 stars, NOASSERTION license (the README states MIT), `main` branch, last pushed 2026-12-16, bundled skills under `packages/subagents/skills/` plus nine under `.agents/skills/` (9,028 files).
**Category:** Coding agent runtime / orchestration
**Quality Tier:** 🟠 Orange. 20 of 67 sampled skills, 3 scanners each: 41 Pass, 17 Warn, 2 Fail.

Atomic is bastani-inc's verifiable coding agent runtime. Instead of hoping an agent follows instructions, you define its process in natural language as explicit stages, checks, and approval gates, then run that process as a checkable execution graph. The repo ships a native binary, a set of bundled agent skills, specialized subagents, and shared-session primitives, and it is indexed on skills.sh under bastani-inc/atomic with 67 skill listings.

The skills.sh index outruns the current tree. The repo bundles roughly 22 skills under `packages/subagents/skills/` plus nine under `.agents/skills/`, but the 67-listing index retains names that no longer have a matching SKILL.md (several were consolidated into umbrella skills such as impeccable). Where a listing has no counterpart in the tree, its description below comes from the skills.sh listing page rather than the repo.

## Installation

The README installs the Atomic runtime binary, not individual skills:

```bash
curl -fsSL https://bastani.ai/atomic/install.sh | sh
atomic --version
```

Then start it in a project directory and sign in to a model provider with `/login`. A package-manager install is also available:

```bash
npm install -g @bastani/atomic
```

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add bastani-inc/atomic
```

Atomic uses the Agent Skills standard, so existing Claude Code or Codex skill directories can be reused unchanged.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| research-codebase | 185 | Investigate a subsystem and write a cited research document under research/. |
| explain-code | 176 | Explain code functionality in detail. |
| impeccable | 175 | Design, audit, and refine frontend interfaces: hierarchy, layout, typography, color, motion, accessibility. |
| prompt-engineer | 173 | Create, improve, or optimize prompts using best practices. |
| create-spec | 170 | Write a technical design spec or RFC grounded in codebase research. |
| skill-creator | 168 | Create, improve, evaluate, and benchmark skills. |
| playwright-cli | 168 | Automate browser interactions and work with Playwright tests. |
| context-compression | 168 | Compress context, summarize conversation history, and implement compaction. |
| init | 166 | Generate CLAUDE.md and AGENTS.md by exploring the codebase. |
| docx | 166 | Create, read, edit, and manipulate Word documents (.docx files). |
| context-optimization | 166 | Optimize context, reduce token costs, and improve context efficiency. |
| xlsx | 165 | Open, read, edit, and create spreadsheet files. |
| sl-submit-diff | 165 | Submit commits as Phabricator diffs for code review using Sapling. |
| sl-commit | 165 | Create well-formatted conventional commits using Sapling. |
| liteparse | 165 | Extract text and tables from PDF, Office documents, and images via the lit CLI. |
| pptx | 165 | Create, read, and edit presentations (.pptx files). |
| pdf | 165 | Read, merge, split, and fill PDF files. |
| find-skills | 165 | Discover and install agent skills for a given task. |

The remaining 49 indexed listings range from 2 to 164 installs.

## Why This Matters for Hermes Agents

Atomic demonstrates the verifiable-process idea at full scale: describe the engineering process in natural language, then let checks and approval gates determine what counts as done. That pattern transfers directly to any agent workflow, where a written spec with explicit gates beats a pile of prose instructions.

The bundled skills span a complete build loop. Research lands first (research-codebase), then a spec is written (create-spec), frontend craft is handled separately (impeccable), and document work is covered by dedicated docx, xlsx, pptx, and pdf skills rather than one catch-all.

Context skills matter for cost. context-compression and context-optimization encode concrete techniques for summarizing history and reducing token spend, which is worth studying for any long-running agent loop.

The layered layout is a useful reference too: skills live under `packages/subagents/skills/`, subagent definitions under `packages/subagents/agents/`, and the two are wired together by the runtime.

## Usage

| You say | What happens |
|---|---|
| "Map this subsystem before we change it" | research-codebase investigates the area and writes a cited research document under research/. |
| "Write a spec for this feature" | create-spec produces a technical design spec grounded in the codebase research. |
| "Redesign this dashboard" | impeccable audits the interface and applies hierarchy, typography, color, and motion fixes. |
| "Pull the text out of this PDF" | liteparse extracts text and tables locally with the lit CLI. |
| "Automate this browser flow and test it" | playwright-cli drives the browser and runs Playwright tests. |
| "Compress the context before the next step" | context-compression summarizes the conversation history and applies compaction. |

## Verification

Confirm the bundled skill files exist on the `main` branch before relying on them:

```bash
curl -fsSL https://raw.githubusercontent.com/bastani-inc/atomic/main/packages/subagents/skills/research-codebase/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bastani-inc/atomic/main/packages/subagents/skills/impeccable/SKILL.md | head -12
```

After installing the runtime, confirm it is on your PATH with `atomic --version`, then complete the `/login` provider sign-in before the first session.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| research-codebase | Pass | Pass | Warn |
| explain-code | Pass | Warn | Warn |
| impeccable | Pass | Pass | Warn |
| prompt-engineer | Pass | Pass | Pass |
| create-spec | Pass | Pass | Warn |
| skill-creator | Pass | Warn | Warn |
| playwright-cli | Warn | Pass | Fail |
| context-compression | Pass | Pass | Pass |
| init | Warn | Pass | Pass |
| docx | Warn | Pass | Pass |
| context-optimization | Pass | Pass | Pass |
| xlsx | Warn | Pass | Pass |
| sl-submit-diff | Pass | Pass | Pass |
| sl-commit | Pass | Pass | Pass |
| liteparse | Pass | Pass | Pass |
| pptx | Warn | Pass | Pass |
| pdf | Pass | Pass | Pass |
| find-skills | Fail | Warn | Warn |
| tool-design | Warn | Pass | Warn |
| project-development | Pass | Pass | Warn |

The sample covers 20 of 67 indexed listings, for 41 Pass, 17 Warn, and 2 Fail across the three scanners. The two Fail verdicts are playwright-cli on Snyk and find-skills on the Gen Agent Trust Hub, so review those two before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 7,384 combined installs across 67 indexed listings; 898 GitHub stars; NOASSERTION license; last pushed 2026-12-16. Counts drift over time.
- The skills.sh index outruns the tree: several indexed listings, including in-table names such as docx, xlsx, pptx, and pdf, have no matching SKILL.md in the current repository, and a number were consolidated into umbrella skills like impeccable.
- GitHub reports NOASSERTION for the license while the README states MIT. Treat the code as MIT per the README, with the GitHub metadata unresolved.
- Two sampled skills carry a Fail verdict (playwright-cli on Snyk, find-skills on the Gen Agent Trust Hub); the remaining sampled skills pass or warn only.
- Atomic has no built-in sandbox and does not ask permission before each shell command, so the README warns against running it on a host with sensitive data; use a devcontainer or VM for autonomous work.
- Use For cells for listings absent from the tree are taken from the skills.sh listing descriptions, not from the repository.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Manifest Dev - Spec-Driven Agent Workflow Setup](/hermes/skills/catalog/manifest-dev-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the native installer over npm; the README recommends it and the npm path pins a specific Node.js baseline.
- Research before planning: run research-codebase first, then create-spec, so specs are grounded in the actual codebase rather than assumptions.
- Install individual skills by name if you only want part of the roster rather than the whole indexed set.
- Treat the tree, not the index, as the source of truth for what ships today; check `packages/subagents/skills/` before assuming a listing exists.
- Run autonomous sessions in a devcontainer or VM, since Atomic executes shell commands with your permissions and no per-command confirmation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

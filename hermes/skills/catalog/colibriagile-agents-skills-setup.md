---
title: "Colibri Agile Agents Skills - Instruction Catalog Setup"
description: "colibriagile/agents-skills: 9.3K combined installs across 69 listings; agent instructions and prompts organized by language and use case."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/colibriagile-agents-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "ai instructions", "prompt engineering", "dotnet", "code review"]
---

# Colibri Agile Agents Skills - Setup Guide

**Source:** [colibriagile/agents-skills](https://www.skills.sh/colibriagile/agents-skills) via skills.sh - 9.3K combined installs across 69 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `master` branch, last pushed 2026-12-28, one skill per folder (`SKILLS/<skill>/SKILL.md` with assets, references and scripts), 506 files.
**Category:** AI agent instructions, prompts and skill catalog management (.NET/C#, SDD, code review, UI craft)
**Quality Tier:** 🟡 Yellow. 20 of 69 sampled skills, 3 scanners each: 48 Pass, 12 Warn, 0 Fail.

ColibriAgile/agents-skills is a catalog of instruction files for AI agents, organized by language, model and use case. Its goal is to standardize, reuse and evolve prompts, system messages and configuration files across AI ecosystems. The catalog spans .NET/C# engineering (SDD planning and execution, code review, refactoring, tests), a caveman-style token saver, UI craft, deep review and repository tooling.

Rather than copying skills into each project, this catalog keeps a single clone as the only real copy of each skill. Projects receive links (symlinks on macOS and Linux, directory junctions on Windows) into that clone, so one `git pull` updates every project at once. A `colibri-skills` CLI and a Herdr mod drive this link model, and a `skills.yaml` manifest declares which skills a project uses. Note the skills.sh listing is `colibriagile/agents-skills`, while the README clones `ColibriAgile/agents-instructions`.

## Installation

The README carries no `npx skills add` line; install from the repository with the bundled `colibri-skills` CLI. Prepare the clone once:

```bash
git clone https://github.com/ColibriAgile/agents-instructions.git
cd agents-instructions
npm ci --ignore-scripts
npm run build
```

Then, inside a project (a Git repository), run the wizard:

```bash
node /path/to/the/clone/bin/colibri-skills.mjs
```

The wizard links skills, picks bundles, adds or removes single skills and manages the catalog. Non-interactive commands include `colibri-skills list`, `colibri-skills install --bundle dotnet code-review --yes` and `colibri-skills install --skill commit --yes`. Requires Git and Node.js 22.20 or newer. The skills.sh listing command is `npx skills add colibriagile/agents-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| caveman | 268 | Ultra-compressed communication mode that cuts output tokens while keeping technical accuracy. |
| commit | 267 | Conventional-commit messages, submodules first, with optional SDD artifact cleanup. |
| repository-cli-efficiency | 266 | Scoped, low-verbosity grep, diff and repository searches with controlled output. |
| no-workarounds | 266 | Debugging and fix planning that refuses workarounds, incl. .NET/C# nullability and async. |
| ai-ready-score | 247 | Scores a repository's readiness for AI agents from 0 to 5 with verifiable findings. |
| ai-ready-fix | 247 | Applies the AI-ready audit findings and re-evaluates readiness. |
| deep-review | 241 | CodeRabbit-grade review of branch diffs, working trees or GitHub PRs at any size. |
| sdd-revisar-codigo | 240 | Audits an implementation against PRD, TechSpec and tasks without fixing findings. |
| sdd-planejar-tasks | 240 | Decomposes a PRD and TechSpec into an executable task DAG. |
| sdd-planejar-refatoracao | 240 | Plans a behavior-preserving structural change. |
| sdd-planejar-correcoes | 240 | Turns a code review into trackable correction tasks. |
| sdd-orquestrar-tasks | 240 | Executes the approved task DAG with read-only explorers and fresh-context review. |
| sdd-executar-task | 240 | Runs one exact SDD task in the current session. |
| sdd-executar-correcoes | 240 | Implements each correction from a review in this session. |
| sdd-criar-techspec | 240 | Writes the TechSpec SDD when a PRD exists and the solution needs specifying. |
| sdd-criar-prd | 240 | Writes the PRD SDD for product requirements without touching architecture or tasks. |

The remaining 53 indexed listings range from 1 to 239 installs.

## Why This Matters for Hermes Agents

The catalog models skills as a single checked-out source of truth that projects link into rather than copy, which solves the drift problem every multi-project builder hits: same-named skills falling out of sync across repos. A Hermes agent that manages many codebases can update every project's skills with one `git pull` instead of reinstalling per repo.

The .NET/C# coverage is the deepest draw. The SDD family (sdd-*) forms a full plan-to-merge pipeline: write the PRD, write the TechSpec, decompose into a task DAG, execute with read-only explorers, review against the original artifacts, and correct what a review finds. Each stage stops where the next one starts, so an agent can hand a job from one skill to the next without losing context.

The review and QA skills (deep-review, refactoring-analysis, architectural-analysis, no-workarounds) are read-only by design: they write reports, never edits. That split between audit and fix is what makes an agent safe to run over a large codebase.

Two smaller skills earn their place in any token-conscious agent: caveman cuts output tokens while preserving accuracy, and repository-cli-efficiency keeps grep, diff and searches scoped and quiet. The catalog also ships a declared-requirements file (skill-requirements.yaml) so an agent can know before linking whether a skill needs Windows, Delphi or Node.

## Usage

| You say | What happens |
|---|---|
| "Plan the refactor for this service" | Loads sdd-planejar-refatoracao and writes a behavior-preserving plan. |
| "Decompose this PRD into tasks" | Loads sdd-planejar-tasks and builds an executable task DAG. |
| "Review my branch before I open the PR" | Loads deep-review and writes findings to the PR. |
| "Score how AI-ready this repo is" | Loads ai-ready-score and writes a 0-to-5 report with verifiable findings. |
| "Commit these changes" | Loads commit and writes a conventional-commit message, submodules first. |
| "Talk like a caveman from now on" | Loads caveman and switches to the ultra-compressed mode. |

## Verification

Confirm a skill file exists on the `master` branch before linking:

```bash
curl -fsSL https://raw.githubusercontent.com/colibriagile/agents-skills/master/SKILLS/caveman/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/colibriagile/agents-skills/master/SKILLS/deep-review/SKILL.md | head -8
```

After linking, run `colibri-skills list` and confirm each skill shows the `linked` state.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| caveman | Pass | Pass | Pass |
| commit | Pass | Pass | Warn |
| repository-cli-efficiency | Pass | Pass | Warn |
| no-workarounds | Pass | Pass | Pass |
| ai-ready-score | Pass | Pass | Pass |
| ai-ready-fix | Pass | Pass | Warn |
| deep-review | Pass | Warn | Warn |
| sdd-revisar-codigo | Pass | Pass | Pass |
| sdd-planejar-tasks | Pass | Pass | Pass |
| sdd-planejar-refatoracao | Pass | Pass | Warn |
| sdd-planejar-correcoes | Pass | Pass | Pass |
| sdd-orquestrar-tasks | Pass | Pass | Warn |
| sdd-executar-task | Pass | Pass | Pass |
| sdd-executar-correcoes | Pass | Pass | Pass |
| sdd-criar-techspec | Pass | Pass | Warn |
| sdd-criar-prd | Pass | Pass | Warn |
| grill-with-docs | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| refactoring-analysis | Warn | Pass | Warn |
| architectural-analysis | Pass | Pass | Warn |

The sample covers 20 of 69 indexed listings, with 48 Pass, 12 Warn and 0 Fail across the three scanners. No Fail cells appear; the Warn cells sit mostly in Snyk, with a Gen Agent Trust Hub Warn on refactoring-analysis and a Socket Warn on deep-review. The other 49 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 9,285 combined installs across 69 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- Only 20 of the 69 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills.sh source is `colibriagile/agents-skills`, but the README clones `ColibriAgile/agents-instructions`; the two names point at the same catalog.
- Install runs through the `colibri-skills` CLI (Node.js 22.20+), not `npx skills`; there is no one-line skills.sh install documented.
- Several skills declare platform or tool requirements (for example Delphi XE2, Windows), and the CLI only checks the declared OS, not that binaries or licenses exist.
- The catalog carries 0 stars, so it is early and the curation is young.

## Related

- [Ordinary Claude Skills - Aggregated Skill Library Setup](/hermes/skills/catalog/microck-ordinary-claude-skills-setup)
- [Bsene Skills - Coding-Agent Skill Library Setup](/hermes/skills/catalog/bsene-skills-setup)
- [Open Agent Hub - Multi-Assistant Skill Library Setup](/hermes/skills/catalog/open-agent-hub-setup)
- [Thienan Awesome AI Agent Skills - Laravel and Dev Setup](/hermes/skills/catalog/thienanblog-awesome-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Link skills, do not copy: run `git pull` in the clone to update every project at once.
- Prefer `install --dry-run` before mutating a project's `skills.yaml`.
- Pick bundles (`--bundle dotnet code-review`) for a curated set rather than linking skills one at a time.
- Run the read-only review skills (deep-review, refactoring-analysis) before committing, and let the SDD pipeline carry the job between stages.
- Check `colibri-skills list` states (linked, stale, conflict) after any install to catch orphaned links.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

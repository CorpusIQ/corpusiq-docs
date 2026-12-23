---
title: "Marcio Altoe Skills - Agent Workflow Suite Setup"
description: "marcioaltoe/skills: 6.5K combined installs across 96 listings; workflow skills from discovery through delivery for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marcioaltoe-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "spec-driven", "claude code"]
---

# Marcio Altoe Skills - Setup Guide

**Source:** [marcioaltoe/skills](https://www.skills.sh/marcioaltoe/skills) via skills.sh - 6.5K combined installs across 96 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-22, `skills/<collection>/<skill-name>/SKILL.md` layout with 1346 files.
**Category:** Agent workflow and software delivery skills
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 52 Pass, 7 Warn, 1 Fail.

marcioaltoe/skills is a curated collection of reusable agent skills for Claude Code and compatible coding agents, organized by workflow phase from discovery through delivery. Each skill lives under `skills/<collection>/<skill-name>/SKILL.md` and is a focused frontmatter plus body that an agent loads on demand for a specific task. Setup presets install language-neutral and language-specific skill sets into `.agents/skills` and write a `skills-lock.json` for restore and updates.

The suite spans eleven collections: setup, discovery, planning, engineering design, issue decomposition, implementation, review and repair, evidence and delivery, release, learning, and marketing. The top listings are the no-workarounds discipline (92 installs), the grill-with-docs interview (92) and the coding-guidelines rule set (89), with a long tail of framework-specific helpers below. Many skills are vendored from upstream repositories and tracked in `skills-registry.json`.

## Installation

Install the whole repository (opens a large picker), or install a specific phase or single skill with the skills CLI:

```bash
bunx skills add marcioaltoe/skills
bunx skills add marcioaltoe/skills/skills/05-implementation-loop
bunx skills add marcioaltoe/skills/skills/07-evidence-delivery --skill conventional-commits
```

The README also ships a setup-preset installer (`install.sh` on macOS or Linux, `install.ps1` on Windows) that reads a preset such as `typescript`, `python`, `go`, `rust`, `devops` or `content`, calls the skills CLI, installs the selected skills into `.agents/skills`, and writes `skills-lock.json`. Run the installer with a `--list` flag to list presets. After installing a preset, keep `skills-lock.json` in the project and run `bunx skills update -p -y` to restore or update later.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| no-workarounds | 92 | Evaluate fixes that suppress errors or symptoms instead of addressing the root cause. |
| grill-with-docs | 92 | Relentless interview to sharpen a plan or design while creating ADRs and a glossary. |
| coding-guidelines | 89 | Behavioral rules to reduce common LLM coding mistakes during implementation, review and refactoring. |
| systematic-debugging | 89 | Root-cause debugging discipline to apply before proposing any fix. |
| tech-writer | 88 | Write or rewrite READMEs, specs, PRDs, ADRs and other technical documents so they read clearly and stay faithful to source. |
| handoff | 87 | Session continuity across agents or time: find pending handoffs, resume previous work or save next-session context. |
| conventional-commits | 87 | Create Conventional Commit messages and PR titles that pass Cocogitto validation. |
| brainstorming | 86 | Explore user intent and requirements one question at a time before creative or implementation work. |
| architectural-analysis | 86 | Audit a codebase for design flaws, dead code, duplication and type confusion. |
| crafting-effective-readmes | 85 | Write or improve README files matched to the audience and project type. |
| business-analyst | 83 | Score feature ideas on viability criteria and turn open questions into decision-ready analysis. |
| github-pr-workflow | 82 | Prepare a GitHub pull request with branch hygiene, commit shape, verification notes and review replies. |
| testing-boss | 82 | Write or review tests and evals, choose placement and mocks, and diagnose flaky CI. |
| grilling | 82 | Stress-test a plan, decision or idea by grilling the user with targeted questions. |
| humanizer | 80 | Rewrite AI-sounding text so it reads human without changing the meaning. |
| firecrawl | 80 | Live-web research and extraction through the Firecrawl CLI, from searches to bulk scraping. |
| find-skills | 80 | Discover and install agent skills, or check whether one exists for a task. |

The remaining 79 indexed listings range from 49 to 79 installs.

## Why This Matters for Hermes Agents

This collection encodes a full software-delivery loop as on-demand skills, so an agent does not relearn workflow conventions per task. The skills are split by stage, which maps onto how an agent actually works: explore the problem, write the spec, implement, test, review and ship evidence.

The guardrail skills matter most for correctness. no-workarounds and systematic-debugging push the agent toward root causes instead of symptom suppression, and coding-guidelines targets the specific mistakes LLMs make when writing code. A Hermes agent can load just the skills a task needs, because every skill is a standalone directory.

For builders assembling an agent pipeline, the setup presets and `skills-registry.json` show a concrete pattern for curating, vendoring and syncing a large skill library with pinned upstream versions.

## Usage

| You say | What happens |
|---|---|
| "Grill my design before I build it" | Loads grill-with-docs or grilling and interviews you one question at a time, capturing ADRs and a glossary as it goes. |
| "Write the README for this repo" | Uses crafting-effective-readmes or tech-writer to draft an audience-matched README. |
| "Commit my changes and open a PR" | Runs conventional-commits for the message and github-pr-workflow to prepare the pull request. |
| "Why is this test failing?" | Applies systematic-debugging root-cause tracing before proposing any fix. |
| "Review this codebase's architecture" | Runs architectural-analysis to find design flaws, dead code, duplication and type confusion. |
| "Research this topic across the web" | Uses firecrawl or exa-web-search for live-web research and extraction. |
| "Is there a skill for X?" | Uses find-skills to discover and install a matching agent skill. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marcioaltoe/skills/main/skills/05-implementation-loop/no-workarounds/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/marcioaltoe/skills/main/skills/05-implementation-loop/coding-guidelines/SKILL.md | head -12
```

After installing, check that the chosen skill directory exists under `.agents/skills`, then read its `SKILL.md` frontmatter to confirm the `description` states its trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| no-workarounds | Pass | Pass | Pass |
| grill-with-docs | Pass | Pass | Pass |
| coding-guidelines | Pass | Pass | Pass |
| systematic-debugging | Pass | Pass | Pass |
| tech-writer | Pass | Pass | Warn |
| handoff | Pass | Pass | Pass |
| conventional-commits | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Pass |
| architectural-analysis | Pass | Pass | Pass |
| crafting-effective-readmes | Pass | Pass | Pass |
| business-analyst | Pass | Pass | Pass |
| github-pr-workflow | Pass | Pass | Warn |
| testing-boss | Pass | Pass | Pass |
| grilling | Pass | Pass | Pass |
| humanizer | Pass | Pass | Warn |
| firecrawl | Pass | Pass | Warn |
| find-skills | Warn | Pass | Warn |
| exa-web-search | Pass | Pass | Fail |
| agent-browser | Pass | Pass | Warn |
| security-best-practices | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. One listing carries a Snyk Fail (exa-web-search) and seven Warn verdicts sit on Gen Agent Trust Hub or Snyk across six listings; everything else passes. The web-research and browser-automation skills run external tools and network calls, so review those before giving them write access.

## Limitations

- Snapshot data, verified 2026-12-22: 6,507 combined installs across 96 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-22. Counts drift over time.
- The listing named handoff is served in-tree by `skills/07-evidence-delivery/ai-memory-handoff`, the ai-memory handoff routing skill; skills.sh indexes it under a shortened name.
- The index is broader than the actively maintained set: 96 listings are indexed and many sit at a single install, while several skills are vendored from upstream with auto, manual or off update policies.
- One of the 20 sampled skills carries a Snyk Fail; read the security pages and any bundled scripts before production use.

## Related

- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [dotnet-agent-kit - .NET 10 and C# 14 Agent Skills](/hermes/skills/catalog/dotnet-agent-kit-setup)
- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the phase or skill you need with a collection path or `--skill`; the root command opens a large picker.
- Keep `skills-lock.json` in the project so you can restore or update with `bunx skills update -p -y`.
- Read a skill's `SKILL.md` frontmatter description before relying on it, since agents route on that field.
- For a new project, prefer a setup preset (`typescript`, `python`, `go`, `rust`, `devops` or `content`) over cherry-picking single skills.
- Vendored skills are synced from upstream; run `node scripts/sync-skills.mjs` to refresh tracked skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

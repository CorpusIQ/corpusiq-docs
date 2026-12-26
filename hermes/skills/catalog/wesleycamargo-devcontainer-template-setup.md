---
title: "Devcontainer Template - SDLC Agent Skills Setup"
description: "wesleycamargo/devcontainer-template: 0.3K combined installs across 6 listings; SDLC skills and Dev Container templates for AI agent workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wesleycamargo-devcontainer-template-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "sdlc", "devcontainer", "spec-driven"]
---

# Devcontainer Template - Setup Guide

**Source:** [wesleycamargo/devcontainer-template](https://www.skills.sh/wesleycamargo/devcontainer-template) via skills.sh - 0.3K combined installs across 6 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 0 stars, GPL-3.0 license, `main` branch, last pushed 2026-12-13, skills under `.agents/skills/` (five SDLC stages plus other engineering skills), 142 files.
**Category:** Spec-driven development (intent to spec to plan to execution to validation) and Dev Container templates for AI agents
**Quality Tier:** 🟢 Green. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

This repo publishes two Dev Container templates (an AI Hermes Devbox with a prebuilt Hermes Agent, and an AI ESP32 Devbox for MicroPython) plus an AI-native SDLC framework of agent skills under `.agents/skills/`. The five sdlc-* skills form a pipeline from a request to a validated implementation.

Each SDLC skill owns one stage and hands off to the next, so an agent plans before it builds and validates after. The templates and images are public on ghcr.io, so consuming them needs no GitHub or GHCR login.

## Installation

The README documents the Dev Container templates but carries no npx skills add command; the skills.sh listing command is:

```bash
npx skills add wesleycamargo/devcontainer-template
```

Apply a published template from the command line, or via the VS Code "Dev Containers: Add Dev Container Configuration Files" flow:

```bash
devcontainer templates apply -w . -t ghcr.io/wesleycamargo/devcontainer-template/ai-hermes-devbox
```

The SDLC skills live in `.agents/skills/` and are not installed on container startup; agents with repository-local discovery read them directly, otherwise ask the agent to read `.agents/skills/<skill-name>/SKILL.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sdlc-create-intent | 51 | Turn a request, bug, improvement or debt item into a scoped intent artifact before specification or design. |
| sdlc-create-spec | 51 | Convert an approved SDLC intent into a concrete, testable system specification without planning implementation. |
| sdlc-create-plan | 51 | Turn an approved SDLC specification into a proportional, executable implementation plan with tasks and validation. |
| sdlc-execute-plan | 51 | Implement or resume an approved SDLC plan while updating tests, task progress and handover in the plan artifact. |
| sdlc-validate-implementation | 51 | Independently verify an implemented work item against its approved intent, spec and plan with repository evidence and tests. |
| sync-agent-skills | 1 | Indexed listing with no matching SKILL.md in the current tree; corresponds to the repo's skill-sync scripts (scripts/sync-template-agents.sh and skills-lock.json). |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

The SDLC skills separate planning from building, which is exactly where agents slip: they jump to code before the scope or the acceptance criteria exist. The pipeline forces a scoped intent, a testable spec and an executable plan before any production code changes, then an independent validation stage that returns Passed, Failed or Blocked with evidence.

Each stage also enforces a clean handoff and revision rules, so a late change to outcome or scope requires revisiting the earlier artifact instead of silently drifting. For Hermes work, this is a reusable discipline layer on top of any repo's own instructions.

## Usage

| You say | What happens |
|---|---|
| "Turn this request into a spec" | Loads sdlc-create-intent and writes a scoped intent artifact. |
| "Make this intent testable" | Loads sdlc-create-spec and converts the intent into a spec with acceptance criteria. |
| "Plan how to build it" | Loads sdlc-create-plan and produces an executable plan with tasks and validation. |
| "Build it according to the plan" | Loads sdlc-execute-plan and implements while updating tests, progress and handover. |
| "Check the implementation" | Loads sdlc-validate-implementation and returns Passed, Failed or Blocked with evidence. |
| "Give me a ready Hermes dev environment" | Applies the AI Hermes Devbox template for a prebuilt Hermes Agent with Webapp and browser tools. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wesleycamargo/devcontainer-template/main/.agents/skills/sdlc-create-plan/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/wesleycamargo/devcontainer-template/main/.agents/skills/sdlc-validate-implementation/SKILL.md | head -8
```

After installing, confirm the skills directory is present and read each stage's SKILL.md frontmatter for its inputs, outputs and handoff.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sdlc-validate-implementation | Pass | Pass | Pass |
| sdlc-execute-plan | Pass | Pass | Pass |
| sdlc-create-spec | Pass | Pass | Pass |
| sdlc-create-plan | Pass | Pass | Pass |
| sdlc-create-intent | Pass | Pass | Pass |
| sync-agent-skills | Pass | Pass | Pass |

The sample covers all 6 indexed listings with 18 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-26: 256 combined installs across 6 indexed listings; 0 GitHub stars; GPL-3.0; last pushed 2026-12-13. Counts drift over time.
- The sync-agent-skills listing has no matching SKILL.md in the current tree; it corresponds to the repo's maintainer sync scripts (scripts/sync-template-agents.sh) and skills-lock.json.
- The SDLC skills live in .agents/skills/ and are not downloaded or installed on container startup.
- The repo has 0 stars and small install counts (1 to 51), so the suite is young and lightly adopted.
- Fresh Hermes templates include no bundled .agents/ skills or project-skills configuration hook.

## Related

- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [Codely Agent Harness - Spec and Commit Workflow Skills](/hermes/skills/catalog/codelytv-agent-harness-setup)
- [Fernando Skills - Spec-Driven Development for Agents](/hermes/skills/catalog/fernando-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read docs/ai-native-sdlc.md for the framework before wiring the skills into a workflow.
- Apply the full Hermes template for Compose autostart and named volumes, not the minimal image-only config.
- Pull newer template images explicitly; Docker caches :latest and a rebuild will not fetch a newer image on its own.
- Keep the pipeline in order: intent, spec, plan, execute, validate.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Vibe Coding Workflow - Spec to Build Prompt Skills Setup"
description: "khazp/vibe-coding-prompt-template: 1.3K combined installs across 11 listings; PRD, tech design, research and build workflow skills for AI IDEs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/khazp-vibe-coding-prompt-template-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "prd", "workflow"]
---

# Vibe Coding Workflow - Setup Guide

**Source:** [khazp/vibe-coding-prompt-template](https://www.skills.sh/khazp/vibe-coding-prompt-template) via skills.sh - 1.3K combined installs across 11 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 3,327 stars, MIT license, `main` branch, last pushed 2026-11-17, skills under `.agents/skills/<name>/SKILL.md` (mirrored to `.claude/skills/`, `templates/` and `workflow/skills/`), 209 files.
**Category:** Spec-driven product development workflow (PRD, tech design, research, build, verify)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 28 Pass, 3 Warn, 2 Fail.

Vibe Workflow is a four-prompt path from idea to a built app: research the idea, define the MVP, choose the technical approach, then set up a coding assistant and build. The prompts are self-contained and can run in ChatGPT, Claude or Gemini for planning, then in a coding assistant for building, with no CLI or skill installation required for the core loop.

The repository also ships eleven reusable agent skills (one per workflow stage, from vibe-research and vibe-prd through vibe-build, vibe-verify and vibe-debug) plus a CLI. The skills are duplicated across four layouts (`.agents/skills/`, `.claude/skills/`, `templates/` and `workflow/skills/`) so different assistants can read them, and a `sync-skills.py` script keeps the copies aligned.

## Installation

The prompt workflow needs no installation: copy a prompt, answer its questions, save the result and move to the next step. For the bundled skills, follow the tool-adapters guide to install only the files your assistant uses. The optional CLI runs with `npx vibeworkflow` in the app folder:

```bash
npx vibeworkflow
```

The README carries no plain `npx skills add` line; `npx skills add khazp/vibe-coding-prompt-template` is the skills.sh listing form. Existing files are preserved by default, and `npx vibeworkflow doctor` checks setup only, not build or behavior.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vibe-workflow | 248 | Select the right planning, implementation or debugging workflow for a project. |
| vibe-research | 220 | Research an app idea or resolve product and technical uncertainties before design. |
| vibe-prd | 204 | Write or revise an MVP product requirements document with acceptance criteria. |
| vibe-techdesign | 159 | Write an MVP technical design from agreed requirements, with architecture and tradeoffs. |
| vibe-build | 143 | Implement a new-project slice through the checks and a working user journey. |
| vibe-agents | 143 | Create project agent instructions and tool configuration from agreed decisions. |
| vibe-verify | 27 | Exercise a running product against acceptance criteria and report evidence. |
| vibe-review | 27 | Review a proposed change against requirements, regressions and security risks. |
| vibe-handoff | 27 | Prepare compact factual project context for another session or tool. |
| vibe-debug | 27 | Diagnose and fix a reproducible failure in an existing project. |
| vibe-change | 27 | Add one bounded feature to an existing app while preserving current behavior. |

No indexed listings fall below the table cutoff; all 11 appear above.

## Why This Matters for Hermes Agents

The value of a spec-driven workflow is that decisions survive the chat: a PRD and tech design carry scope and acceptance criteria forward, so each later step works from an agreed contract instead of a fresh guess. For a Hermes agent, the eleven skills map cleanly onto the stages of a build, from research and PRD through implementation, verification and handoff, so the agent can route a request to the right stage instead of improvising. The verification skills matter because they insist on evidence: vibe-verify states that a successful build does not verify behavior, and vibe-handoff compacts context without copying transcripts or secrets. Because the skills ship in four mirrored layouts, the same workflow works across Claude, Gemini, Codex and Cursor without a separate rewrite per tool.

## Usage

| You say | What happens |
|---|---|
| "Turn my idea into a plan" | Loads vibe-research and vibe-prd to research the idea and draft the MVP spec. |
| "Write the technical design" | Loads vibe-techdesign to choose the stack and implementation steps. |
| "Build the first feature" | Loads vibe-build to implement a slice against the checks. |
| "Add one feature to my existing app" | Loads vibe-change to make a bounded change without restarting the workflow. |
| "Verify this works" | Loads vibe-verify to exercise the product against acceptance criteria and report evidence. |
| "Hand this off to another session" | Loads vibe-handoff to produce compact factual context. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/khazp/vibe-coding-prompt-template/main/.agents/skills/vibe-prd/SKILL.md | head -8
```

After installing, check the skills directory shows the expected vibe-* folders and confirm the mirrored copies stay in sync via the repository's `sync-skills.py` script.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vibe-workflow | Pass | Pass | Warn |
| vibe-research | Pass | Pass | Warn |
| vibe-prd | Pass | Pass | Pass |
| vibe-techdesign | Pass | Pass | Fail |
| vibe-build | Pass | Pass | Pass |
| vibe-agents | Pass | Pass | Warn |
| vibe-verify | Pass | Pass | Fail |
| vibe-review | Pass | Pass | Pass |
| vibe-handoff | Pass | Pass | Pass |
| vibe-debug | Pass | Pass | Pass |
| vibe-change | Pass | Pass | Pass |

The sample covers all 11 indexed listings, with 28 Pass, 3 Warn and 2 Fail across the three scanners. The two Fail cells are Snyk on vibe-techdesign and vibe-verify, and the three Warn cells are Snyk on vibe-workflow, vibe-research and vibe-agents, so review those before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 1,252 combined installs across 11 indexed listings; 3,327 GitHub stars; MIT; last pushed 2026-11-17. Counts drift over time.
- The eleven skills are duplicated across four layout trees, so the same SKILL.md content appears multiple times in the repository.
- Two skills (vibe-techdesign and vibe-verify) carry Snyk Fail verdicts, so they are not clean across all scanners.
- The core prompt workflow requires no install, but the skills and CLI are separate optional paths.

## Related

- [Research-Plan-Implement Skills - Agent Workflow Setup](/hermes/skills/catalog/maibornwolff-acf-research-plan-implement-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Sentimony Agentic Workflow - Spec to PR Setup](/hermes/skills/catalog/sentimony-agentic-workflow-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use a fresh chat per prompt and attach the saved documents so Handoff Context carries decisions forward.
- Run `npx vibeworkflow doctor` to check setup, then exercise build and behavior separately.
- Keep current progress in MEMORY.md so another session can pick up where the last one left off.
- For existing apps use vibe-change instead of restarting the full new-project workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

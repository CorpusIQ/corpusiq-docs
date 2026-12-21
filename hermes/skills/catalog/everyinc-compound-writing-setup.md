---
title: "Compound Writing - Context-First Writing Toolbox Setup"
description: "everyinc/compound-writing: 12.0K combined installs across 34 indexed listings; context-first writing skills for drafting, revising and stress-testing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/everyinc-compound-writing-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "editing", "drafting"]
---

# Compound Writing - Setup Guide

**Source:** [everyinc/compound-writing](https://www.skills.sh/everyinc/compound-writing) via skills.sh - 12.0K combined installs across 34 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 462 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, 33 skill directories under `skills/` plus `agents/`, `commands/`, `defaults/` and plugin manifests for Claude, Codex and Antigravity (79 files).
**Category:** Writing and editing workflows
**Quality Tier:** 🟡 Yellow. 20 of 34 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

Compound Writing is EveryInc's context-first writing toolbox: a suite of skills for developing ideas, drafting, revising, stress-testing and preparing work for publication without flattening the writer. The repo is a single canonical source tree packaged for Claude Code, Codex and Google Antigravity, with the same `skills/` directory shared across all three runtimes.

The front door is `cw-scribe`, which loads governing context, helps a first-time writer establish one durable writing home, and routes an open-ended request to the smallest useful workflow. Specialist skills stay available as precise instruments: reviewer lenses (cw-hitchcock, cw-sedaris, cw-hemingway, cw-sorkin, cw-vonnegut, cw-mom, cw-nemesis), structure and argument passes (cw-bluf, cw-dev-edit, cw-objections), and voice and machine-residue checks (cw-voice-check, cw-ai-check, cw-tracks).

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add everyinc/compound-writing
```

The README documents three runtime installs from one source tree. Claude Code via the plugin marketplace:

```text
/plugin marketplace add EveryInc/compound-writing
/plugin install compound-writing@compound-writing
```

Start a new session after installing so the toolbox and its skills load. Google Antigravity via the `agy` CLI:

```bash
git clone https://github.com/EveryInc/compound-writing.git
agy plugin validate ./compound-writing
agy plugin install ./compound-writing
agy plugin list --json
```

Codex installs by cloning the repo and pointing its marketplace config at the folder (see `codex-marketplace.example.json`). Python 3 is required when creating a writing home.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cw-sedaris | 373 | Finds the funny; mines moments for humor, absurdity and self-deprecation. |
| cw-dev-edit | 373 | Big-picture developmental edit of argument, structure, stakes, evidence and payoff. |
| cw-hitchcock | 371 | Reviews suspense and tension; what the reader knows and when. |
| cw-voice-check | 368 | Diagnoses voice drift against the active voice context, then revises closer. |
| cw-ai-check | 368 | Scans and cleans prose for AI-generated residue before publication. |
| cw-bluf | 367 | Diagnoses whether the most important idea appears where it best serves the reader. |
| cw-final-pass | 366 | Publication-readiness check with a ready, almost-ready, or needs-work verdict. |
| cw-thesis | 365 | Generates 3 thesis options tailored to the content. |
| cw-reader | 365 | Cold read as a first-time reader; flags confusion, missing setup and friction. |
| cw-objections | 365 | Surfaces counterarguments and reader resistance before they derail the piece. |
| cw-line-edit | 365 | Sentence- and word-level revision while preserving voice and meaning. |
| cw-simplify | 364 | Rewrites complex text in plainer language. |
| cw-panel | 364 | Convenes reviewer perspectives and synthesizes consensus findings and tensions. |
| cw-outline | 364 | Organizes interview material into a structure using the 10%/30% framework. |
| cw-interview | 364 | Draws out and organizes the writer's own thinking before outlining. |
| cw-hook | 364 | Generates 3 hook options tailored to the content. |
| cw-analogy | 364 | Generates analogy options to explain a concept. |

The remaining 17 indexed listings range from 13 to 362 installs.

## Why This Matters for Hermes Agents

A writing pipeline is a chain of small judgments: is the lede buried, does the argument hold, does it sound like the writer, does it read like a machine. Compound Writing turns each of those judgments into a single-purpose skill an agent can invoke on demand, and a router (cw-scribe) that picks the right pass instead of forcing a seven-stage pipeline.

The context model is what makes it durable. Voice, syntax, diction and tone live in VOICE.md; argument, evidence, structure and publication standards live in STYLE.md; reader situations and resistance live in an optional AUDIENCE.md. The skills read those files in a documented authority order, so an agent that keeps a writer's guides can produce consistent output across sessions without private memory or hidden state.

For builders, the suite is also a worked example of one source tree shipping to three runtimes through the same skills/ directory, with plugin manifests as thin adapters. The cw-save skill routes confirmed learning back into the right file, a pattern worth copying for any agent that should get better over time.

## Usage

| You say | What happens |
|---|---|
| "Help me start this essay" | cw-scribe sets up the writing home, then routes to brainstorming, interviewing or drafting. |
| "Find where this piece buries the lede" | cw-bluf checks whether the main idea appears where it best serves the reader. |
| "Give this a full structural edit" | cw-dev-edit reviews argument, structure, stakes, evidence and payoff. |
| "Does this sound like me?" | cw-voice-check compares the text to the active voice context and offers a closer revision. |
| "Strip the AI-sounding parts" | cw-ai-check scans and cleans prose for machine-generated residue. |
| "Is this ready to publish?" | cw-final-pass returns a ready, almost-ready, or needs-work verdict. |
| "Stress-test my argument" | cw-objections surfaces reader counterarguments; cw-panel convenes reviewer lenses. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/EveryInc/compound-writing/main/skills/cw-sedaris/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/EveryInc/compound-writing/main/skills/cw-ai-check/SKILL.md | head -12
```

After installing, start a new session and run `/cw-help` to confirm the toolbox loaded, or `/cw-scribe` to begin writing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cw-sedaris | Pass | Pass | Pass |
| cw-dev-edit | Pass | Pass | Pass |
| cw-hitchcock | Pass | Pass | Pass |
| cw-voice-check | Pass | Pass | Pass |
| cw-ai-check | Pass | Pass | Pass |
| cw-bluf | Pass | Pass | Pass |
| cw-final-pass | Pass | Pass | Pass |
| cw-thesis | Pass | Pass | Pass |
| cw-reader | Pass | Pass | Pass |
| cw-objections | Pass | Pass | Pass |
| cw-line-edit | Pass | Pass | Pass |
| cw-simplify | Pass | Pass | Pass |
| cw-panel | Pass | Pass | Pass |
| cw-outline | Pass | Pass | Pass |
| cw-interview | Pass | Pass | Pass |
| cw-hook | Pass | Pass | Pass |
| cw-analogy | Pass | Pass | Pass |
| cw-tracks | Pass | Pass | Pass |
| cw-promise | Pass | Pass | Pass |
| cw-onboarding | Pass | Pass | Pass |

The sample covers 20 of 34 indexed listings; all 60 scanner cells are Pass, with 0 Warn and 0 Fail. The remaining 14 listings have no skills.sh verdicts yet, so review those skills before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 12,009 combined installs across 34 indexed listings; 462 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- The repo README states MIT, but the repository carries no LICENSE file and GitHub reports no license; treat licensing as unconfirmed.
- The indexed listing cw-asshole (13 installs) has no matching directory in the current tree; the other 33 listings map to `skills/<name>/SKILL.md`.
- The README frames the repo for Claude Code, Codex and Antigravity; Hermes and other SKILL.md-capable agents can read the skill layer, but the plugin manifests are runtime-specific.
- Specialist reviewer skills (cw-hemingway, cw-sorkin, cw-vonnegut, cw-mom, cw-nemesis) and workflow skills (cw-draft, cw-scribe, cw-setup-project) are not listed individually in the table above.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Single Person Workflow - Solo Dev Plugin Suite Setup](/hermes/skills/catalog/shining319-claude-code-single-person-workflow-setup)
- [Argent Skills - Mobile Dev Agent Toolkit Setup](/hermes/skills/catalog/argent-mobile-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with cw-scribe rather than naming a skill; it loads context and routes to the smallest useful workflow.
- Keep voice rules (syntax, diction, tone) in VOICE.md and argument or structure rules in STYLE.md; do not duplicate guidance across files.
- Use cw-save to fold a confirmed preference into the right file instead of re-explaining it each session.
- Run cw-final-pass last; it returns an explicit verdict instead of a diff of edits.
- Treat source provenance as part of drafting, not cleanup at the end; cw-ai-check and cw-voice-check are pre-publication gates, not post-hoc band-aids.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

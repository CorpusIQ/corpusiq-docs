---
title: "Agent Slides - PowerPoint Deck Skill Suite Setup"
description: "mpuig/agent-slides: 2.1K combined installs across 7 listings; composable PowerPoint skills and a CLI for building, auditing and polishing decks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mpuig-agent-slides-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "powerpoint", "presentations", "pptx", "deck design"]
---

# Agent Slides - Setup Guide

**Source:** [mpuig/agent-slides](https://www.skills.sh/mpuig/agent-slides) via skills.sh - 2.1K combined installs across 7 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-03-15, seven skills under `skills/<name>/SKILL.md` plus a Python CLI under `src/slides_cli/`, 125 files.
**Category:** Presentation and PowerPoint automation for agents (deck building, auditing, critique, polish and template extraction).
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

mpuig/agent-slides encodes the workflow knowledge that does not fit in a system prompt: when to preflight a project, when to dry-run, how to chain extraction then build then QA, and how to recover from validation errors. Seven composable skills cover the full deck lifecycle, backed by a CLI that speaks JSON and a Python API that wraps python-pptx into a deterministic, agent-safe layer.

The skills split cleanly by job: slides-extract reads a template, slides-build renders a deck, and slides-audit, slides-critique and slides-polish catch technical, storytelling and finishing issues. slides-full runs the whole pipeline in one pass.

## Installation

Install the skills from the repository:

```bash
npx skills add https://github.com/mpuig/agent-slides
```

This installs the skills for Claude Code, Cursor, Gemini CLI or Codex CLI. The skills call `uvx --from agent-slides slides ...` under the hood, so make sure uv is available. Once installed, use `/slides-extract`, `/slides-build`, `/slides-audit` and `/slides-full` from the agent harness.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| slides-critique | 365 | Review a deck for storytelling quality, visual hierarchy and content effectiveness. |
| slides-polish | 312 | Final pass: speaker notes, metadata, sources and consistent formatting. |
| slides-audit | 300 | Technical lint: font sizes, overlaps, contrast, missing sources and layout compliance. |
| slides-build | 297 | Build a complete deck: storytelling plan, slide operations, render and QA. |
| slides-extract | 295 | Extract template contracts from a .pptx into layout catalogs and a clean base template. |
| slides-full | 293 | End-to-end pipeline: extract, preflight, build, audit, critique and polish in one pass. |
| slides-edit | 288 | Edit a deck: text edits, layout transforms and ops-based patches. |

All 7 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Every agent can write text, but a brand-compliant PowerPoint deck needs workflow knowledge that does not fit in a system prompt. This suite turns that knowledge into composable skills with a deterministic, agent-safe layer over python-pptx, so a Hermes agent can go from a written request to a presentation-ready deck without hand-tuning XML.

The CLI's declarative JSON operations with dry-run and transactional rollback matter for reliability: an agent can validate a deck before shipping and recover cleanly from a failed operation. Separating build, audit and critique lets a deck be checked for technical issues and storytelling quality as distinct passes, which maps onto how an agent should stage the work.

## Usage

| You say | What happens |
|---|---|
| "Build me a 10-slide deck on X" | slides-build produces a storytelling plan, slide operations and QA. |
| "Use this template" | slides-extract pulls layout catalogs, archetypes and a clean base template from the .pptx. |
| "Check the deck for formatting problems" | slides-audit lints fonts, overlaps, contrast and layout compliance. |
| "Review my deck for narrative flow" | slides-critique checks action titles, MECE and visual hierarchy. |
| "Change slide 3 title to X" | slides-edit patches the text on that slide. |
| "Make a polished deck from this template" | slides-full runs extract, build, audit, critique and polish end to end. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mpuig/agent-slides/main/skills/slides-build/SKILL.md | head -12
```

After installing, confirm the skills appear under your agent's skills directory, and check the CLI responds with `uvx --from agent-slides slides docs json`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| slides-critique | Pass | Pass | Pass |
| slides-polish | Pass | Pass | Pass |
| slides-audit | Warn | Pass | Pass |
| slides-build | Warn | Pass | Pass |
| slides-extract | Pass | Pass | Pass |
| slides-full | Pass | Pass | Pass |
| slides-edit | Pass | Pass | Pass |

The sample covers all 7 indexed listings: 19 Pass and 2 Warn across the three scanners. Two skills carry a Gen Agent Trust Hub Warn (slides-audit and slides-build), so read their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 2,150 combined installs across 7 indexed listings; 22 GitHub stars; MIT; last pushed 2026-03-15. Counts drift over time.
- The repository has not been pushed since March 2026, so it may lag current python-pptx and PowerPoint format changes.
- Two skills carry a Gen Agent Trust Hub Warn verdict, so review them before production use.
- Deck quality is judged by the skills' own design profiles; always open the rendered .pptx in PowerPoint or a viewer before shipping.
- Rendering needs uv available so the skills can call `uvx --from agent-slides slides`.

## Related

- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Build Sprint Skills - Full-Stack Agent Suite Setup](/hermes/skills/catalog/growthx-club-build-sprint-skills-setup)
- [Hermes Client Web UI - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/hermes-client-web-ui-setup)
- [Stably Orca - Agent Orchestration CLI Setup Guide](/hermes/skills/catalog/stablyai-orca-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run slides-extract first when you have a template, so slides-build inherits the extracted contracts.
- Use slides-full for a from-scratch deck instead of chaining the six skills by hand.
- Keep uv on PATH; every skill shells out to `uvx --from agent-slides slides`.
- Run slides-audit and slides-critique as separate passes: the first is technical, the second is narrative.
- Use the CLI dry-run before a big render to catch validation errors early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

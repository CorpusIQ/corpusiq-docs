---
title: "Awwwards Web Design Skill - Setup Guide"
description: "owenisas/awwwards-web-design: 0.2K combined installs across 1 listing; an evidence-grounded skill for designing, building and auditing Awwwards sites."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/owenisas-awwwards-web-design-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "web design", "motion", "webgl", "ui craft"]
---

# Awwwards Web Design Skill - Setup Guide

**Source:** [owenisas/awwwards-web-design](https://www.skills.sh/owenisas/awwwards-web-design) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-09-25, one skill at `skills/awwwards-web-design/SKILL.md` with data, references, recipes and scripts, 116 files.
**Category:** Awwwards-level web design, build and audit (typography, motion, WebGL, interaction)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

A single, evidence-grounded skill for designing, building and auditing websites at Awwwards Site of the Day level. It is built on a 732-site corpus of winners (575 from 2024 on), 51 forensic teardowns of recent winners, a 554-site font census and 7 cited research files, and it gives a coding agent a process (brief, direction, signature idea, system, build, QA, self-score) plus measured numbers and tested code from real award winners.

The skill ships a 10-step loop from brief to ship, 12 decision-oriented reference guides, tested framework-free recipes (Lenis + GSAP scroll choreography, View Transitions, magnetic buttons, a WebGL image hover, a three.js hero) and a re-runnable evidence pipeline. It works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Windsurf and 70+ agents.

## Installation

```bash
npx skills add owenisas/awwwards-web-design
```

Add `-g` for all projects, `-a claude-code -a codex` to pick agents, and `-y` to skip prompts. Claude Code plugin: `claude plugin marketplace add owenisas/awwwards-web-design` then `claude plugin install awwwards-web-design@owenisas-skills`. GitHub CLI: `gh skill install owenisas/awwwards-web-design awwwards-web-design --agent claude-code --scope user`. Gemini CLI: `gemini skills install https://github.com/owenisas/awwwards-web-design.git --path skills/awwwards-web-design`.

The optional scripts need Python 3.10+, uv (or pip), and a one-time Playwright browser download with `uvx --from playwright==1.63.0 playwright install chromium`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| awwwards-web-design | 204 | Design, build and audit Awwwards-level sites from a 732-site corpus, 51 teardowns and tested motion/WebGL recipes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Award-level web design is mostly craft that agents get wrong: templated heroes, weak typography, motion that hides content, and no measurement. This skill encodes measured facts (median display type, tracking, WebGL prevalence, reduced-motion coverage) and a pre-ship checklist so an agent can build to a real standard instead of a vibe.

The evidence discipline is the transferable part: every rule is backed by a corpus, teardown or measurement, and a QA loop self-scores the result. For Hermes agents, it is a working example of grounding design decisions in data and closing the loop with an audit.

The recipes are framework-free, so they drop into any stack, and the accessibility stance (only 11 of 51 recent winners ship reduced-motion rules, which makes it cheap points to win) is a concrete, measurable lever.

## Usage

| You say | What happens |
|---|---|
| "Design and build a launch site for our synth" | Loads the skill, picks a direction and signature idea, then builds the page. |
| "Audit example.com against award standards" | Returns a fix list with measured numbers instead of opinions. |
| "Our portfolio feels templated" | Picks a direction, invents a signature idea and rebuilds the hero. |
| "Add scroll choreography without breaking no-JS users" | Applies Lenis + GSAP recipes with reduced-motion and no-JS fallbacks. |
| "Give me a WebGL hero" | Uses the poster-first three.js hero recipe with performance notes. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/owenisas/awwwards-web-design/main/skills/awwwards-web-design/SKILL.md | head -12
```

After installing, confirm the skill folder includes references/, recipes/ and data/, then run a small audit to see the measured-output format.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| awwwards-web-design | Fail | Pass | Pass |

The single sampled skill scores 2 Pass and 1 Fail across the three scanners; the Fail is on Gen Agent Trust Hub, while Socket and Snyk both Pass.

## Limitations

- Snapshot data, verified 2026-12-26: 204 combined installs across 1 indexed listing; 12 GitHub stars; MIT; last pushed 2026-09-25. Counts drift over time.
- The single security verdict carries one Fail cell (Gen Agent Trust Hub).
- The optional scripts need Python 3.10+, uv and a Playwright Chromium download.
- The corpus and teardowns date from 2026-09-24/25; the raw evidence (about 600 MB of screenshots and frames) is not shipped.
- An anti-slop design law (such as pols.dev/slop.md), when installed, outranks this skill.

## Related

- [Web Design Studio - Cinematic Scroll and Motion Skills](/hermes/skills/catalog/mustbesimo-web-design-studio-setup)
- [Batu Skills - UI Craft and Motion for Web Apps Setup](/hermes/skills/catalog/batuhankarasakal-skills-setup)
- [Design Engineering Skills - UI Craft for Agents](/hermes/skills/catalog/agentsorg-design-engineering-setup)
- [Design Taste Skill - Anti-Slop Frontend Design](/hermes/skills/catalog/h3nryprod01-design-taste-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick a direction and signature idea before touching the hero; the skill's direction picker does this first.
- Run the audit mode before shipping and turn the measured gaps into a fix list.
- Ship the recipes as-is; they are tested against no-JS, reduced-motion, no-WebGL and blocked-CDN runs.
- Pair with an anti-slop design law if one is installed; the skill yields to it.
- Re-run the evidence pipeline to refresh the corpus when the shipped data ages.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

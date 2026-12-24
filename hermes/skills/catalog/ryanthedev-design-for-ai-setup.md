---
title: "Design for AI - Visual Design Doctrine Skills Setup"
description: "ryanthedev/design-for-ai: 0.5K combined installs across 11 listings; a Claude Code plugin teaching visual design, typography, color and hierarchy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ryanthedev-design-for-ai-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "visual design", "typography", "design systems"]
---

# Design for AI - Setup Guide

**Source:** [ryanthedev/design-for-ai](https://www.skills.sh/ryanthedev/design-for-ai) via skills.sh - 0.5K combined installs across 11 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 352 stars, no LICENSE file, `main` branch, last pushed 2026-07-02, plugin skills under `skills/<name>/SKILL.md` with doctrine reference files in `references/`, 103 files.
**Category:** Visual design doctrine (typography, color, composition, proportions, visual hierarchy)
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 33 Pass, 0 Warn, 0 Fail.

design-for-ai is a Claude Code plugin that teaches the design vocabulary working designers use, distilled from Design for Hackers by David Kadavy. Instead of "make it pretty", it supplies proportional systems, type scales built from ratios, color palettes built from the wheel and composition rules that create a visual anchor.

As of v4.2.0 it is a design-foundations system with one front door: a four-stage workflow (research, plan, mock, build) that takes an idea to viewable artifacts. Eight doctrine domains and visual doctrine files load deterministically per phase, and a seeded dealer plus an OKLCH palette generator keep outputs from converging on the same AI look.

## Installation

```
/plugin marketplace add ryanthedev/rtd-claude-inn
/plugin install design-for-ai@rtd
```

Update with `/plugin update design-for-ai@rtd`. The four workflow commands, two agents and four skills (prototype, clarify, usability, data-viz) are auto-discovered from the plugin's directories. `npx skills add ryanthedev/design-for-ai` is the skills.sh listing command; the README installs via the plugin marketplace instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-for-ai | 96 | The design-foundations workflow: research, plan, mock and build from idea to viewable artifact. |
| data-viz | 93 | Apply data visualization principles for chart selection, data-ink ratio and truthful encoding. |
| usability | 91 | Adjudicate operability with heuristic evaluation, Nielsen heuristics and UX laws. |
| clarify | 78 | Decompose underspecified design requests into targeted clarifying questions and a confirmed design spec. |
| prototype | 77 | Produce self-contained HTML/CSS mockups and wireframes, always a viewable file. |
| design-systems | 4 | Extend design tokens and atomic components into a governed design system. |
| ai-native | 4 | Design for agent and LLM interfaces, generative UI and no-fixed-screen layouts. |
| journey | 4 | Map how a user moves through time with JTBD, flows and page specs. |
| deceptive-patterns | 4 | Review for dark patterns and manipulative UX with an ethical lens. |
| content-design | 4 | Write interface copy, microcopy and voice-and-tone. |
| behavioral | 4 | Apply persuasion, habit loops and emotional design mechanics honestly. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Agents that generate UI converge on the statistical center of their training data: cyan heroes, uniform card grids, Inter at 16px. This plugin breaks that convergence by construction, with archetypes, a seeded dealer and an OKLCH palette generator, which is a reusable lesson for any Hermes agent that produces interfaces.

The four-stage workflow is the portable part: research the requirement, plan the phases, mock cheap and validate on pixels, then build. The review stage is dual-blind, with an isolated critique and a deterministic AI-tell detector gathering findings separately.

Every design decision traces to a citable principle from a named chapter, which is what turns a design review from opinion into evidence.

## Usage

| You say | What happens |
|---|---|
| "Research this landing page idea" | The research command builds a design spec and catches taste signals. |
| "Plan the design phases" | The plan command assigns doctrine per phase and sets done-when criteria. |
| "Mock a hero section" | prototype renders a self-contained HTML/CSS mock. |
| "Build the approved design" | The build command executes phases with review and a trust report. |
| "Is this chart truthful?" | data-viz checks encoding and chart selection. |
| "Is this interface usable?" | usability runs a heuristic evaluation. |
| "Clarify this vague design request" | clarify generates targeted questions before any design work. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/ryanthedev/design-for-ai/main/skills/clarify/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-for-ai | Pass | Pass | Pass |
| data-viz | Pass | Pass | Pass |
| usability | Pass | Pass | Pass |
| clarify | Pass | Pass | Pass |
| prototype | Pass | Pass | Pass |
| design-systems | Pass | Pass | Pass |
| ai-native | Pass | Pass | Pass |
| journey | Pass | Pass | Pass |
| deceptive-patterns | Pass | Pass | Pass |
| content-design | Pass | Pass | Pass |
| behavioral | Pass | Pass | Pass |

The sample covers all 11 listings: 33 Pass, 0 Warn, 0 Fail. Every verdict is clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-24: 459 combined installs across 11 indexed listings; 352 GitHub stars; no LICENSE file; last pushed 2026-07-02. Counts drift over time.
- The README states MIT for the skill text and code, but the repo ships no LICENSE file, so treat licensing as unresolved until one is added.
- The plugin targets Claude Code specifically; the four workflow commands run through the plugin, not through generic skill invocation.
- Six of the eleven listings (design-systems, ai-native, journey, deceptive-patterns, content-design, behavioral) are doctrine domains the workflow loads per phase, not directly invocable skills.

## Related

- [Han Skills - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/han-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Custom Plugin Node.js - 12 Skills for Claude Code](/hermes/skills/catalog/custom-plugin-nodejs-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin your taste as a deal axis (family, hue, chroma, signature) so the dealer only fills what you left open.
- Run the mock stage and react with a one-loop axis swap before committing to a full build.
- Treat the six doctrine domains as reference material, not standalone commands.
- Check the license before shipping: the README says MIT but no LICENSE file is present.
- Use the AI-tell detector in review to catch the default AI look before it ships.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

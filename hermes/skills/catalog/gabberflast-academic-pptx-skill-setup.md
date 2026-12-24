---
title: "Academic PPTX Skill - Communication-First Deck Setup"
description: "gabberflast/academic-pptx-skill: 1.7K combined installs across 1 listing; a Claude Skill for academic presentations with action titles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gabberflast-academic-pptx-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "presentations", "academic", "pptx", "deck design"]
---

# Academic PPTX Skill - Setup Guide

**Source:** [gabberflast/academic-pptx-skill](https://www.skills.sh/gabberflast/academic-pptx-skill) via skills.sh - 1.7K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 1,936 stars, MIT license, `main` branch, last pushed 2026-07-14, a single skill at the repo root (SKILL.md) with content_guidelines.md and slide_patterns.md, 6 files.
**Category:** Presentation and deck authoring (academic talks, thesis defenses, grant briefings)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

gabberflast/academic-pptx-skill is a Claude Skill for high-quality academic presentations: conference talks, seminar slides, thesis defenses and grant briefings. It overrides Claude's default design-forward presentation style and replaces it with communication-first standards for academic and analytical contexts.

The skill enforces action titles (every slide title states the takeaway), a structured argument rather than a slide collection, one exhibit per results slide, and citation standards. It works alongside Anthropic's built-in PPTX skill, which handles technical file generation, while this skill handles content, argument structure and design standards.

## Installation

The README carries no `npx skills add` line; it instructs a manual install through claude.ai. The skills.sh listing command is `npx skills add gabberflast/academic-pptx-skill`.

Manual install per the README:

1. Download the repository as a zip file (Code, then Download ZIP).
2. In claude.ai, go to Customize, then Skills, and upload the zip.
3. Confirm the skill appears in your skills list and is toggled on.

Code execution and file creation must be enabled in Settings, then Capabilities for the skill to generate slides.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-pptx | 1,745 | Build academic decks (conference talks, defenses, grant briefings) with action titles, structured argument, exhibit discipline and citation standards. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The default slide a coding agent produces is usually a topic label with a decorative layout; academic and analytical audiences read those as unfocused. This skill encodes the discipline that separates a real argument from a slide deck: situation, complication, resolution, with every title stating its takeaway so the titles alone tell the story.

For a Hermes agent, the value is a set of transferable constraints rather than a pile of templates. The ghost deck test, one exhibit per results slide, and in-text citations are rules an agent can apply even outside PPTX generation, and they keep generated decks credible for review by supervisors, committees and funders.

Because it layers on Anthropic's built-in PPTX skill rather than replacing it, an agent gets file generation for free and only needs to load this skill for the content and structure standards, keeping the incremental context cost low.

## Usage

| You say | What happens |
|---|---|
| "Make slides for my conference paper on X" | Claude detects the academic context, loads the skill and applies the guidelines before generating slides. |
| "Build a deck for my thesis defense" | Produces a defense deck with action titles and a Conclusions slide that stays up during Q&A. |
| "Create a seminar presentation about my research on Y" | Structures the talk as a logical argument and applies citation standards. |
| "Add proper citations to my borrowed figures" | Places in-text citations on every borrowed figure and appends a References slide. |
| "Make one chart the focus of my results slide" | Puts a single exhibit per slide and annotates the key finding on the chart. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gabberflast/academic-pptx-skill/main/SKILL.md | head -20
```

After installing, confirm the skill is toggled on in claude.ai and that code execution and file creation are enabled in Settings, then Capabilities.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| academic-pptx | Pass | Pass | Pass |

The single sampled skill passes all three scanners with 3 Pass, 0 Warn, 0 Fail. It is an instruction-and-guideline skill with no shipped dependencies, so the risk surface is low.

## Limitations

- Snapshot data, verified 2026-12-23: 1,745 combined installs across 1 indexed listing; 1,936 GitHub stars; MIT; last pushed 2026-07-14. Counts drift over time.
- The skill deliberately overrides Claude's default design-forward style, so it fits academic and analytical contexts and is not aimed at general marketing decks.
- Slide generation requires code execution and file creation to be enabled in Settings, then Capabilities.
- It works alongside, not in place of, Anthropic's built-in PPTX skill; file generation still relies on that skill.
- The repository also ships a PDF summary of the advice for use outside Claude, but the PDF is a summary, not the full guideline set.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Life Sciences Marketplace - Claude Code Skills](/hermes/skills/catalog/anthropics-life-sciences-setup)
- [Design Auditor - 19-Rule Design Audit Skill Setup](/hermes/skills/catalog/ashutos1997-claude-design-auditor-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the action titles in sequence before showing the deck; the ghost deck test passes when they tell the full story alone.
- Keep one exhibit per results slide and annotate the key finding directly on the chart.
- Stay within white backgrounds, a single sans-serif font and three colors maximum.
- End on a Conclusions slide that stays on screen during Q&A rather than a "Thank You" slide.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

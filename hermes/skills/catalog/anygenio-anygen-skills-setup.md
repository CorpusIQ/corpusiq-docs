---
title: "AnyGen AI Skills - Content Generation Suite Setup"
description: "anygenio/anygen-skills: 0.9K combined installs across 10 listings; modular AnyGen AI skills for slides, documents, diagrams, research and websites."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anygenio-anygen-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "content generation", "ai slides", "data analysis"]
---

# AnyGen AI Skills - Setup Guide

**Source:** [anygenio/anygen-skills](https://www.skills.sh/anygenio/anygen-skills) via skills.sh - 0.9K combined installs across 10 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 67 stars, no LICENSE file (the GitHub README states MIT), `main` branch, last pushed 2026-03-30, one skill per top-level folder (`<name>/SKILL.md`), 15 files.
**Category:** AI content generation (slides, documents, diagrams, research, data analysis, images, websites)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 20 Pass, 8 Warn, 2 Fail.

AnyGen AI Skills is a modular collection of AI-powered content generation skills built on the AnyGen API, for OpenClaw, Claude Code and Cursor. Each skill is a standalone module, so you install only what a job needs; the GitHub README also points to a combined suite skill for an all-in-one install.

Nine generators cover slides, documents, diagrams, data analysis, deep research, financial research, images, storyboards and websites. The suite calls the AnyGen API, so every generator shares one API key and one billing path.

## Installation

The GitHub README carries no `npx skills add` line; `npx skills add anygenio/anygen-skills` is the skills.sh listing command. The README's install step clones the repository into the agent's skills directory:

```bash
git clone https://github.com/AnyGenIO/anygen-skills.git ~/.claude/skills/anygen
```

OpenClaw users clone into `~/.openclaw/skills/anygen` instead. After installing, set the AnyGen API key from anygen.io/home:

```bash
export ANYGEN_API_KEY="sk-xxx"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| anygen-slide | 167 | Generate professional presentations and slides. |
| anygen-website | 152 | Build landing pages and web development. |
| anygen-doc | 138 | Generate documents and reports. |
| anygen-image | 86 | Generate design images and visual assets. |
| anygen-diagram | 85 | Generate diagrams, flowcharts and architecture diagrams (SmartDraw). |
| anygen-data-analysis | 74 | Data analysis and visualization. |
| anygen-storybook | 60 | Build visual narratives and Storybook components. |
| anygen-deep-research | 56 | Write long-form research reports. |
| anygen-financial-research | 55 | Earnings and financial analysis. |
| anygen | 10 | The combined all-in-one suite listing. |

No indexed listings fall below the table cutoff; all 10 appear above.

## Why This Matters for Hermes Agents

This suite turns the AnyGen generation API into nine task-scoped skills an agent can invoke per job, so a request for a roadmap deck, a technical design doc or a microservice diagram routes to the right generator instead of a generic prompt. The modular layout matters for builders: install only the generators you use, and keep a shorter skill list that loads faster and routes more reliably.

Research and data skills cover the analytical side: deep research reports, earnings and financial analysis, and data analysis with visualization. The image and storybook generators add visual assets, and the website generator covers landing pages. All of them call the AnyGen API, so they share one key and one billing path.

## Usage

| You say | What happens |
|---|---|
| "Make a product roadmap deck" | Loads anygen-slide and generates a presentation. |
| "Write a technical design document" | Loads anygen-doc and produces the document. |
| "Draw a microservice architecture diagram" | Loads anygen-diagram and renders the diagram. |
| "Analyze NVIDIA's latest earnings" | Loads anygen-financial-research and reports the earnings analysis. |
| "Create a visualization of sales trends" | Loads anygen-data-analysis and charts the data. |
| "Build a landing page" | Loads anygen-website and scaffolds the page. |

## Verification

Confirm a generator's skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AnyGenIO/anygen-skills/main/slide-generator/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/AnyGenIO/anygen-skills/main/website-generator/SKILL.md | head -8
```

After installing, check the folder is present in the agent's skills directory and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| anygen-slide | Fail | Pass | Pass |
| anygen-website | Pass | Warn | Pass |
| anygen-doc | Pass | Warn | Pass |
| anygen-image | Pass | Warn | Pass |
| anygen-diagram | Pass | Warn | Pass |
| anygen-data-analysis | Pass | Warn | Pass |
| anygen-storybook | Pass | Pass | Pass |
| anygen-deep-research | Pass | Warn | Warn |
| anygen-financial-research | Pass | Warn | Pass |
| anygen | Pass | Pass | Fail |

The sample covers all 10 indexed listings, with 20 Pass, 8 Warn and 2 Fail across the three scanners. The two Fail cells are anygen-slide (Gen Agent Trust Hub) and anygen (Snyk); the Warn cells sit mostly in the Socket and Snyk columns.

## Limitations

- Snapshot data, verified 2026-12-30: 883 combined installs across 10 indexed listings; 67 GitHub stars; no LICENSE file; last pushed 2026-03-30. Counts drift over time.
- The GitHub README's License section states MIT, but no LICENSE file ships in the repository; treat the license as stated but unverified in-tree.
- Every generator calls the AnyGen API, so it needs an ANYGEN_API_KEY and incurs API usage.
- The skills.sh listing names use an anygen- prefix while the repository folders drop it (anygen-slide vs slide-generator).
- Install commands use the AnyGenIO casing; the skills.sh source and URL use lowercase anygenio.

## Related

- [Open Slide - Agent Slide Framework Setup](/hermes/skills/catalog/open-slide-open-slide-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [Slide Design Skill - AI Presentation Engine Setup](/hermes/skills/catalog/slidespeak-slide-design-skill-setup)
- [Codex PPT Skill - Image-Based Slide Decks](/hermes/skills/catalog/codex-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the generators a job needs; each is a standalone module.
- Set ANYGEN_API_KEY once in the environment; every generator reads the same key.
- Pick the generator by task (slide, doc, diagram, research, data, image, storybook, website) rather than by skill name.
- Use anygen-deep-research or anygen-financial-research for analysis-heavy requests and anygen-data-analysis for tabular or chart output.
- Point your agent at the GitHub README's usage examples for the exact phrasing each generator expects.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

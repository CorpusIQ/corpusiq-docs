---
title: "DemoLab - Gemini Demo Build Skills Setup"
description: "google-gemini/demolab: 9.4K combined installs across 2 indexed listings, Gemini team skills for frontend web design and deep research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/demolab-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "gemini", "frontend design", "research"]
---

# DemoLab - Setup Guide

**Source:** [google-gemini/demolab](https://www.skills.sh/google-gemini/demolab) via skills.sh - 9.4K combined installs across 2 indexed listings

**GitHub:** [google-gemini/demolab](https://github.com/google-gemini/demolab), 4,268 stars, Apache-2.0 license, branch main, last pushed 2026-11-27, not archived. The two skills ship as SKILL.md files under skills/.

**Category:** Gemini - frontend design and deep research skills from the Gemini team

**Quality Tier:** 🟡 Yellow. 2 of 2 skills sampled: 5 Pass, 1 Warn, 0 Fail verdicts across the three scanners.

DemoLab is a library of creative, frontend, and experimental agent skills built and tested by the Gemini team for designing and building standout apps, web interfaces, and interactive demos. It hosts two skills: gemini-frontend-design for polished websites and web apps, and deep-research for broad, multi-angle investigations on complex topics.

In the team's own evaluations, deep-research output was preferred by judges more than 90% of the time across hundreds of blind tests, and gemini-frontend-design was preferred over frontend designs without skills 67% of the time and over popular third-party frontend design skills 75% of the time.

## Installation

The recommended install is one skill at a time with the Vercel skills CLI:

```bash
npx skills add google-gemini/demolab --skill deep-research
npx skills add google-gemini/demolab --skill gemini-frontend-design
```

Browse and install interactively with npx skills add google-gemini/demolab --list.

The README also documents Context7, Antigravity, Claude Code, Cursor, and Codex:

```bash
npx ctx7 skills install /google-gemini/demolab deep-research
agy plugin install https://github.com/google-gemini/demolab
codex plugin marketplace add https://github.com/google-gemini/demolab
codex plugin add demolab@demolab
```

Claude Code: /plugin marketplace add google-gemini/demolab, then /plugin install demolab@demolab. Cursor: /add-plugin google-gemini/demolab.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gemini-frontend-design | 5,766 | Design and build polished websites and web apps, covering layout, color, typography, imagery, and motion |
| deep-research | 3,659 | Multi-angle research on complex topics with parallel searches, primary-source checks, and cited reports |

All 2 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

DemoLab is a compact reference for how a single-purpose skill can materially change output quality. gemini-frontend-design encodes a full design system as guidance rather than code: it commits to a tailored visual direction, holds typography to a three-size body discipline, art-directs imagery, and ends with a visual critique checklist, so an agent produces a designed page instead of a beige default. deep-research turns a vague question into a bounded plan: it orients on scope first, splits the topic into parallel search tracks, keeps evidence primary, resolves gaps, and writes a cited report. Both skills state what they are for and, just as importantly, what not to use them for, which is the discipline a Hermes agent can copy: match the skill to the task, then verify the rendered result before finishing.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page for my app" | gemini-frontend-design commits to a tailored visual direction and builds the page |
| "Research the state of X for me" | deep-research decomposes the topic and runs parallel search tracks before synthesizing a cited report |
| "Redesign this web interface" | gemini-frontend-design follows its layout, color, typography, imagery, and motion guidance |
| "Compare these two approaches" | deep-research runs independent angles and returns a cited comparison |
| "Check my page visually before I ship" | gemini-frontend-design audits the rendered site against its pre-delivery checklist |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/google-gemini/demolab/main/skills/deep-research/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gemini-frontend-design | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |

Across the 2 sampled skills there are 5 Pass and 1 Warn cells. deep-research carries the single Snyk Warn; gemini-frontend-design passes all three scanners. Both skills are Apache-2.0, and the repository is not an officially supported Google product.

## Limitations

- Snapshot data, verified 2026-12-02: 9,425 combined installs across 2 indexed listings; 4,268 GitHub stars; Apache-2.0 license; last pushed 2026-11-27. Counts drift over time.
- Only two skills ship, and both are single-domain: frontend design and research.
- This is not an officially supported Google product and is not eligible for the Google Open Source Software Vulnerability Rewards Program.
- deep-research carries a single Snyk Warn; re-check before relying on it in production.
- The frontend skill is drafted to get the best out of Gemini 4 models, so its guidance is written for that model family.

## Related

- [Gemini Skills - Official Google AI Development Suite Setup](/hermes/skills/catalog/gemini-skills-setup)
- [Gemini CLI Skills - Repository Workspace Pack](/hermes/skills/catalog/gemini-cli-skills-setup)
- [NotebookLM - Unofficial Gemini Notebook CLI and Skill Setup](/hermes/skills/catalog/notebooklm-py-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install skills one at a time with --skill so only the one you need loads into context.
- Read a skill's full SKILL.md before relying on it; both skills carry the exact phrasings that trigger them.
- Use gemini-frontend-design's visual critique step to inspect the rendered page, not just the code.
- Reserve deep-research for broad or multi-angle questions; use a plain lookup for single facts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Omerr Claude Skills - Marp Deck Setup"
description: "omerr/claude-skills: 0.3K combined installs across 1 listing; a Marp slide-deck skill for interview-driven presentations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/omerr-claude-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "marp", "presentation", "slides"]
---

# Omerr Claude Skills - Setup Guide

**Source:** [omerr/claude-skills](https://www.skills.sh/omerr/claude-skills) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 9 stars, no LICENSE file, `main` branch, last pushed 2026-07-13, one skill at `skills/create-marp-deck/SKILL.md` with slash commands under `commands/`, 95 files.
**Category:** Presentation and slide-deck authoring (Marp Markdown with HTML and PPTX export, plus a code review command)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

omerr/claude-skills is a small collection of Claude Code slash commands. The single skills.sh listing, create-marp-deck, is a presentation builder powered by Marp (the Markdown Presentation Ecosystem) that interviews the user first, then produces a structured deck with gradient section dividers, breadcrumb navigation and automatic HTML and PPTX export.

The repository also ships a `/cr` multi-pass code review command for the current branch's open pull request. That command is not indexed on skills.sh, so it does not appear in the install counts here.

## Installation

Install via skills.sh, or clone and symlink the slash commands by hand:

```bash
npx skills add Omerr/claude-skills
```

Manual options:

```bash
git clone https://github.com/Omerr/claude-skills.git ~/claude-skills
ln -s ~/claude-skills/commands/create-marp-deck.md ~/.claude/commands/
ln -s ~/claude-skills/commands/cr.md ~/.claude/commands/
```

You can also copy individual files with `cp commands/create-marp-deck.md ~/.claude/commands/` or scope them to one project with `cp commands/*.md your-project/.claude/commands/`. The deck requires `npm install -g @marp-team/marp-cli` (or an `npx` fallback); the mobile-friendly build adds `pip install markdown-it-py`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-marp-deck | 345 | Build a Marp slide deck through an interview-driven workflow, with gradient dividers, breadcrumbs and HTML/PPTX export. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill's interview-first design is the point: it asks about goal, audience, key points, data and constraints before a single slide exists, so the agent commits to a story and structure instead of dumping bullets into a template.

It also bakes in opinionated conventions that make a deck actually presentable: one idea per slide, three to five bullets max, and color-coded sections. For a builder, that is a small, copyable set of rules an agent can follow without the full skill.

The mobile build is a concrete, non-obvious fix: Marp's HTML export renders every slide as a fixed stage, so on a phone body text collapses to about seven pixels. The bundled script rebuilds a mobile.html that reflows the deck into a normal responsive document while keeping the deck's own section-divider gradients.

## Usage

| You say | What happens |
|---|---|
| "Build a deck for my API rate limiting talk" | Loads create-marp-deck and interviews you about goal, audience, key points and data first. |
| "Make the slides look consistent" | Applies gradient section dividers, breadcrumb navigation and color-coded sections. |
| "Export this deck to PPTX" | Runs Marp export to produce HTML and PPTX output. |
| "I want to share this deck as a link" | Builds index.html for desktop plus a mobile.html that reflows for phones. |
| "Review my open pull request" | Runs the /cr command through its four review passes. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/omerr/claude-skills/main/skills/create-marp-deck/SKILL.md | head -8
```

After installing, check the skill appears under `~/.claude/commands/` (or the project's `.claude/commands/`) and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-marp-deck | Pass | Warn | Warn |

The sample covers the single indexed listing, with 1 Pass, 2 Warn and 0 Fail across the three scanners. Both Warn cells land in Socket and Snyk on create-marp-deck. The repository has no LICENSE file even though its README labels the project MIT, so treat the exact license terms as unconfirmed.

## Limitations

- Snapshot data, verified 2027-01-01: 345 combined installs across 1 indexed listing; 9 GitHub stars; no LICENSE file; last pushed 2026-07-13. Counts drift over time.
- The README says MIT, but the repository has no LICENSE file, so the terms are not confirmed by the repository metadata.
- The `/cr` code review command is in the repository but is not a skills.sh listing, so it has no install count or verdict here.
- The deck needs the Marp CLI installed globally, and the mobile build needs an extra Python package.
- The skill is single-purpose; it does not cover data fetching or other slide engines.

## Related

- [Presentation Skill - Editable PowerPoint Deck Setup](/hermes/skills/catalog/siril9-presentation-skill-setup)
- [Slide Design Skill - AI Presentation Engine Setup](/hermes/skills/catalog/slidespeak-slide-design-skill-setup)
- [Agent Slides - PowerPoint Deck Skill Suite Setup](/hermes/skills/catalog/mpuig-agent-slides-setup)
- [PPT Agent Skills - Code-Driven Presentation Generation Setup](/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the Marp CLI before the first run so the skill can export HTML and PPTX without falling back to npx every time.
- Answer the interview questions fully; the deck quality depends on the goal, audience and data you give up front.
- Use the mobile.html build when the deck will be shared as a link on phones.
- Fork and adapt the skill: the color palette, font sizes and interview questions are meant to be changed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

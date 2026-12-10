---
title: "Game Design Document Skill - Setup Guide"
description: "ityes22/game-design-document: 1.3K combined installs across 1 indexed listing; generate publisher-grade game design documents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ityes22-game-design-document-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "game design", "gamedev", "documentation"]
---

# Game Design Document Skill - Setup Guide

**Source:** [ityes22/game-design-document](https://www.skills.sh/ityes22/game-design-document) via skills.sh - 1.3K combined installs across 1 indexed listing; surfaced in the December 10, 2026 sweep

**GitHub:** [ityes22/game-design-document](https://github.com/ityes22/game-design-document), 7 stars, NOASSERTION (the repo ships a LICENSE.txt declaring Apache 2.0), branch main, last pushed 2026-03-09, not archived. One skill lives at the repository root as SKILL.md with eight section templates, four export scripts, and three example outlines.

**Category:** Game design document generation for agents.

**Quality Tier:** 🟢 Green. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill; every sampled listing passes all three auditors.

ityes22/game-design-document is a community skill that turns a game concept, from a one-line idea to a half-developed vision, into a 40 to 80 page Game Design Document in .docx, .pdf, and .pptx formats. It runs a four-phase workflow: a structured discovery interview, a tailored 19-section outline for approval, content generation at publisher-grade quality, and export through Python scripts.

The skill ships eight section templates, four export scripts, and three example outlines across supported genres including roguelike, RPG, FPS, strategy, mobile F2P, and hybrid titles. It is an independent community project, not an official Anthropic product, and is designed to work with Claude via Claude.ai, Claude Code, or the Anthropic API.

## Installation

Clone the repository for Claude Code:

```bash
git clone https://github.com/ityes22/game-design-document.git
cd game-design-document
```

For Claude.ai, zip the game-design-document folder with zip -r game-design-document.zip game-design-document/, then upload it through Settings, then Skills, then Upload Skill. Install the Python dependencies before running the export scripts:

```bash
pip install python-docx fpdf2 python-pptx
```

or the pinned requirements file:

```bash
pip install -r requirements.txt
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-design-document | 1,256 | Generating 40 to 80 page game design documents (.docx, .pdf, .pptx) from a game concept. |

No indexed listings fall below the threshold; the single indexed listing appears above.

## Why This Matters for Hermes Agents

Game design documents are long, structured, and full of genre-specific conventions, so a generic agent asked for one tends to emit vague filler with no reusable structure. This skill replaces that with a deterministic pipeline: a discovery interview that pins down the concept before writing, an outline the user approves, and per-section content targets of 2,000 to 8,000 words with parameter tables and designer notes.

The export layer is the payoff. Four Python scripts turn the finished content into a styled Word document, a print-ready PDF, a 10 to 12 slide pitch deck, and a one-page concept sheet, so the same underlying work reaches publishers, investors, and cold outreach without reformatting.

For a builder, the templates and section registry are a clean, copyable pattern: each section declares a name, order, word target, and template file, which is exactly how an agent should structure a document-generation skill.

## Usage

| You say | What happens |
|---|---|
| Create a GDD for my roguelike deckbuilder | The skill runs the discovery interview, proposes an outline, then writes and exports the document. |
| Generate a pitch deck for my game | generate_pitch_deck_pptx.py builds a 10 to 12 slide deck. |
| Write just the mechanics for my card combat system | The skill uses the mechanics specification template for per-mechanic documentation. |
| Make a one-page pitch | generate_one_pager_pdf.py produces a single-page concept sheet. |
| Expand my existing mechanics doc into a full GDD | The skill generates the remaining sections around the existing content. |
| Export the GDD as a Word document | generate_gdd_docx.py produces the .docx with TOC, styles, and tables. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/ityes22/game-design-document/main/SKILL.md | head -20
```

The SKILL.md path resolves (HTTP 200). After installing, confirm the skill folder is present in the cloned repository:

```bash
ls game-design-document
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-design-document | Pass | Pass | Pass |

1 of 1 sampled listings carries real verdicts and passes all three auditors.

## Limitations

- Snapshot data, verified 2026-12-10: 1,256 combined installs across 1 indexed listing; 7 GitHub stars; NOASSERTION (the repo ships a LICENSE.txt declaring Apache 2.0); last pushed 2026-03-09. Counts drift over time.
- GitHub reports NOASSERTION while the repository ships a LICENSE.txt that declares Apache 2.0; treat the license as source-declared and confirm the terms before redistributing.
- This is a community project, not an official Anthropic product, and is documented for Claude via Claude.ai, Claude Code, and the Anthropic API.
- The export scripts require Python 3.10 or later and the python-docx, fpdf2, and python-pptx packages.
- The example outlines contain fictional market statistics and KPIs; do not reuse those numbers without independent verification.

## Related

- [Game Developer Plugin - 21 Game Dev Skills Setup](/hermes/skills/catalog/custom-plugin-game-developer-setup)
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [Novel to Game - Agent Skills for Story-Driven Games](/hermes/skills/catalog/novel-to-game-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Answer the discovery interview as specifically as you can; a few minutes of input prevents a full rework later.
- Approve the 19-section outline before full writing begins and skip any sections that do not apply to your genre.
- Pin the Python dependencies from requirements.txt so the export scripts behave consistently across machines.
- Pre-configure a genre default in the session opener when you build the same genre repeatedly, and ask it to expand the sections you care about.
- Export the pitch deck and one-pager from the same content as the full GDD so the messaging stays consistent.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

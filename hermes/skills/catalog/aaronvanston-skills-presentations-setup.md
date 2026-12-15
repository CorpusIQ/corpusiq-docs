---
title: "Presentations Skills - Bold Minimal Deck Workflow Setup"
description: "Setup guide for aaronvanston/skills-presentations: 1.9K combined installs across 5 listings; outline, content, design and pitch-deck skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aaronvanston-skills-presentations-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "presentations", "slide decks", "pitch deck", "speaker notes"]
---

# Presentations Skills - Bold Minimal Deck Workflow Setup

**Source:** [aaronvanston/skills-presentations](https://www.skills.sh/aaronvanston/skills-presentations) via skills.sh - 1.9K combined installs across 5 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 19 stars, MIT license, `main` branch, last pushed 2026-02-19. Five skills at `skills/<name>/SKILL.md`; the README notes the skills were consolidated into a single skill at aaronvanston/agent-skills and this repository is kept for backwards compatibility.

**Category:** Presentations and slide decks

**Quality Tier:** 🟢 Green. 5 of 5 sampled skills, 3 scanners each: 15 Pass, 0 Warn, 0 Fail.

aaronvanston/skills-presentations encodes a bold, minimal presentation methodology as five skills that take a deck from outline to content to design to speaker notes, with a dedicated pitch-deck skill for the async investor case. The style is opinionated: dark-mode defaults, black backgrounds with white text, bold statement headlines, and minimal on-slide copy.

The five skills are meant to chain together, outline first, then content, design and notes. The author consolidates this repository into a single skill at aaronvanston/agent-skills, so this suite is kept here for backwards compatibility rather than active development.

## Installation

```bash
npx skills add aaronvanston/skills-presentations
```

The repository works with Claude Code, Codex, Cursor and other AI coding assistants. Manual install: clone the repository and copy `skills/*` into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| presentation-design | 854 | Visual layout, typography hierarchy and color for dark-mode slides. |
| presentation-pitch-deck | 372 | Standalone investor pitch decks built on Sequoia and YC frameworks. |
| presentation-content | 333 | Bold, minimal slide copy: headlines, body text and bullet points. |
| presentation-outline | 204 | Structured outlines with bold statement slides and a narrative arc. |
| presentation-notes | 148 | Speaker notes and talking points for conversational, off-the-cuff delivery. |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Most agents can produce a deck outline, but the output defaults to generic, text-heavy slides. These skills encode a specific taste: black backgrounds, high contrast, bold statement headlines, and copy written to be spoken rather than read. A Hermes agent that adopts them produces presentations that look deliberate instead of template-generated.

The pipeline structure is the real value. Outline sets the narrative arc, content writes the slide copy, design applies layout and typography, and notes prepare the speaker, so one request can carry a deck from idea to delivery without style drift between stages. The pitch-deck skill handles the special case where a deck must stand alone without a presenter, following traction-first Sequoia and YC structure.

These are presentation and communication skills, not code generation. They fit agents that draft decks, talk tracks and pitch materials for builders and operators.

## Usage

| You say | What happens |
|---|---|
| "Outline a presentation about our launch" | presentation-outline produces bold statement slides and a clear narrative arc. |
| "Write the content for these slides" | presentation-content drafts punchy headlines and minimal body copy. |
| "How should this slide look?" | presentation-design gives layout, typography and color guidance for dark mode. |
| "Write speaker notes for this deck" | presentation-notes produces scannable talking points for live delivery. |
| "Create an investor pitch deck" | presentation-pitch-deck builds a traction-first deck that stands alone. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/aaronvanston/skills-presentations/main/skills/presentation-outline/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| presentation-design | Pass | Pass | Pass |
| presentation-pitch-deck | Pass | Pass | Pass |
| presentation-content | Pass | Pass | Pass |
| presentation-outline | Pass | Pass | Pass |
| presentation-notes | Pass | Pass | Pass |

The sample covers 5 of 5 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,911 combined installs across 5 indexed listings; 19 GitHub stars; MIT; last pushed 2026-02-19. Counts drift over time.
- The README states the skills were consolidated into a single skill at aaronvanston/agent-skills; this repository is kept for backwards compatibility and may not receive further updates.
- The style is deliberately opinionated (dark mode, minimal text, bold statements) and reflects the author's personal presenting style, so it may need adaptation for other house styles.
- No updates since February 2026; the workflow is stable but recent presentation tooling changes are not reflected.

## Related

- [JEO Skills - Presentation and Document Suite](/hermes/skills/catalog/jeo-skills-setup)
- [powerpoint - Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/powerpoint-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the skills as a pipeline: outline, then content, then design, then notes.
- Tell the agent which skill to use; naming the stage avoids style drift between outline and slides.
- Use presentation-pitch-deck only for async decks an investor will read without you present.
- Keep slide copy minimal; if a line takes more than five seconds to read, cut it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

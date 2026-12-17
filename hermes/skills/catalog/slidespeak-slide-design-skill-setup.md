---
title: "Slide Design Skill - AI Presentation Engine Setup"
description: "slidespeak/slide-design-skill: 0.4K combined installs across 1 listing; describe a deck and style, renders 1920x1080 HTML slides."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/slidespeak-slide-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "presentation", "slide design", "html", "deck"]
---

# Slide Design Skill - Setup Guide

**Source:** [slidespeak/slide-design-skill](https://www.skills.sh/slidespeak/slide-design-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 51 stars, MIT license, `main` branch, last pushed 2026-06-25, SKILL.md at the repo root plus eight internal style directories under skills/.
**Category:** Presentation design / AI slide-deck generation
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

slidespeak/slide-design-skill ships a single skill that acts as an AI presentation engine. Describe the deck topic and how it should look, in a few words, a reference site, a brand URL, or a moodboard, and it derives a bespoke visual style, plans the slides, and renders polished 1920x1080 HTML with real charts, tables, and AI or stock imagery.

Style is discovered, not chosen: there is no theme menu or template to pick from. AI imagery is optional; set a FAL_KEY to generate consistent on-brand images across the deck, and without a key the skill still runs end to end.

## Installation

```bash
npx skills add SlideSpeak/slide-design-skill
```

For local development of the engine itself:

```bash
npm install
npm test
npx tsx scripts/render-fixture.mts opex scripts/opex-deck.json /tmp/opex.html
npm run measure:occupancy /tmp/opex.html
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| slide-design-skill | 384 | Design and render on-brand presentation decks: derive a style from a brief, plan the slides, and render 1920x1080 HTML with charts, tables, and imagery. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most slide-generation tools pick from a fixed theme menu, which produces decks that look like every other deck. slide-design-skill inverts that: the style is derived from the brief, so each deck gets its own tokens, templates, and look. For Hermes agents, the practical value is an end-to-end pipeline that takes a short brief and returns rendered 1920x1080 HTML with real charts, tables, and imagery rather than placeholder boxes. The engine enforces design quality in code, with gates for style validation, slide-tree validation, content lint, occupancy, and brand guard, so the output is checked, not just generated. AI imagery is optional and gated behind a FAL_KEY, keeping cost and consistency under the operator's control. The output is HTML, which agents can hand off for further editing or export.

## Usage

| You say | What happens |
|---|---|
| "Make me a pitch deck for an investor" | The agent derives a style from the brief and renders the deck as HTML slides. |
| "Design slides that look like stripe.com" | The agent uses the brand URL as style input and generates a matching look. |
| "Turn this data into a report deck" | The agent plans the slides and renders real charts and tables. |
| "Generate consistent imagery across the deck" | The agent uses fal.ai with your FAL_KEY for on-brand visuals. |
| "Improve my existing deck" | The agent re-plans and re-renders against the design quality gates. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `slide-design-skill` name:

```bash
curl -fsSL https://raw.githubusercontent.com/slidespeak/slide-design-skill/main/SKILL.md | head -8
```

The repo also holds eight internal style directories under skills/ (academic, consulting, kanagi, and others) that anchor quality and act as few-shot material for the style generator.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| slide-design-skill | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. slide-design-skill carries Pass on all three scanners (Gen Agent Trust Hub, Socket, and Snyk).

## Limitations

- Snapshot data, verified 2026-12-16: 384 combined installs across 1 indexed listing; 51 GitHub stars; MIT license; last pushed 2026-06-25. Counts drift over time.
- Needs a host LLM plus a Node toolchain (npm, tsx) for local rendering.
- AI imagery requires a FAL_KEY on fal.ai, a paid service; without it decks render without AI images.
- Output is HTML; PPTX or PDF export relies on the repo's conversion scripts.
- The repo is large (about 180 files), most of it the engine and smoke-test scripts rather than the skill itself.

## Related

- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup)
- [Codex PPT Skill - Image-Based Slide Decks](/hermes/skills/catalog/codex-ppt-skill-setup)
- [Presentations Skills - Bold Minimal Deck Workflow Setup](/hermes/skills/catalog/aaronvanston-skills-presentations-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give the brief a style signal (a brand URL or "like X") so the engine has a look to derive.
- Set FAL_KEY only when you want AI imagery; decks render fine without it.
- Review the rendered HTML and iterate on feedback rather than expecting a one-shot result.
- Use npm run measure:occupancy to catch underfilled slides before shipping.
- Design rules are enforced by code gates (npm test), not just prompt wording.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

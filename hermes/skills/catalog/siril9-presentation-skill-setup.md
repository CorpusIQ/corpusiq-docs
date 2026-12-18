---
title: "Presentation Skill - Editable PowerPoint Deck Setup"
description: "siril9/presentation-skill: 0.8K combined installs across 1 listing; build content-led, editable PowerPoint decks with charts, tables and visual QA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/siril9-presentation-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "powerpoint", "pptx", "presentation", "deck design"]
---

# Presentation Skill - Setup Guide

**Source:** [siril9/presentation-skill](https://www.skills.sh/siril9/presentation-skill) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 117 stars, MIT license, main branch, last pushed 2026-12-09, a skill at plugins/presentation-skill/skills/presentation-skill/SKILL.md with references/, scripts/, templates/ and schemas/ (758 files).
**Category:** Presentation / slide deck generation
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

siril9/presentation-skill treats a slide deck like code: an outline.json is the source, scripts build an editable .pptx, and a validation loop checks layout, density and design taste before delivery. It targets content-led decks for scientific, lab, clinical, consulting, board, investor, editorial, policy and operational audiences.

The skill ships a pptxgenjs renderer with 16 content variants plus title and section slides, 13 style-family presets, eight full-deck composition grammars, a descriptor-only style corpus and a layered QA loop with hash-bound visual review receipts. It installs as a skills.sh skill, a Codex plugin marketplace, or a local git checkout.

## Installation

Install the skill with skills.sh for any supported coding agent:

```bash
npx skills add https://github.com/siril9/presentation-skill \
  --skill presentation-skill
```

Install as a Codex plugin marketplace, then open /plugins in Codex and install presentation-skill:

```bash
codex plugin marketplace add siril9/presentation-skill --ref v0.14.0
```

For a local checkout:

```bash
git clone https://github.com/siril9/presentation-skill \
  "${CODEX_HOME:-$HOME/.codex}/skills/presentation-skill"
cd "${CODEX_HOME:-$HOME/.codex}/skills/presentation-skill"
npm install
npm run setup:python
npm run doctor
```

Core generation needs Python and Node; render-based verification also uses LibreOffice soffice and Poppler pdftoppm when available.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| presentation-skill | 770 | Build, edit, redesign and verify content-led, editable PowerPoint decks with pptxgenjs variants, presets and a layered QA loop. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent-built decks pass automated checks and still look bad: dead whitespace, centered body text, the same card layout repeated, generic stock-icon clusters. presentation-skill attacks that directly by keeping the model in charge of argument and composition while the skill supplies editable geometry, presets and a QA loop that catches layout regressions before delivery.

The source-first contract is the key idea for builders. outline.json is the source of truth, the .pptx is a build artifact, and edits go to the source files rather than the binary. That makes decks reproducible, diffable and re-renderable, which is how code-driven agents should treat any generated document.

The QA layer is unusually explicit: geometric checks (overflow, overlap, contrast, margins), optional rendered-image inspection, and content checks for placeholders and lost captions, units and data. A deck is not ready until the deterministic gate passes and rendered slides have been reviewed, with receipts bound to exact file hashes so a rebuild cannot reuse stale approval.

## Usage

| You say | What happens |
|---|---|
| "Build a 7-slide editable deck on Q3 retention" | Emits a quick-deck brief, then a build, render and QA pass over the generated .pptx. |
| "Make a board memo with a variance chart and owner table" | Routes to the board preset and the chart and table variants, with the QA gate before delivery. |
| "Redesign this existing deck in a lab-report style" | Inspects the deck into stable slide and shape IDs and rebuilds it under the lab preset. |
| "Give me a scientific figure slide from this CSV" | Uses the scientific-figure variant with subfigure labels and a measured interpretation sidebar. |
| "Check this deck for crowded text and bad contrast" | Runs the layout and design QA scripts and reports findings. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/siril9/presentation-skill/main/plugins/presentation-skill/skills/presentation-skill/SKILL.md | head -12
```

After a local install, run `npm run doctor` to validate the Python runtime and imports, then build a small deck with `python3 scripts/present.py finalize` and confirm the QA gate output before relying on the skill for delivery.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| presentation-skill | not parsed | not parsed | not parsed |

All three scanners returned not parsed for the single sampled skill, so there are no skills.sh verdicts to cite. The skill runs many local Python and Node scripts plus optional renderers, so review the SKILL.md and scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 770 combined installs across 1 indexed listing; 117 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- skills.sh returned not parsed for all three scanners on the sampled skill, so there is no automated security verdict to lean on.
- The repo is large (758 files) and depends on Python and Node plus optional LibreOffice and Poppler for render-based verification.
- Content checks verify structure and source retention, not factual accuracy of the deck's claims.
- The repo describes itself as a public GitHub skill and self-published Codex marketplace, not an assertion of official marketplace curation.

## Related

- [Slide Design Skill - AI Presentation Engine Setup](/hermes/skills/catalog/slidespeak-slide-design-skill-setup)
- [Presentations Skills - Bold Minimal Deck Workflow Setup](/hermes/skills/catalog/aaronvanston-skills-presentations-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [Marswave Skills - Voice, TTS and Slides Setup](/hermes/skills/catalog/marswaveai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Write outline.json first and fix the source files, never the .pptx artifact.
- Run the QA gate with the fast path for iteration, then drop it for the full render-and-inspect pass.
- Use a hash-bound visual review receipt for high-stakes delivery so a rebuild cannot reuse stale approval.
- Choose a preset that fits the topic before building, and use workspace mode for decks you will iterate or audit later.
- Keep render-based verification optional on machines without LibreOffice; core generation works without it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

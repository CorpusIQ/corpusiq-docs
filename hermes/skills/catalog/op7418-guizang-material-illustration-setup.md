---
title: "Guizang Material Illustration - Labeled Diagram Skill Setup"
description: "op7418/guizang-material-illustration: 1.8K combined installs across 1 listing; generates labeled explanatory diagrams and beautifies charts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/op7418-guizang-material-illustration-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "diagrams", "charts", "illustration"]
---

# Guizang Material Illustration - Setup Guide

**Source:** [op7418/guizang-material-illustration](https://www.skills.sh/op7418/guizang-material-illustration) via skills.sh - 1.8K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 1,331 stars, no LICENSE file, `main` branch, last pushed 2026-07-07, a single root `SKILL.md` with `references/` (6 files) and `assets/` (13 files).
**Category:** Image generation / diagramming / chart design
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Guizang Material Illustration is a single Claude Code / Codex skill that turns articles, notes, chart screenshots, product concepts, reports, teaching material and ideas into labeled, material-style illustrations. It solves the "middle image" problem: the center visual that makes a social card, slide or document explain itself, rather than a pretty but meaningless decoration.

The skill does three jobs: explanatory diagrams (concepts, flows, mechanisms and system relations drawn with short labels), chart beautification (extract the semantics from a screenshot or raw data and regenerate a propagation-friendly material chart), and reference-assisted output (look up cold concepts, brands, models, scientific apparatus and historical objects before drawing, so structures are not wrong). It is the companion to guizang-social-card-skill, which handles the full card layout.

## Installation

One command:

```bash
npx skills add https://github.com/op7418/guizang-material-illustration --skill guizang-material-illustration
```

Or clone it into the agent skills directory:

```bash
git clone https://github.com/op7418/guizang-material-illustration.git ~/.claude/skills/guizang-material-illustration
```

Confirm the layout is intact: `ls ~/.claude/skills/guizang-material-illustration/` should show `SKILL.md`, `assets/` and `references/`. To update an existing clone, `git pull` inside the directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| guizang-material-illustration | 1,799 | Labeled explanatory diagrams, chart beautification and reference-assisted illustration in a material 3D style. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent-generated images look decorative because they carry no readable labels. This skill's core rule is that explanation images need short labels, arrows, legends and data annotations drawn inside the image, so the picture carries meaning instead of relying on a caption.

For chart work, the skill extracts chart type, title, axes, units, category order, values and error bars before redrawing, and it refuses to invent data. That is the right posture for an agent: semantics first, style second. The reference-search step is equally useful for agents, since it fixes the "draw it wrong" failures that happen when a model guesses what a PKCE flow or a Panopticon looks like.

The division of labor is clean: this skill makes the center image, while the social card and PPT skills own the page layout. For any agent producing slides, cards or docs, splitting image generation from layout is a pattern worth adopting.

## Usage

| You say | What happens |
|---|---|
| "Turn this product description into a labeled mechanism diagram" | The skill reads the material, picks a diagram type and generates a labeled illustration. |
| "Redraw this bar chart in the Guizang style, keep data and axes" | Chart beautification extracts the semantics and regenerates the chart. |
| "Explain PKCE with a flow diagram, look up references first" | Reference gathering runs, then the skill draws the flow correctly. |
| "Make a lever diagram for this elementary science lesson" | The skill labels fulcrum, effort, load and arm in an education diagram. |
| "Generate the center image for a 3:4 card" | The skill produces the center illustration to hand to the social card skill. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/op7418/guizang-material-illustration/main/SKILL.md | head -12
```

After installing, confirm the reference files are present so the QA and style rules load:

```bash
ls ~/.claude/skills/guizang-material-illustration/references/
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| guizang-material-illustration | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings: 2 Pass, 1 Warn and 0 Fail. The single Warn is Snyk. The skill is prompt and reference text that drives an image model, with no code to execute, so review the prompt templates before use.

## Limitations

- Snapshot data, verified 2026-12-19: 1,799 combined installs across 1 indexed listing; 1,331 GitHub stars; no LICENSE file; last pushed 2026-07-07. Counts drift over time.
- The README is Chinese-first; the skill defaults to Chinese in-image labels (English labels are supported but not the default).
- There is no LICENSE file in the repo, so treat the skill as unlicensed until you confirm terms with the author.
- The skill only produces the center illustration; full card layout needs the companion guizang-social-card-skill, and full PPT structure needs a PPT skill.
- Image generation depends on an agent's image capability (GPT-Image, imagegen or equivalent); the skill writes prompts and QA checks but does not render images itself.
- Reference search is for factual accuracy, not style copying, and charts prioritize correct data over decoration.

## Related

- [Ghostwriter - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/ghostwriter-setup)
- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for a labeled diagram rather than a decorative image; the skill's strength is in-image labels, arrows and legends.
- For chart redraws, provide the data and units or let the skill extract them; it never fabricates numbers.
- Trigger reference gathering for obscure concepts, brands or scientific apparatus so structures are drawn correctly.
- Hand the finished image to the social card skill for 3:4 / 1:1 / 21:9 layout instead of asking this skill to lay out a full card.
- Run the QA checklist before delivery: Chinese labels, data, cropping and reference accuracy.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

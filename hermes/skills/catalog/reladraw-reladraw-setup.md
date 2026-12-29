---
title: "Reladraw - Text Diagram Language Skill Setup"
description: "reladraw/reladraw: 0.3K combined installs across 1 listing; a text diagram language where you say where things go."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/reladraw-reladraw-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "diagrams", "svg", "text-to-diagram"]
---

# Reladraw - Setup Guide

**Source:** [reladraw/reladraw](https://www.skills.sh/reladraw/reladraw) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 1,220 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-25, one skill at `.claude/skills/reladraw/SKILL.md` with a syntax reference, 104 files.
**Category:** Text-to-diagram language (node-and-line diagrams for architecture, flows, deployment and layouts)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

reladraw is a text diagram language where you say where things go, so the arrangement can be read back out of the source without looking at the picture. It sits between Mermaid (which places nodes for you) and draw.io (absolute placement with heavy manual effort), giving relative placement you control in a compact text format.

The skill teaches an agent to write, render and edit reladraw files in place of Mermaid, Graphviz, D2 or hand-drawn ASCII whenever a node-and-line diagram is wanted. The repository ships the language, a TypeScript CLI and SVG renderer with zero runtime dependencies, a browser playground, and a Claude Code skill.

## Installation

Install the CLI from npm, or the skill for an agent:

```bash
npm install -g reladraw
reladraw render diagram.reladraw -o diagram.svg
```

Install the skill for the agent, choosing Claude Code, the `.agents/skills` directory, or both:

```bash
reladraw install-skill --claude --agents
```

To install the skill from the `main` branch instead, which can run ahead of the npm release, use `npx skills add reladraw/reladraw -g`. The CLI also provides `reladraw check` (print warnings), `reladraw format` (align statements in columns) and `reladraw serve` (a live side-by-side view that redraws on save).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reladraw | 259 | Write, render and edit node-and-line diagrams in the reladraw text language. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Diagram languages like Mermaid place nodes for you, which is fine until you have a specific picture in mind; draw.io gives absolute placement at the cost of hand-editing coordinates. reladraw gives agents relative placement they control in text, which is exactly the middle ground a Hermes agent needs when asked to draw an architecture, pipeline or deployment.

Because the arrangement is readable from the source, an agent can edit a diagram deterministically instead of nudging coordinates in a GUI, and the tool never moves a box to make room or routes a line around one. When a line crosses a box or two labels overlap, it draws the diagram anyway and prints a one-line warning, so the agent fixes the source rather than fighting an invisible layout engine.

## Usage

| You say | What happens |
|---|---|
| "Diagram this system architecture" | Loads reladraw and writes the diagram as text you can read. |
| "Render this diagram to SVG" | Runs `reladraw render` and outputs the SVG. |
| "Check my diagram for overlaps" | Runs `reladraw check` and prints warnings. |
| "Format my diagram so it reads cleanly" | Runs `reladraw format` to align statements. |
| "Show me the diagram live" | Runs `reladraw serve` for a redraw-on-save view. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/reladraw/reladraw/main/.claude/skills/reladraw/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reladraw | Pass | Pass | Warn |

The single sampled skill carries 2 Pass and 1 Warn (Snyk) across the three scanners, with no Fail verdicts. Only one listing is indexed, so there are no unsampled listings to review.

## Limitations

- Snapshot data, verified 2026-12-29: 259 combined installs across 1 indexed listing; 1,220 GitHub stars; Apache-2.0; last pushed 2026-12-25. Counts drift over time.
- The language is changing frequently; the playground runs the newest syntax, so a diagram that renders today may need a small edit later.
- The CLI renders node-and-line diagrams only; it is not for data charts (bar, line, pie, scatter) or non-node pictures.
- The Apache-2.0 license covers the code, not the name; it grants no rights to "reladraw", the logo or other marks (see NOTICE).
- Pull requests are not accepted; the maintainer asks for issues instead.

## Related

- [SVG Diagram - House-Style Diagram Skill Setup](/hermes/skills/catalog/bybit-exchange-svg-diagram-setup)
- [Diagram Design - Editorial HTML and SVG Diagrams](/hermes/skills/catalog/diagram-design-setup)
- [Explainer - Tool-Checked Explanations and Diagrams Setup](/hermes/skills/catalog/mizchi-explainer-setup)
- [drawio-ai-kit - Draw.io Diagrams for Agents Setup](/hermes/skills/catalog/sparklabx-drawio-ai-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use reladraw for node-and-line diagrams (architecture, flows, deployments), and reach for chart tools for data visualizations.
- Take advantage of `reladraw serve` to work side by side with the diagram redrawing on every save.
- Run `reladraw check` before rendering so warnings about overlaps surface in text form.
- Re-run `reladraw install-skill` after upgrading, since the installed skill is a copy.
- Expect small syntax edits over time; the playground tracks the newest syntax ahead of npm.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

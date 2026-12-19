---
title: "SeeCode Skills - Animated Diagram Generation Setup"
description: "aryanutkarsh/seecode: 0.8K combined installs across 1 listing; generate animated, explorable diagrams from a short JSON spec."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aryanutkarsh-seecode-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "diagrams", "visualization", "documentation"]
---

# SeeCode - Setup Guide

**Source:** [aryanutkarsh/seecode](https://www.skills.sh/aryanutkarsh/seecode) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 1,267 stars, MIT license, `main` branch, last pushed 2026-11-24, skill at `skills/seecode/SKILL.md` with references/, schemas/ and scripts/ (497 files).
**Category:** Diagramming and data visualization
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

SeeCode turns a short JSON spec into an editorial-quality, animated, explorable diagram: one self-contained HTML file the reader can hover, click and walk through, or export as SVG, PNG, GIF or MP4. It covers 45 diagram types (architecture, sequence, state, ER, DB schema, UML class, gantt, sankey, isometric objects and more) and can redraw existing Mermaid, Graphviz/DOT, PlantUML, D2, draw.io, Excalidraw, SQL and CSV inputs.

The design is deliberate about tokens: the model writes 30 to 150 lines of JSON and never draws SVG itself, keeping each diagram at roughly 1.4k agent tokens against about 15k for hand-written SVG. SeeCode has no server, accounts or telemetry.

## Installation

Claude Code plugin (recommended):

```text
/plugin marketplace add Aryanutkarsh/seecode
/plugin install seecode@seecode
```

Any Agent Skills host via skills.sh:

```bash
npx skills add Aryanutkarsh/seecode -g
```

Requires Node 20 or later. Check with `/seecode:doctor` or `node skills/seecode/scripts/seecode.mjs doctor`. Update with `npx skills update seecode -g`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seecode | 768 | Animated, explorable diagrams in 45 types from a short JSON spec, plus import of Mermaid, Graphviz, PlantUML, D2, draw.io, Excalidraw, SQL and CSV. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Documentation diagrams are where agent output most visibly degrades: a model writing SVG by hand burns tokens and still produces misaligned boxes. SeeCode moves layout, edge routing, label placement, typography and motion into a renderer, so the agent stays in a small JSON spec and the output looks editorial by default.

For builders, the payoff is threefold: deterministic quality (one accent color, hairline borders, a complexity budget), cheap iteration (mistakes come back as one-line fixes with hints), and a deliverable that travels (one HTML file, or an export for decks, docs and chats). The importers also make it a cleanup tool for a pile of Mermaid and Graphviz files.

## Usage

| You say | What happens |
|---|---|
| "Use SeeCode to show how checkout works" | It writes a JSON spec and renders an animated architecture diagram. |
| "Turn docs/architecture.mmd into a SeeCode diagram for my deck" | It imports the Mermaid file and redraws it, simplified for executives. |
| "Draw an office chair in isometric and label the parts" | It lists the parts and draws an isometric object from the description. |
| "Export this as PNG and GIF" | The diagram's Export menu (or CLI) writes the formats, nothing to install. |
| "Redraw every diagram in docs/design.md" | It produces one HTML per diagram plus an index.html to browse them. |
| "Diagram this repo" | It scans the repository first; each node links back to its source files. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Aryanutkarsh/seecode/main/skills/seecode/SKILL.md | head -20
```

After installing, run the doctor check:

```text
node skills/seecode/scripts/seecode.mjs doctor
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seecode | Pass | Warn | Warn |

The single sampled skill passes the Gen Agent Trust Hub and carries Warn on both Socket and Snyk. The generated HTML loads fonts from Google Fonts and export encoders from jsDelivr by default (both switchable); PRIVACY.md lists every request.

## Limitations

- Snapshot data, verified 2026-12-19: 768 combined installs across 1 indexed listing; 1,267 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- Generated diagrams load fonts from Google Fonts and GIF/MP4 encoders from jsDelivr unless you switch fonts to system and keep export local.
- The isometric object type has no fixed library; every object is composed from primitives, so complex objects may need iteration.
- Socket and Snyk both report Warn for this skill; re-check the security pages before production use.

## Related

- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Enable auto-update for the Claude Code plugin so it tracks each release.
- Use the importers on existing .mmd/.dot/.puml files to upgrade legacy diagrams without re-specifying them.
- Prefer a CSV/JSON data file for charts so the numbers never pass through the model.
- Run `doctor` once after install and start a fresh session so the skill loads.
- Ask for "SVG plus a high-res PNG" when the diagram is headed to print or docs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

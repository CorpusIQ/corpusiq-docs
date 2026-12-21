---
title: "ArtCraft Skills - AI Agent Skills for Creative Apps Setup"
description: "mroxso/artcraft-skills: 2.7K combined installs across 17 listings; 17 skills teaching agents to drive the ArtCraft creative desktop apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mroxso-artcraft-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "image editing", "video editing", "desktop automation"]
---

# ArtCraft Skills - Setup Guide

**Source:** [mroxso/artcraft-skills](https://www.skills.sh/mroxso/artcraft-skills) via skills.sh - 2.7K combined installs across 17 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 30 stars, MIT license, `main` branch, last pushed 2026-12-07, 17 skills at `artcraft/<skill>/SKILL.md`, each with `agents/openai.yaml` and a `references/` folder (76 files).
**Category:** Creative desktop app automation
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 37 Pass, 6 Warn, 8 Fail.

ArtCraft Skills is mroxso's suite of agent skills for the ArtCraft family of creative desktop applications. Each skill teaches a coding agent to drive one application through its desktop control protocol, MCP bridge, or headless CLI, covering image editing, video, vector, CAD, presentations, documents, audio, 3D, and more. The skills ship instructions only; they do not install the applications or configure MCP servers.

Every skill follows the same layout: a `SKILL.md` with name and description frontmatter, a Codex `agents/openai.yaml`, and a `references/` folder with snapshotted upstream documentation. A few skills bundle extras, such as a helper script for solidcraft and MCP references for pdfcraft and anicraft.

## Installation

Install all 17 skills, or a single skill, with the skills CLI:

```bash
# all 17 skills
npx skills add mroxso/artcraft-skills

# a single skill
npx skills add mroxso/artcraft-skills --skill photocraft

# a single skill, globally, for Codex
npx skills add mroxso/artcraft-skills --skill photocraft --agent codex --global
```

Replace `photocraft` with any skill name from the table. In Codex, invoke a skill by name such as `$photocraft`; in other agents, just ask to work in the application.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| photocraft | 282 | Edit images, layers, selections, and text, or automate workflows in the PhotoCraft app. |
| effectcraft | 233 | Edit compositions, layers, animation, masks, and visual effects in EffectCraft. |
| filmcraft | 231 | Edit video projects, timelines, audio, and color in FilmCraft. |
| vectorcraft | 230 | Edit vector artwork, paths, text, and artboards in VectorCraft. |
| lightcraft | 169 | Organize, rate, develop, crop, and export photos in LightCraft. |
| cadcraft | 167 | Edit CAD drawings, entities, layers, and layouts in CADCraft. |
| deckcraft | 165 | Edit presentations, slides, shapes, text, and charts in DeckCraft. |
| designcraft | 162 | Edit page layouts, text frames, styles, and images in DesignCraft. |
| figcraft | 139 | Edit vector designs, frames, components, and prototypes in FigCraft. |
| wordcraft | 125 | Edit documents, text, styles, tables, and comments in WordCraft. |
| pdfcraft | 125 | Create, edit, combine, split, annotate, and OCR PDF documents in PdfCraft. |
| gridcraft | 124 | Edit spreadsheets, cells, formulas, charts, and pivots in GridCraft. |
| soundcraft | 119 | Edit audio sessions, tracks, clips, and mixes in SoundCraft. |
| texturecraft | 115 | Edit 3D texture painting, texture sets, and layer stacks in TextureCraft. |
| materialcraft | 114 | Build node-based procedural PBR materials and graphs in MaterialCraft. |
| solidcraft | 114 | Edit parametric 3D CAD designs, sketches, and assemblies in SolidCraft. |

The remaining 1 indexed listing is anicraft (103 installs), 2D vector animation in the AniCraft application.

## Why This Matters for Hermes Agents

This repository is a clean reference for the desktop-app-control pattern: one skill per application, each wrapping the same three surfaces (control protocol, MCP bridge, headless CLI) with the same directory layout. That consistency is what makes a suite of 17 skills learnable in minutes.

The layout discipline matters for maintenance too. Each skill's `references/` folder carries an unmodified upstream documentation snapshot with its own license, so the skill instructions and the vendor docs stay cleanly separated and re-downloadable.

For builders, the interesting detail is the split between instructions and runtime: these skills deliberately do not install software or configure MCP servers. They assume a running application with an automation session, which keeps the skill layer small and portable across agents.

## Usage

| You say | What happens |
|---|---|
| "Open this PhotoCraft project and export a layered preview" | photocraft drives the app through its control protocol and verifies the export. |
| "Edit this video timeline and apply a color pass" | filmcraft targets the timeline, audio, and color workflows in FilmCraft. |
| "Rebuild this CAD drawing with the new layer set" | cadcraft edits entities, layers, and layouts in CADCraft. |
| "Convert these PDFs and OCR them" | pdfcraft runs batch conversion and OCR through the headless MCP server. |
| "Apply a new material to this 3D model" | materialcraft edits the node graph and exports the material. |
| "Animate this vector logo with keyframes" | anicraft edits the stage, timeline, and keyframes in AniCraft. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mroxso/artcraft-skills/main/artcraft/photocraft/SKILL.md | head -12
```

Each skill needs a running application with an automation session (desktop control or MCP bridge) or an installed executable for headless use, so confirm the target application is reachable before relying on the skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| photocraft | Pass | Pass | Fail |
| effectcraft | Pass | Pass | Warn |
| filmcraft | Pass | Pass | Fail |
| vectorcraft | Pass | Pass | Fail |
| lightcraft | Pass | Pass | Warn |
| cadcraft | Pass | Pass | Fail |
| deckcraft | Pass | Pass | Pass |
| designcraft | Pass | Pass | Warn |
| figcraft | Pass | Pass | Warn |
| wordcraft | Pass | Pass | Fail |
| pdfcraft | Pass | Pass | Warn |
| gridcraft | Pass | Pass | Pass |
| soundcraft | Pass | Pass | Pass |
| texturecraft | Pass | Pass | Fail |
| materialcraft | Pass | Pass | Fail |
| solidcraft | Pass | Pass | Fail |
| anicraft | Pass | Pass | Warn |

The sample covers all 17 indexed listings, for 37 Pass, 6 Warn, and 8 Fail across the three scanners. Every skill passes the Gen Agent Trust Hub and Socket; the 8 Fail verdicts are all on Snyk (photocraft, filmcraft, vectorcraft, cadcraft, wordcraft, texturecraft, materialcraft, solidcraft).

## Limitations

- Snapshot data, verified 2026-12-21: 2,717 combined installs across 17 indexed listings; 30 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- The skills provide instructions only. They do not install the applications or configure MCP servers, so each skill needs a running application or an installed executable to do anything.
- Eight skills carry a Snyk Fail verdict; review the dependency tree for those skills before production use.
- The bundled `references/` snapshots are unmodified upstream documentation dated around late 2026, so the underlying app behavior can drift from what the snapshots describe.
- solidcraft and cadcraft point at separate upstream repositories (tangency-labs and storytold), so their conventions may differ from the rest of the suite.

## Related

- [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills for the applications you actually run, rather than all 17 at once.
- Keep the `references/` snapshots in mind when app behavior surprises you; the skill instructions point back to them as the source of truth.
- Use the headless CLI path for unattended or CI work where a desktop session is not available.
- Refresh snapshots and re-check the SKILL.md download dates when the underlying app updates.
- For Codex, the bundled `agents/openai.yaml` gives per-skill agent configuration; other agents just read the SKILL.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

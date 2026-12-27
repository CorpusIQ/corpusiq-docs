---
title: "Open Architecture Standards Skills - 2D Floor Plan Setup"
description: "autodesk-platform-services/open-architecture-standards-2d-floor-plans: 0.3K combined installs across 6 listings; OAS skills for 2D floor-plan JSON."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/autodesk-platform-services-open-architecture-standards-2d-floor-plans-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "architecture", "floor plan", "json schema"]
---

# Open Architecture Standards - Setup Guide

**Source:** [autodesk-platform-services/open-architecture-standards-2d-floor-plans](https://www.skills.sh/autodesk-platform-services/open-architecture-standards-2d-floor-plans) via skills.sh - 0.3K combined installs across 6 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 10 stars, Apache-2.0 license, `main` branch, last pushed 2026-05-19, skills under `.claude/skills/<name>/SKILL.md`, 32 files.
**Category:** Architecture schema skills: LLM-friendly OAS JSON for 2D floor plans, geometry, program and rendering
**Quality Tier:** 🟢 Green. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

autodesk-platform-services/open-architecture-standards-2d-floor-plans ships the Open Architecture Standards (OAS), a lightweight, LLM-friendly schema for describing architectural layouts, programs, rooms, walls and openings as JSON in millimetre coordinates. It is designed for generative design, editing by prompts and easy rendering in web tools, and the README is explicit that it is one approach, not an industry standard.

The repo combines three things: the OAS specification in `docs/`, six progressive-disclosure Claude Code skills under `.claude/skills/`, and a dependency-free SVG viewer. The skills are auto-discovered when the repo is opened in Claude Code, so there is no install step.

## Installation

The README carries no install command and no `npx skills add` line: the six skills are auto-discovered when the repo is opened in Claude Code. Describe a plan in natural language and Claude routes through the relevant skills to produce schema-correct JSON. The skills.sh listing command is `npx skills add autodesk-platform-services/open-architecture-standards-2d-floor-plans`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| oas-layout | 58 | Author fully resolved OAS-Layout JSON with levels, rooms, walls, openings and connections. |
| oas-core | 56 | Author OAS-Core JSON for rooms, walls, openings, slabs, roofs and furniture. |
| oas-render | 47 | Map OAS plans to SVG, Canvas or WebGL with scale, axis and layering rules. |
| oas-geometry | 46 | Write or debug OAS geometry: points, polygons, arcs, units and coordinate conventions. |
| oas-program | 41 | Set design intent: area targets, adjacency and constraints. |
| oas-extensions | 27 | Add OAS extension blocks for machinery, materials, site, MEP and metadata. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Floor plans are a perfect test for whether an agent can hold a precise, structured world model: rooms, walls, openings and coordinates have to line up, or the plan is wrong. OAS gives the agent a JSON schema in millimetres, so a Hermes agent authors geometry the same way every time instead of emitting free-form text that a downstream tool cannot parse.

The progressive-disclosure design is the point for builders: each skill is a lean entry point with the few critical rules for its module, linking to the full spec in `docs/`, so the agent loads only what the current edit needs instead of ingesting the whole schema. That keeps context small without losing correctness.

The bundled SVG viewer closes the loop: the JSON an agent writes can be dropped straight into a zero-dependency viewer to check the result, which is the difference between a plausible-looking plan and a renderable one.

## Usage

| You say | What happens |
|---|---|
| "Describe a 70 sq m 2-bedroom apartment facing south" | Routes through the OAS skills and produces schema-correct floor-plan JSON. |
| "Author the rooms and walls as OAS JSON" | Loads oas-core and writes rooms, walls and openings in millimetres. |
| "Add doors and windows to my plan" | Loads oas-core and edits openings against the schema. |
| "Render my plan to SVG" | Loads oas-render and maps the plan to a visual output. |
| "Set area targets for each room" | Loads oas-program and records intent, adjacency and constraints. |
| "Add MEP extension blocks" | Loads oas-extensions and augments the plan with machinery and site blocks. |

## Verification

Confirm two skill files exist on the `main` branch before relying on auto-discovery:

```bash
curl -fsSL https://raw.githubusercontent.com/autodesk-platform-services/open-architecture-standards-2d-floor-plans/main/.claude/skills/oas-core/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/autodesk-platform-services/open-architecture-standards-2d-floor-plans/main/.claude/skills/oas-layout/SKILL.md | head -8
```

The SVG viewer at `svg-viewer/index.html` is read-only by design; open it in a browser and upload a plan JSON to confirm the output renders.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| oas-layout | Pass | Pass | Pass |
| oas-core | Pass | Pass | Pass |
| oas-render | Pass | Pass | Pass |
| oas-geometry | Pass | Pass | Pass |
| oas-program | Pass | Pass | Pass |
| oas-extensions | Pass | Pass | Pass |

The sample covers 6 of 6 indexed listings, with 18 Pass, 0 Warn and 0 Fail across the three scanners. All six listings passed all three scanners.

## Limitations

- Snapshot data, verified 2026-12-26: 275 combined installs across 6 indexed listings; 10 GitHub stars; Apache-2.0; last pushed 2026-05-19. Counts drift over time.
- OAS is one approach to LLM-generated floor plans, not an industry standard, per the README.
- The skills are Claude Code specific and auto-discovered from a checkout, so they need the repo present rather than a global install.
- The SVG viewer is read-only; authoring and editing happen through the skills.
- Coordinates are in millimetres, which matters when mixing output with other CAD or BIM tools.

## Related

- [BIM Skills - AEC and Revit Agent Workflow Setup](/hermes/skills/catalog/chuongmep-bim-skills-setup)
- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup)
- [AutoCAD DWG Redraw Skills - Setup Guide](/hermes/skills/catalog/pengxiaoan-autocad-dwg-redraw-skill-setup)
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the repo checked out so auto-discovery finds the skills; there is no global install to fall back on.
- Ask for the floor plan in natural language and let the router pick the module skill instead of naming one.
- Load oas-geometry before any geometry-heavy edit, as its own description advises.
- Pair the skills with the bundled SVG viewer to check every plan before handoff.
- Open `docs/index.md` for the full spec when a skill's lean entry point is not enough.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

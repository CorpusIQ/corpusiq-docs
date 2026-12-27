---
title: "Gridline AEC Skills - Architecture and BIM Setup"
description: "makeitezzz555/gridline: 1.2K combined installs across 30 listings; portable agent skills and subagents for architecture, BIM and AEC workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/makeitezzz555-gridline-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "architecture", "bim", "aec", "cad"]
---

# Gridline AEC Skills - Setup Guide

**Source:** [makeitezzz555/gridline](https://www.skills.sh/makeitezzz555/gridline) via skills.sh - 1.2K combined installs across 30 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 59 stars, MIT license, `main` branch, last pushed 2026-11-02, skills under `skills/<name>/SKILL.md` (mirrored to `providers/claude/skills/`), specialist agents under `agents/`, 385 files.
**Category:** Architecture, BIM, CAD and multidisciplinary AEC workflows across Codex, Claude Code, Gemini CLI and other agents
**Quality Tier:** 🟡 Yellow. 20 of 30 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Gridline is a portable AEC suite of 30 agent skills plus 12 specialist agents covering the building-project lifecycle from briefing and feasibility through design, CAD/BIM coordination, technical documentation, cost, construction administration and handover. The design principle is progressive disclosure: short skill names and descriptions support discovery, full workflows load on activation, and scripts and reference docs open only when needed.

The suite ships a dependency-free JSON-to-SVG/DXF engine, specification-derived DXF plan sheets with schedules, a read-only revision-impact reviewer, and an experimental Blender 3D proof bridge. It is a community project and is not affiliated with Autodesk, McNeel, Graphisoft or buildingSMART.

## Installation

Community skills installer:

```bash
npx skills@latest add MakeItEzzz555/Gridline --all -g
```

To opt out of the CLI's anonymous telemetry, prefix with `DISABLE_TELEMETRY=1`. Native provider routes: Codex via `codex plugin marketplace add MakeItEzzz555/Gridline` then `codex plugin add gridline@gridline`; Claude Code via `claude plugin marketplace add MakeItEzzz555/Gridline` then `claude plugin install gridline@gridline`; Gemini CLI via `gemini extensions install https://github.com/MakeItEzzz555/Gridline`. The repository also ships a one-copy install prompt in INSTALL_PROMPT.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| architectural-drawing-generation | 93 | Create and coordinate drawings (site, floor, roof, RCP plans, elevations, sections, details) as SVG, DXF or CAD output. |
| autocad-dwg-workflow | 65 | Plan and review safe AutoCAD DWG creation, cleanup, layers, blocks, xrefs, layouts, plotting and AutoLISP/.NET automation. |
| visualization-rendering | 61 | Plan and review visualization workflows for cameras, lighting, materials and rendering across Enscape, Twinmotion, V-Ray and Blender. |
| architecture-programming | 54 | Convert briefs into traceable room programs, area schedules, adjacency logic and requirement matrices. |
| mep-coordination | 53 | Coordinate architecture with mechanical, electrical, plumbing and fire-protection services and vertical-service requirements. |
| interior-fitout-design | 53 | Develop interior and fit-out layouts, room planning, finish strategies and fit-out documentation. |
| drawing-qa | 53 | QA drawing sets for cross-sheet coordination, annotations, dimensions, references, naming, revisions and print readiness. |
| civil-site-design | 44 | Coordinate civil/site engineering: survey, grading, earthworks, drainage, utilities, parking and Civil 3D workflows. |
| concept-schematic-design | 42 | Generate concept and schematic design options from a validated brief and site evidence. |
| area-quantity-audit | 41 | Calculate and audit areas, room schedules, counts, quantities and takeoff reconciliations with explicit units. |
| revit-workflow | 38 | Plan and review safe Revit, pyRevit, Revit API and Dynamo workflows. |
| structural-coordination | 37 | Coordinate architecture with structural systems from concept to technical design. |
| construction-documentation | 36 | Develop construction-document sets: sheet registers, plans, sections, details, schedules and issue packages. |
| site-regulation-research | 35 | Research zoning, planning, building-code and authority constraints with source traceability. |
| materials-specifications | 33 | Select and document materials, assemblies, finishes and performance specifications. |
| architecture-red-team | 33 | Independently challenge a deliverable before submission or issue. |

The remaining 14 indexed listings range from 24 to 31 installs.

## Why This Matters for Hermes Agents

AEC work is a domain where a hallucinated coordinate, load or regulation is genuinely dangerous, and Gridline encodes that caution as hard rules: never invent survey coordinates, dimensions, regulations, loads, capacities, product certifications or costs, and cite jurisdiction, authority, source and edition for any regulatory claim. Those constraints are exactly the kind of guardrails a Hermes agent should carry when it touches real project files.

The reusable patterns are the progressive-disclosure routing (an orchestrator skill routes to the relevant specialist instead of loading everything) and the read-only verification loop. The revision-impact reviewer compares two building specs and lists which indexed sheets and schedules changed, and the drawing checker measures supported primitives rather than trusting the renderer. Both are auditable, deterministic steps an agent can run before claiming a deliverable is correct.

The professional boundary is stated clearly and is worth mirroring: Gridline can research, calculate, draft and review, but it does not provide licensure, statutory approval or issue-for-construction certification. Native AutoCAD, Revit and Rhino host connections are workflow guidance, not shipped integrations.

## Usage

| You say | What happens |
|---|---|
| "Develop three schematic options from this brief" | concept-schematic-design draws massing, blocking and plan options from the brief and site evidence. |
| "Draw the preferred floor plan" | architectural-drawing-generation builds a spec-derived DXF plan set with schedules and a sheet register. |
| "Check this drawing set before issue" | drawing-qa reviews cross-sheet coordination, annotations and dimensions. |
| "Coordinate structure and MEP" | structural-coordination and mep-coordination plan clashes and interfaces. |
| "Audit the room areas" | area-quantity-audit reconciles areas, counts and schedules with explicit units. |
| "Red-team this submission" | architecture-red-team returns high-value findings before a consequential issue. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/makeitezzz555/gridline/main/skills/autocad-dwg-workflow/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/makeitezzz555/gridline/main/skills/drawing-qa/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the preflight checks.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| architectural-drawing-generation | Pass | Pass | Pass |
| autocad-dwg-workflow | Pass | Pass | Pass |
| visualization-rendering | Pass | Warn | Pass |
| architecture-programming | Pass | Pass | Pass |
| mep-coordination | Pass | Pass | Pass |
| interior-fitout-design | Pass | Pass | Pass |
| drawing-qa | Pass | Pass | Pass |
| civil-site-design | Pass | Pass | Pass |
| concept-schematic-design | Pass | Pass | Pass |
| area-quantity-audit | Pass | Pass | Pass |
| revit-workflow | Pass | Pass | Pass |
| structural-coordination | Pass | Pass | Pass |
| construction-documentation | Pass | Pass | Pass |
| site-regulation-research | Pass | Pass | Pass |
| materials-specifications | Pass | Pass | Pass |
| architecture-red-team | Pass | Pass | Pass |
| site-analysis-feasibility | Pass | Pass | Pass |
| life-safety-accessibility | Pass | Pass | Pass |
| cad-bim-automation | Pass | Pass | Pass |
| building-envelope-performance | Pass | Pass | Pass |

The sample covers 20 of 30 indexed listings with 59 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn is visualization-rendering on Socket; the other 10 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-26: 1,177 combined installs across 30 indexed listings; 59 GitHub stars; MIT; last pushed 2026-11-02. Counts drift over time.
- Native AutoCAD, Revit and Rhino host connections are not yet shipped; those skills are workflow guidance only.
- Drawing output is conceptual and the checker verifies a defined subset of primitives, not complete geometry or construction-readiness.
- Only 20 of the 30 indexed listings carry a sampled security verdict above.
- The upstream README section was captured as a 503 during snapshot fetching; install commands here come from the live README.

## Related

- [BIM Skills - AEC and Revit Agent Workflow Setup](/hermes/skills/catalog/chuongmep-bim-skills-setup)
- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup)
- [AutoCAD DWG Redraw Skills - Setup Guide](/hermes/skills/catalog/pengxiaoan-autocad-dwg-redraw-skill-setup)
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the one-copy install prompt in INSTALL_PROMPT.md if you prefer the agent to detect runtimes itself.
- Set `DISABLE_TELEMETRY=1` before the npx install to opt out of the CLI's anonymous telemetry.
- Run the revision-impact script to see which indexed sheets change before re-issuing a drawing set.
- Run architecture-red-team as the final gate before a consequential submission.
- Layer your office's own BIM standards as project skills; Gridline intentionally does not hard-code them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "BIM Skills - AEC and Revit Agent Workflow Setup"
description: "chuongmep/bim-skills: 1.6K combined installs across 96 listings; a BIM team's know-how as skills for IFC, Revit, clash detection, QA/QC and AEC work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chuongmep-bim-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "bim", "revit", "ifc", "aec"]
---

# BIM Skills - Setup Guide

**Source:** [chuongmep/bim-skills](https://www.skills.sh/chuongmep/bim-skills) via skills.sh - 1.6K combined installs across 96 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 96 stars, MIT, `main` branch, last pushed 2026-12-19, `plugins/<plugin>/skills/<name>/SKILL.md` layout organized into 16 plugin groups, 917 files.
**Category:** BIM / AEC (Revit, IFC, clash detection, QA/QC, ISO 19650)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 51 Pass, 6 Warn, 3 Fail.

bim-skills turns a whole BIM team's know-how into skills an AI agent can read, from modelling and documentation to facility management. It covers Revit, AutoCAD, IFC with IfcOpenShell, IDS, BCF and COBie, clash detection, QA/QC, ISO 19650 planning, and the office and programming work around them.

The repository is organized into 16 plugin groups (modeling, design, management, coordination, data, analysis, planning, construction, operations, civil, programming, digital, infrastructure, documents, hr, marketing), and it is free and open source under MIT.

## Installation

```bash
# Any agent, with Node.js: pick skills and agents from a list
npx skills add chuongmep/bim-skills
```

Add `--skill ifc` for one skill, `-a claude-code` for one agent, `-g` to install for your user instead of the project, or `--list` to see the skills first.

Without Node.js, use the installer, which finds the agents on your machine and copies the skills into each one's skills folder:

```bash
# macOS / Linux
curl -fsSL https://github.com/chuongmep/bim-skills/releases/latest/download/install.sh | bash
```

Pick agents or plugins with `--agent` and `--plugin`, or install into a project with `--project`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| autocad | 25 | Set up, clean and check AutoCAD DWG/DXF drawings to a CAD standard, with a DXF audit script. |
| revit-modeling | 24 | Set up and model Revit projects so they schedule, coordinate and export cleanly (levels, grids, worksharing, phases). |
| revit-documentation | 24 | Produce consistent Revit drawing sets: views, sheets, annotation, schedules, revisions and PDF export. |
| revit-families | 23 | Build and check Revit loadable families and type catalogues, with a catalogue check script. |
| ifc | 22 | Read, query, edit and create IFC files with IfcOpenShell, and explain how IFC represents things. |
| cad-interop | 22 | Move drawings and models between CAD and BIM tools without losing scale, position or layers. |
| quantity-takeoff | 21 | Take off traceable quantities from BIM models against agreed measurement rules and compare revisions. |
| revit-api | 20 | Revit programming in C# end to end: add-in scaffolding, correct API patterns, testing and packaging. |
| pyrevit | 20 | Build, debug and deploy pyRevit buttons and extensions, and connect agents to a live Revit model via MCP. |
| template-setup | 19 | Build, audit and upgrade a company Revit project template (RTE). |
| sketchup | 19 | Model cleanly in SketchUp and LayOut for design, presentation and BIM exchange. |
| shared-coordinates | 18 | Set up and check one coordinate system across all models and tools. |
| revit-model-health | 18 | Audit, score and clean Revit models with a script that summarises the warnings HTML export. |
| mep-calculations | 18 | Run and check MEP engineering calculations with BIM data (duct, pipe, cable, drainage and water sizing). |
| dynamo | 18 | Dynamo for Revit visual programming: graph structure, list levels, Python nodes, packages and debugging. |
| clash-detection | 18 | Run clash detection on IFC models with IfcOpenShell: hard, clearance and duplicate checks plus federation. |
| area-calculation | 18 | Calculate and report building areas to a named standard (IPMS, RICS, BOMA) with Revit area schemes and scripts. |

The remaining 79 indexed listings range from 14 to 17 installs.

## Why This Matters for Hermes Agents

BIM work is contract-heavy and file-heavy: an agent that can query and fix IFC, run clash detection, hand over BCF and COBie, and plan to ISO 19650 can do the same traceable work a junior BIM technician would, without leaving the model. Each skill bundles the rules plus the scripts that check them, so the agent can verify its own output instead of asserting it.

The collection is split by plugin group, which maps onto how a BIM team actually divides labor. A Hermes agent can load just the coordination group for clash runs, just the data group for IFC work, or the modeling group for Revit setup, keeping context small on large jobs.

## Usage

| You say | What happens |
|---|---|
| "Find clashes in this IFC model" | clash-detection runs hard, clearance and duplicate checks with IfcOpenShell and outputs issues JSON for triage. |
| "Set up a new Revit project" | revit-modeling establishes levels, grids, links and worksharing so the model schedules and coordinates. |
| "Why is my property set missing after export?" | ifc reads and explains how IFC represents properties and repairs the export. |
| "Take off quantities from this model" | quantity-takeoff agrees measurement rules first, then exports and reconciles base quantities. |
| "Write a Revit add-in" | revit-api scaffolds with the Nice3point templates and walks the checklist for correct API code. |
| "Is this Revit model healthy?" | revit-model-health audits, scores and cleans the model and summarises the warnings export. |
| "Size the ducts for this floor" | mep-calculations checks heating, cooling, ventilation and duct and pipe sizing from BIM data. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chuongmep/bim-skills/main/plugins/modeling/skills/autocad/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/chuongmep/bim-skills/main/plugins/data/skills/ifc/SKILL.md | head -12
```

After installing, run `npx skills list` (or `--list`) to confirm the skills landed, then read a `SKILL.md` frontmatter `description` to confirm its trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| autocad | Pass | Pass | Warn |
| revit-modeling | Pass | Pass | Pass |
| revit-documentation | Pass | Pass | Pass |
| revit-families | Pass | Pass | Pass |
| ifc | Pass | Pass | Warn |
| cad-interop | Pass | Pass | Fail |
| quantity-takeoff | Pass | Pass | Pass |
| revit-api | Pass | Pass | Fail |
| pyrevit | Pass | Pass | Warn |
| template-setup | Pass | Pass | Pass |
| sketchup | Pass | Pass | Fail |
| shared-coordinates | Pass | Pass | Warn |
| revit-model-health | Pass | Pass | Warn |
| mep-calculations | Pass | Pass | Pass |
| dynamo | Pass | Pass | Pass |
| clash-detection | Pass | Pass | Pass |
| area-calculation | Pass | Pass | Pass |
| schedule-excel-roundtrip | Pass | Pass | Pass |
| navisworks-clash | Pass | Pass | Pass |
| navisworks-api | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings, with three Snyk Fails (cad-interop, revit-api and sketchup) and six Warns. These skills drive desktop CAD tools, run scripts and write models, so review the script contents before granting write access to live project files.

## Limitations

- Snapshot data, verified 2026-12-22: 1,574 combined installs across 96 indexed listings; 96 GitHub stars; MIT; last pushed 2026-12-19. Counts drift over time.
- The indexed catalog is far broader than a single team can exercise: 96 listings but install counts peak at 25, so treat the long tail as community-maintained reference material.
- Skills describe Autodesk, Graphisoft, Trimble and Bentley tooling; the project is not affiliated with those vendors.
- These skills support professional judgement rather than replacing it; the README instructs users to check results against the contract and local regulations.

## Related

- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup)
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)
- [Microsoft Fabric Skills - Power BI Agent Suite](/hermes/skills/catalog/microsoft-fabric-skills-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one plugin group at a time with `--plugin` (for example, coordination for clash runs) rather than the whole 96-listing catalog.
- Keep the shared-coordinates skill in play whenever federated models will meet; wrong origins are the classic silent BIM failure.
- Use clash-detection for IFC runs and navisworks-clash only when the user specifically has Navisworks files.
- Update the same way you installed: `npx skills update -g` for user installs or `-p` for project installs.
- Let the bundled scripts (DXF audit, warnings summary, area check) verify output instead of asserting it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

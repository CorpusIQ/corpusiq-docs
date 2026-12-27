---
title: "ArchLang - Floor Plans as Code Skills Setup"
description: "chanmeng666/archlang: 1.4K combined installs across 5 listings; floor plans as code - the ArchLang compiler draws dimensioned plans."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chanmeng666-archlang-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "floor plans", "cad", "architecture"]
---

# ArchLang - Setup Guide

**Source:** [chanmeng666/archlang](https://www.skills.sh/chanmeng666/archlang) via skills.sh - 1.4K combined installs across 5 indexed listings; first seen Dec 26, 2026 (evening sweep)

**GitHub:** 471 stars, MIT license, `main` branch, last pushed 2026-12-27, five skills each mirrored in three layouts (`skills/archlang*/SKILL.md`, `plugins/archlang/skills/` and `plugins/archlang-cursor/skills/`), 4,364 files.

**Category:** Architectural floor plans as code (ArchLang DSL compiler, CLI and MCP server)

**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 0 Fail.

chanmeng666/archlang is an MIT DSL that treats floor plans as code: a coding agent writes a small `.arch` source file and the `archlang` CLI compiles it to a dimensioned SVG, PNG, PDF or DXF with linting and geometric validation. The same text always gives the same drawing, byte for byte, and errors come back with a code and a fix the agent can apply. Five skills split the workflow into authoring from a brief, editing, exporting, and reviewing.

Beyond the core language the repo ships an MCP server, a 3D preview package, a VS Code extension and a browser playground. Plans are not BIM or permit drawings, and clearances are advisory, but areas and reachability are computed rather than estimated.

## Installation

Install the skills, then read the language spec before writing anything:

```bash
npx -y skills add ChanMeng666/archlang --yes
npx -y @chanmeng666/archlang spec
```

Compile, describe and validate a plan with the CLI, then finish it before exporting:

```bash
npx -y @chanmeng666/archlang compile plan.arch -o plan.svg --json
npx -y @chanmeng666/archlang describe plan.arch --json
npx -y @chanmeng666/archlang validate plan.arch --strict --json
npx -y @chanmeng666/archlang finish plan.arch
```

You can also add the MCP server. Locally, `claude mcp add archlang` pointed at `npx -y @chanmeng666/archlang-mcp`; hosted, the HTTP endpoint at mcp.archlang.uk. The skills are listed on skills.sh, and a root `.mcp.json` is provided for MCP directory detection.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| archlang | 299 | Create, edit or inspect floor plans as code and drive the archlang CLI to compile them. |
| archlang-brief-to-plan | 274 | Write an ArchLang .arch file from a written brief and check it against the brief. |
| archlang-export | 270 | Deliver a plan as SVG, PNG, PDF or DXF with paper size, scale and multi-storey batches. |
| archlang-review-plan | 268 | Check an existing plan against the brief, reachability and lint without editing it. |
| archlang-edit-plan | 267 | Change an existing plan with the smallest edit that does the job and re-verify. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Floor plans are a natural fit for code, but most agents try to draw them by hand and get walls, openings and dimensions subtly wrong. ArchLang gives a Hermes agent a compiler with real validation: an unreachable room or an opening off its wall comes back as a coded message pointing at the exact place in the source, often with a fix. The agent writes text, the compiler draws, and the loop closes on the compiler's complaints rather than on eyeballing a PNG.

For builders, the diff-and-reproduce story matters: the same text gives the same bytes every time, `impact --lock` proves a one-room edit moved nothing else, and exports cover SVG, PNG, PDF and DXF for CAD. That makes plans versionable, reviewable and exportable in a way a pixel drawing never is.

## Usage

| You say | What happens |
|---|---|
| "Design a two-bedroom flat of about 75 square meters" | Loads archlang-brief-to-plan, writes the .arch file from the brief and checks it against the brief. |
| "Add a bathroom next to the hall" | Loads archlang-edit-plan, makes the smallest edit and re-verifies the plan. |
| "Export this plan as PDF and a DXF for CAD" | Loads archlang-export and produces files at the requested paper size and scale. |
| "Review this plan, does every room connect?" | Loads archlang-review-plan, runs lint profiles and the intent gate, and reports findings. |
| "Make the bedroom 1 m wider without moving the rest" | Edits the plan and uses impact to confirm nothing else moved. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chanmeng666/archlang/main/skills/archlang/SKILL.md | head -8
```

After installing, confirm the CLI is reachable with `npx -y @chanmeng666/archlang spec` and read the emitted language reference before writing your first plan.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| archlang | Pass | Pass | Warn |
| archlang-brief-to-plan | Pass | Pass | Pass |
| archlang-export | Pass | Pass | Pass |
| archlang-review-plan | Pass | Pass | Pass |
| archlang-edit-plan | Pass | Pass | Pass |

The sample covers 5 of 5 indexed listings, with 14 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands on archlang (Snyk); the other four skills pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-26: 1,378 combined installs across 5 indexed listings; 471 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- The pushed date in the repository metadata reads 2026-12-27, one day after the snapshot date, which is likely a timezone artifact; the figure is carried as recorded.
- Plans are drawings, not BIM, IFC or permit documents; clearance checks are advisory only.
- The core does not read images; starting from a photo or PDF goes through the documented image route.
- Each skill is mirrored in three layouts (skills, plugins and a Cursor plugin), so the same listing appears more than once in the tree.

## Related

- [BIM Skills - AEC and Revit Agent Workflow Setup](/hermes/skills/catalog/chuongmep-bim-skills-setup)
- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup)
- [AutoCAD DWG Redraw Skills - Setup Guide](/hermes/skills/catalog/pengxiaoan-autocad-dwg-redraw-skill-setup)
- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the spec with `npx -y @chanmeng666/archlang spec` before writing anything, then let the compiler drive the loop.
- Prefer `impact --lock` for one-room edits so you can prove the rest of the plan did not move.
- Start from a photo or PDF only through the documented route, since the core does not read images.
- Use the hosted MCP endpoint when the local CLI cannot run, and the browser playground for a quick look with no install.
- Pin a release version in CI with `npx -y @chanmeng666/archlang@<version>` so plans stay reproducible.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

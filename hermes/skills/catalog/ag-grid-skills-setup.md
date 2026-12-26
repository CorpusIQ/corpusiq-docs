---
title: "AG Grid Skills - Grid, Charts and Studio Agent Setup"
description: "ag-grid/skills: 3.3K combined installs across 2 listings; agent skills for building apps with AG Grid, AG Charts and AG Studio."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ag-grid-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "ag grid", "data grid", "charts"]
---

# AG Grid Skills - Setup Guide

**Source:** [ag-grid/skills](https://www.skills.sh/ag-grid/skills) via skills.sh - 3.3K combined installs across 2 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-12-17, two skills under `skills/<name>/SKILL.md` each with a VERSION.md and reference docs, 187 files.
**Category:** Data grids, charts and enterprise UI (AG Grid, AG Charts, AG Studio) for agent-assisted code changes
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 0 Warn, 1 Fail.

ag-grid/skills is the official skill set from the AG Grid team for coding agents working with AG Grid, AG Charts and AG Studio. The repo ships two skills: ag-update, which plans dependency upgrades to newer versions, and ag-dev, which grounds every code change in the APIs that actually exist in the version in use instead of recalled ones.

Both skills are version-aware and reference the breaking-change documentation, so an agent does not silently apply an API from the wrong major version. The suite is small at 2 listings but tightly scoped to the AG Grid product family.

## Installation

Install both skills with the skills CLI, and update them later:

```bash
npx skills add ag-grid/skills
npx skills update ag-grid/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ag-update | 1,783 | Update AG Grid, AG Charts and AG Studio dependencies to a newer version, producing a markdown list of the changes to apply. |
| ag-dev | 1,468 | Ground code changes that touch AG Grid, AG Charts or AG Studio in the APIs of the installed version, from columns and themes to bug fixes. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Grid and chart APIs change between major versions, and a coding agent that recalls an API from memory will often write code that does not compile against the version in a project. ag-dev closes that gap by pointing every change at the installed version's documentation index and recommendations, so columns, themes, cell renderers and chart features are configured with APIs that exist. ag-update handles the other side: instead of letting an agent bump versions blindly, it analyses the codebase against breaking-change notes and produces a reviewable markdown plan of what must change. Optional changes are surfaced for a human decision rather than applied silently. For builders shipping enterprise data products, this pairing keeps agent-assisted edits grounded in the product's real API surface and reduces rework when a grid or chart upgrade lands.

## Usage

| You say | What happens |
|---|---|
| "Add sorting and filtering to this grid" | Loads ag-dev and configures the columns against the installed AG Grid version's APIs. |
| "Update this repo to AG Grid v36" | Loads ag-update and writes a markdown plan of breaking changes to apply. |
| "Migrate my grid from the legacy theme to the Theming API" | Loads ag-dev and follows the theming migration guidance for the version in use. |
| "Fix the broken cell renderer in this app" | Loads ag-dev and grounds the fix in the installed version's rendering APIs. |
| "Update all projects except apps/demo-app" | Loads ag-update and scopes the update plan to the chosen projects. |
| "Add a chart to my grid page" | Loads ag-dev and wires the chart using AG Charts APIs for the version in use. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ag-grid/skills/main/skills/ag-dev/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/ag-grid/skills/main/skills/ag-update/SKILL.md | head -5
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ag-update | Pass | Pass | Fail |
| ag-dev | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings, with 5 Pass and 1 Fail across the three scanners. The single Fail cell is Snyk on ag-update; both skills pass the Gen Agent Trust Hub and Socket scans.

## Limitations

- Snapshot data, verified 2026-12-25: 3,251 combined installs across 2 indexed listings; 6 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- Only two skills in the suite, both scoped to the AG Grid product family; other data-grid and charting needs fall outside it.
- ag-dev must know the installed version to ground its guidance, so it works best in a repo with a declared AG Grid or AG Charts dependency.
- ag-update carries one Snyk Fail in the sampled verdict; re-check the skills.sh security page before relying on it.

## Related

- [Syncfusion Angular UI Skills - Vendor Component Pack](/hermes/skills/catalog/syncfusion-angular-ui-skills-setup)
- [Syncfusion React UI Skills - Component Suite Setup](/hermes/skills/catalog/syncfusion-react-ui-skills-setup)
- [Bklit UI - React Charts Skill Suite Setup](/hermes/skills/catalog/bklit-bklit-ui-setup)
- [Dataviz Skills - Charts and Data Visualization Setup](/hermes/skills/catalog/holtzy-dataviz-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let ag-dev read the installed version before any grid or chart edit, so the change matches the real API surface.
- Ask ag-update for a plan before touching dependencies, then review the markdown before applying anything.
- Keep the two skills installed together; upgrades and grounded edits go hand in hand on grid projects.
- For migration work, name the target version explicitly so the plan is scoped to a single major bump.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "Arch Studio Skills - AEC Agent Workflow Setup"
description: "alpacalabsllc/skills-for-architects: 2.9K combined installs across 87 listings; AI skills for architects: NYC due diligence, zoning, specs and FF&E."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alpacalabsllc-skills-for-architects-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "architecture", "aec", "zoning", "ffe"]
---

# Arch Studio Skills - Setup Guide

**Source:** [alpacalabsllc/skills-for-architects](https://www.skills.sh/alpacalabsllc/skills-for-architects) via skills.sh - 2.9K combined installs across 87 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 515 stars, MIT license, `main` branch, last pushed 2026-12-26, 67 skills each in `skills/<name>/SKILL.md` with a `host-contract.json` and references, 607 files.
**Category:** Architecture practice AI (NYC due diligence, zoning, programming, specifications, sustainability, FF&E, construction administration, Rhino 3D modeling)
**Quality Tier:** 🟠 Orange. 20 of 87 sampled skills, 3 scanners each: 44 Pass, 15 Warn, 1 Fail.

Arch Studio is an open-source framework by ALPA, a Brooklyn design and technology studio, that helps an architecture studio build its own AI practice. It ships as one plugin, `as`, for Claude Code, Codex, Gemini CLI and Google Antigravity, with 67 skills across 10 practice clusters, 7 on-demand agent definitions, 29 tools, 6 studio templates, 10 rules and 6 hooks. Everything installs together and workspace records stay in folders you own.

The suite spans NYC due diligence (landmarks, permits, violations, ACRIS, HPD, BSA and a combined property report), site planning, zoning, programming, CSI specifications, sustainability via EPD parsing and comparison, FF&E product research and schedule management, and a Rhino 9 3D-modeling set. skills.sh indexes 87 listings, 20 more than the 67 skills currently in the repo, so a handful of indexed listings no longer match the tree.

## Installation

Install the plugin once per assistant you use:

```bash
claude plugin marketplace add AlpacaLabsLLC/skills-for-architects
claude plugin install as@skills-for-architects
```

Codex: `codex plugin marketplace add AlpacaLabsLLC/skills-for-architects` then `codex plugin add as@skills-for-architects`. Gemini CLI: `gemini extensions install https://github.com/AlpacaLabsLLC/skills-for-architects`. Antigravity: `agy plugin install https://github.com/AlpacaLabsLLC/skills-for-architects`. Claude Desktop installs through the Plugins menu by adding a marketplace source. The Rhino skills run in Rhino 9 on macOS and Windows; Rhino is not needed for the other skills.

Start with `/as:start` in Claude Code or `$start` in Codex. `as` is the plugin namespace, so `/as:studio` opens studio administration and `/as:skill-maker` creates your own skills. Nothing is written until you approve a destination and its files.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| environmental-analysis | 70 | Analyze a site's climate, sun, flood, seismic, soil and topography with cited sources. |
| color-palette-generator | 68 | Indexed listing with no matching directory in the current skills/ tree; verify before use. |
| spec-writer | 64 | Draft Project Manual sections from accepted requirements with CSI identities and review flags. |
| occupancy-calculator | 63 | Compute building-code occupant loads, egress and plumbing fixtures. |
| workplace-programmer | 62 | Derive an office program from headcount and work style. |
| product-research | 62 | Source FF&E candidates from a design brief with purchasing evidence. |
| product-match | 62 | Find visually or functionally similar products from an image, name or reference item. |
| demographics-analysis | 62 | Pull population, income, age, housing and jobs data for a site. |
| slide-deck-generator | 60 | Indexed listing with no matching directory in the current skills/ tree; verify before use. |
| product-pair | 60 | Suggest complementary products for an item or furniture grouping. |
| mobility-analysis | 60 | Assess transit, walking, cycling and airport access for a site. |
| master-schedule | 60 | Adopt, reconcile or revise canonical FF&E schedule records with stable identities and revision pins. |
| resize-images | 58 | Indexed listing with no matching directory in the current skills/ tree; verify before use. |
| product-spec-pdf-parser | 58 | Extract sourced FF&E facts from specification PDFs or price books. |
| product-enrich | 58 | Fill categories, colors, materials and style tags in FF&E rows from evidence. |
| epd-parser | 58 | Extract sourced environmental metrics from EPD PDFs into structured data. |
| epd-compare | 58 | Compare EPDs side by side, including LEED eligibility. |

The remaining 70 indexed listings range from 1 to 57 installs.

## Why This Matters for Hermes Agents

Architecture work is full of regulated output where the cost of a wrong fact is high: zoning, building code and specification text all need a reviewer before they ship. This suite bakes that discipline in, marking regulatory output for professional review and offering findings to your records instead of writing them silently. A Hermes agent gets CSI formatting, jurisdiction-aware code citations and source provenance as defaults rather than as afterthoughts.

The suite is also a worked example of a memory-and-governance architecture: studio policy, project facts, decisions, documents, tasks and time live in plain files the agent owns, so a new session can resume cleanly. The research skills fetch original sources and cite them, which is exactly the grounding discipline agents need before acting on NYC permit, zoning or product data.

For builders, the FF&E and EPD skills are the most transferable: they turn messy PDFs and price books into structured, comparable rows with stable identities and revision pins. That is the same data-hygiene problem many agent workflows hit, solved once and reused across the suite.

## Usage

| You say | What happens |
|---|---|
| "Pull the NYC due diligence for this lot" | Loads nyc-property-report and gathers landmarks, permits, violations, ownership, housing and BSA records into one report. |
| "Write the Project Manual section for interior finishes" | Loads spec-writer and drafts the section with CSI identities and review flags. |
| "Compare these three EPDs" | Loads epd-compare and ranks them side by side, including LEED eligibility. |
| "Find products for this office brief" | Loads product-research and returns FF&E candidates with purchasing evidence. |
| "Build the massing model in Rhino" | Loads rhino-model and builds or checks massing, framing or Grasshopper geometry in live Rhino 9. |
| "File these received documents" | Loads receive and files authored and received documents, keeping original filenames. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AlpacaLabsLLC/skills-for-architects/main/skills/spec-writer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/AlpacaLabsLLC/skills-for-architects/main/skills/start/SKILL.md | head -8
```

After installing, run `/as:start` and read the SKILL.md frontmatter for the trigger wording before relying on any skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| environmental-analysis | Pass | Pass | Warn |
| color-palette-generator | Pass | Pass | Pass |
| spec-writer | Pass | Pass | Warn |
| occupancy-calculator | Pass | Pass | Warn |
| workplace-programmer | Pass | Pass | Warn |
| product-research | Pass | Pass | Warn |
| product-match | Pass | Pass | Warn |
| demographics-analysis | Pass | Pass | Warn |
| slide-deck-generator | Pass | Pass | Pass |
| product-pair | Pass | Pass | Warn |
| mobility-analysis | Pass | Pass | Warn |
| master-schedule | Pass | Pass | Pass |
| resize-images | Pass | Pass | Pass |
| product-spec-pdf-parser | Pass | Pass | Warn |
| product-enrich | Pass | Pass | Warn |
| epd-parser | Pass | Pass | Warn |
| epd-compare | Pass | Pass | Warn |
| zoning-envelope | Pass | Pass | Warn |
| studio | Pass | Pass | Fail |
| product-image-processor | Pass | Pass | Warn |

The sample covers 20 of 87 indexed listings with 44 Pass, 15 Warn and 1 Fail across the three scanners. The single Fail lands on studio (Snyk). The other 67 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 2,912 combined installs across 87 indexed listings; 515 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- Only 20 of the 87 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- skills.sh indexes 87 listings while the repo ships 67 skills, and three top listings (color-palette-generator, slide-deck-generator, resize-images) have no matching directory in the current skills/ tree.
- The Rhino skills run only in Rhino 9 on macOS and Windows; helper-script skills are plugin-only and every Rhino teammate must be on the same release.
- Building-code, zoning and specification output is marked for professional review; the architect still signs off.

## Related

- [BIM Skills - AEC and Revit Agent Workflow Setup](/hermes/skills/catalog/chuongmep-bim-skills-setup)
- [DDC Construction Skills - BIM and Cost Takeoff Setup](/hermes/skills/catalog/ddc-construction-skills-setup)
- [AutoCAD DWG Redraw Skills - Setup Guide](/hermes/skills/catalog/pengxiaoan-autocad-dwg-redraw-skill-setup)
- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/as:studio` first to record your AI-use policy, naming and filing rules before handing the agent real work.
- Approve the plan and destination before large jobs; skills offer findings to your records instead of writing them on their own.
- Use product-research and product-match to search the optional Norma index, which connects anonymously with no account.
- Write your own firm skills with `/as:skill-maker`; they live outside the plugin and survive updates.
- Keep regulatory output (code, zoning, specs) behind the built-in professional-review marker.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

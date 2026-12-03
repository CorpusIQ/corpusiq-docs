---
title: "KiStack - KiCad Hardware Design Skills Setup"
description: "backplaneworks/kistack: 4.3K combined installs across 11 indexed listings, a human-written KiCad skill set for schematic, PCB, and fabrication work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kistack-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "kicad", "pcb design", "electronics", "hardware"]
---

# KiStack - Setup Guide

**Source:** [backplaneworks/kistack](https://www.skills.sh/backplaneworks/kistack) via skills.sh - 4.3K combined installs across 11 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [backplaneworks/kistack](https://github.com/backplaneworks/kistack), 436 stars, MIT-style license with a reserved logo clause (GitHub reports NOASSERTION), branch main, last pushed 2026-12-02, not archived. The 11 skills ship as SKILL.md files under skills/.

**Category:** Hardware and PCB design - human-written KiCad automation for schematic, layout, fabrication output, and product rendering

**Quality Tier:** 🟠 Orange. 11 of 11 skills sampled: 28 Pass, 4 Warn, 1 Fail across the three scanners; kicad-layout carries the single Snyk Fail.

KiStack by American Embedded (the repo now lives under the BackplaneWorks organization) is a human-written set of skills that automates KiCad use, covering schematic creation and review, PCB review, parts and BOM decisions, KiCad exports, and Gerber review. The 11 skills span the whole board-design flow: schematic and symbol work, footprint and part selection, layout and placement, panelization, fabrication exports, and a Blender product-render step.

Because an electronics design firm wrote the suite rather than generated it, each skill encodes a concrete workflow. kicad-export wraps kicad-cli to produce deterministic ERC, DRC, fabrication, assembly, and 3D outputs, and layout-placement ships IPC scripts that move parts and measure distances and routability. The in-repo directories drop the kicad- prefix (skills/pcb, skills/schematic, and so on), but every SKILL.md name field matches its indexed listing exactly.

## Installation

Install the KiStack skills with the Skills CLI:

```bash
npx skills add American-Embedded/kistack
```

The README uses this command. The repository has since moved from the American-Embedded GitHub organization to BackplaneWorks, and skills.sh now lists the source as backplaneworks/kistack; the old name still redirects. The export, Gerber, and render skills also call external tools: kicad-cli for ERC, DRC, and fabrication outputs, KiKit for panelization, and Blender for product renders.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kicad-pcb | 538 | Review KiCad PCB layouts with DRC, layer renders, and 3D-model interference inspection |
| kicad-schematic | 495 | Create, modify, and review KiCad schematics from parts, datasheets, reference designs, renders, and netlists |
| kicad-symbol | 444 | Generate compliant KiCad symbols |
| kicad-footprint | 443 | Generate compliant KiCad footprints from official KiCad Library Tools |
| kicad-gerbers | 438 | Generate, render, and visually review Gerber layers as a fabrication-output inspection step |
| kicad-export | 428 | Generate deterministic ERC, DRC, fabrication, assembly, documentation, and 3D exports with kicad-cli |
| kicad-bom | 418 | Resolve and review exact PCB parts, packages, ratings, availability, and manufacturer BOM fields |
| kicad-panelize | 395 | Panelize a PCB with KiKit |
| pcb-product-render | 354 | Create realistic Blender product renders from KiCad PCB projects |
| kicad-layout | 277 | Place components and route PCB layouts with footprint checks, pin swaps, and signal integrity practices |
| layout-placement | 92 | Place components with IPC scripts that move parts and measure distances and routability |

All 11 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

KiStack is a reference for turning a professional toolchain into a chainable skill set. The 11 skills split one board-design flow into reviewable stages, so an agent can move from schematic to symbol, footprint, layout, and fabrication export without dropping context between steps. kicad-export is the workhorse: it wraps kicad-cli so the agent can emit the same ERC, DRC, and fabrication outputs on every run instead of depending on the GUI. The review skills (kicad-pcb and kicad-gerbers) render layers and inspect Gerber output, turning a visual quality check into something an agent can run headlessly. pcb-product-render shows how to hand a validated board to Blender for a shareable product image. For builders shipping PCB tooling, the suite demonstrates how to package vendor CLI and library tooling behind narrow, well-scoped skill prompts, and layout-placement is a worked example of embedding measured, repeatable placement logic alongside the skill.

## Usage

| You say | What happens |
|---|---|
| "Review this PCB layout" | kicad-pcb runs DRC, renders layers, and inspects 3D-model interference |
| "Create a schematic for this design" | kicad-schematic builds or edits the schematic from parts, datasheets, reference designs, and netlists |
| "Generate a BOM for this board" | kicad-bom resolves parts, packages, ratings, and availability into manufacturer BOM fields |
| "Export Gerbers for fabrication" | kicad-gerbers generates and renders Gerber layers as a fabrication-output inspection |
| "Panelize this PCB" | kicad-panelize uses KiKit to arrange the board into a panel |
| "Render a product image of the board" | pcb-product-render refreshes 3D exports and produces a Blender product render |
| "Place these components" | layout-placement runs IPC scripts to move parts and check distances and routability |

## Verification

After install, confirm the skills are present in your agent skills directory, then review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/backplaneworks/kistack/main/skills/schematic/SKILL.md
curl -sL https://raw.githubusercontent.com/backplaneworks/kistack/main/skills/pcb/SKILL.md
```

Both paths return 200 and are the files the Skills CLI installs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kicad-pcb | Pass | Pass | Pass |
| kicad-schematic | Pass | Pass | Warn |
| kicad-symbol | Pass | Pass | Warn |
| kicad-footprint | Pass | Pass | Pass |
| kicad-gerbers | Pass | Pass | Pass |
| kicad-export | Pass | Pass | Pass |
| kicad-bom | Pass | Pass | Pass |
| kicad-panelize | Pass | Pass | Pass |
| pcb-product-render | Pass | Pass | Pass |
| kicad-layout | Pass | Pass | Fail |
| layout-placement | Warn | Pass | Warn |

Across the 11 sampled skills there are 28 Pass, 4 Warn, and 1 Fail cells. kicad-layout carries the single Snyk Fail; layout-placement carries Warns from the Gen Agent Trust Hub and Snyk, and kicad-schematic and kicad-symbol each carry a Snyk Warn.

## Limitations

- Snapshot data, verified 2026-12-03: 4,322 combined installs across 11 indexed listings; 436 GitHub stars; MIT-style license with a reserved logo clause; last pushed 2026-12-02. Counts drift over time.
- The repository LICENSE is MIT text plus a clause reserving the American Embedded logo, so GitHub reports the license as NOASSERTION rather than a standard SPDX identifier.
- The README still shows the old install target American-Embedded/kistack after the organization rename to BackplaneWorks; skills.sh lists backplaneworks/kistack.
- The install index and the repo agree on skill names, but the in-repo directories drop the kicad- prefix (skills/pcb, skills/schematic, and so on), so path-based navigation differs from the listed names.
- Most skills delegate to external tools (kicad-cli, KiKit, Blender) that must be installed separately for the skill to act on a real project.
- kicad-layout carries a Snyk Fail, so re-check the security pages on skills.sh before production use.

## Related

- [KiCad Happy - Electronics Design Review Skills Setup](/hermes/skills/catalog/kicad-happy-setup)
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)
- [Makerskills - Personal Operator Agent Suite Setup](/hermes/skills/catalog/makerskills-setup)
- [Blender Product Skills - 3D and Camera Workflow Setup](/hermes/skills/catalog/blender-product-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install kicad-cli and KiKit before leaning on kicad-export and kicad-panelize; those skills shell out to the binaries.
- Use kicad-gerbers as a final fabrication check after kicad-export, not as a substitute for the export step.
- For placement-heavy boards, read skills/layout-placement/SKILL.md first; it is placement-only and explicitly not for routing or schematic work.
- Route with kicad-layout and reserve layout-placement for the placement pass, since the two skills cover different stages.
- Review the LICENSE before redistributing; it reserves the American Embedded logo for express written permission.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

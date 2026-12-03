---
title: "Diode PCB - Zener Hardware Design Skills Setup"
description: "diodeinc/pcb: 8.7K combined installs across 12 indexed listings, Zener HDL and PCB design skills for the pcb CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/diode-pcb-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "pcb", "electronics", "zener", "kicad", "hardware"]
---

# Diode PCB - Setup Guide

**Source:** [diodeinc/pcb](https://www.skills.sh/diodeinc/pcb) via skills.sh - 8.7K combined installs across 12 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [diodeinc/pcb](https://github.com/diodeinc/pcb), 537 stars, MIT license, branch main, last pushed 2026-12-03, not archived. Five skills ship as SKILL.md files under skills/; seven indexed listings have no SKILL.md in the current tree.

**Category:** Hardware design - Zener HDL PCB tooling with agent skills for the pcb CLI

**Quality Tier:** 🟡 Yellow. 12 of 12 skills sampled: 31 Pass, 5 Warn, 0 Fail verdicts across the three scanners. Five skills carry a single Snyk Warn; no Fail cells.

Diode's pcb is a command-line tool for circuit board projects written in Zener, a Starlark-based hardware description language. A Zener design describes components, nets, interfaces, and modules in .zen files; the pcb CLI builds those designs, manages dependencies, and generates KiCad layout files.

The twelve indexed skills wrap that toolchain for an agent: reading datasheets, simulating circuits in ngspice, searching the component registry, authoring reusable component packages, reviewing Zener style, staging git hunks, and importing or laying out KiCad projects. Five of the twelve ship as SKILL.md files in the current tree (importing-kicad-projects, librarian, registry-search, spice-sim, zener-language); the remaining seven are described at earlier commits or on the skills.sh index.

## Installation

Install the skills from skills.sh:

```bash
npx skills add diodeinc/pcb
```

Most skills drive the pcb CLI, so install the launcher too (this command is from the README):

```bash
curl -fsSL https://raw.githubusercontent.com/diodeinc/pcb/main/install.sh | bash
```

Native Windows uses PowerShell (experimental; prefer WSL2):

```powershell
powershell -ExecutionPolicy Bypass -c "irm https://raw.githubusercontent.com/diodeinc/pcb/main/install.ps1 | iex"
```

The launcher downloads the toolchain each project selects. KiCad 10.x is required for layout generation, not for building Zener designs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| datasheet-reader | 1,904 | Read datasheets and technical PDFs with `pcb scan` |
| zener-language | 1,797 | Read or edit Zener HDL, package APIs, and tool-managed dependencies |
| spice-sim | 1,351 | Add or run an ngspice-backed Zener testbench with `pcb sim` |
| reference-design | 799 | Grow a component package into a sourceable reusable design in Zener |
| component-search | 788 | Search and add components and reusable subcircuits with `pcb search` |
| idiomatic-zener | 724 | Style rules and idioms for writing high-quality Zener HDL |
| registry-search | 597 | Find reusable registry modules and component packages for a board |
| librarian | 579 | Create or repair reusable component and module packages in a PCB registry |
| git-hunk | 106 | Non-interactive hunk and line-range staging with the git-hunk CLI |
| importing-kicad-projects | 43 | Import KiCad projects and schematics into the current repository |
| pcb | 8 | Work with Zener PCB designs: .zen files, schematics, components, datasheets, KiCad symbols |
| kicad-layout | 1 | Arrange or clean up KiCad PCB layouts with pcb-kicad MCP tools |

All 12 indexed listings appear in the table above. Seven of the twelve (datasheet-reader, reference-design, component-search, idiomatic-zener, git-hunk, pcb, kicad-layout) have no SKILL.md in the current skills/ tree; their descriptions come from earlier commits and the skills.sh index.

## Why This Matters for Hermes Agents

Diode's pcb wraps a complete hardware-design toolchain into a small set of skills an agent can chain. A single board passes through datasheet reading, component selection, a spice testbench, registry lookups, and finally KiCad layout, and each skill maps onto a pcb subcommand rather than a hand-written prompt. The Zener HDL is the durable artifact: .zen files describe nets, components, interfaces, and modules, so an agent edits real design files instead of narrating a schematic. Skills like idiomatic-zener encode the house style for that language, which keeps generated designs reviewable and consistent across sessions. git-hunk shows how to make a git workflow agent-safe by staging line ranges non-interactively, a pattern that generalizes well beyond PCB work. The suite is a good reference for how a domain-specific CLI can be turned into narrow, composable skills.

## Usage

| You say | What happens |
|---|---|
| "Read this datasheet" | datasheet-reader runs `pcb scan` on the PDF to extract pinouts and specs |
| "Simulate this circuit" | spice-sim adds or runs an ngspice-backed Zener testbench with `pcb sim` |
| "Find a 5V regulator for this board" | component-search runs `pcb search` across registry and web components |
| "Import my KiCad project" | importing-kicad-projects imports the KiCad project and schematics into the repo |
| "Stage just these two hunks" | git-hunk stages line ranges non-interactively, an agent-safe `git add -p` |
| "Clean up this PCB layout" | kicad-layout arranges the KiCad layout with pcb-kicad MCP placement checks |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/diodeinc/pcb/main/skills/zener-language/SKILL.md
```

Only five listings have a current SKILL.md to fetch; for the other seven, check the skills.sh index or the earlier commits noted above.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| datasheet-reader | Pass | Pass | Warn |
| zener-language | Pass | Pass | Pass |
| spice-sim | Pass | Pass | Pass |
| reference-design | Pass | Pass | Warn |
| component-search | Pass | Pass | Warn |
| idiomatic-zener | Pass | Pass | Pass |
| registry-search | Pass | Pass | Warn |
| librarian | Pass | Pass | Pass |
| git-hunk | Pass | Pass | Pass |
| importing-kicad-projects | Pass | Pass | Pass |
| pcb | Pass | Pass | Warn |
| kicad-layout | Pass | Pass | Pass |

Across the 12 sampled skills there are 31 Pass and 5 Warn cells and no Fail. Five skills carry a single Snyk Warn (datasheet-reader, reference-design, component-search, registry-search and pcb); every skill passes the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-03: 8,697 combined installs across 12 indexed listings; 537 GitHub stars; MIT license; last pushed 2026-12-03. Counts drift over time.
- Seven of the twelve indexed listings (datasheet-reader, reference-design, component-search, idiomatic-zener, git-hunk, pcb, kicad-layout) have no SKILL.md in the current skills/ tree; the five in-tree skills are importing-kicad-projects, librarian, registry-search, spice-sim and zener-language.
- Most skills shell out to the pcb CLI, so they depend on the pcb launcher being installed; KiCad 10.x is required only for layout work.
- Native Windows support is experimental; use WSL2 for the full toolchain.
- Five skills carry a Snyk Warn verdict, so re-check the security pages before production use.

## Related

- [KiCad Happy - Electronics Design Review Skills Setup](/hermes/skills/catalog/kicad-happy-setup)
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)
- [Embedded Skills - Firmware and Debugger Setup](/hermes/skills/catalog/embeddedskills-setup)
- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the pcb launcher first; most skills call the pcb CLI and fail without it.
- Run `pcb help` for the full command list; the skills map directly onto pcb subcommands.
- KiCad 10.x is needed for `pcb layout`, not for building Zener designs.
- Several high-install listings are absent from the current tree; install by name via skills.sh and re-check the repo before relying on them.
- Prefer WSL2 over native Windows while Windows support is experimental.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

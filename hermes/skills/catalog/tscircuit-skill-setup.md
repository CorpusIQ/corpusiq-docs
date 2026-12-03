---
title: "tscircuit Skill - Electronics Design Agent Setup"
description: "tscircuit/skill: 1.3K combined installs across 1 indexed listing, an electronics design skill for schematics, PCB layouts and assembly drawings."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tscircuit-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "electronics", "pcb", "tscircuit"]
---

# tscircuit - Setup Guide

**Source:** [tscircuit/skill](https://skills.sh/tscircuit/skill) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [tscircuit/skill](https://github.com/tscircuit/skill), 40 stars, MIT license, branch main, last pushed 2026-11-27, not archived. The skill ships as SKILL.md at the repo root alongside CLI, syntax, and workflow references.

**Category:** Electronics design - React/TypeScript circuits, schematics, PCB layout, and assembly drawings

**Quality Tier:** 🟠 Orange. 1 of 1 skill sampled: 2 Pass, 0 Warn, 1 Fail verdicts across the three scanners; the Snyk Fail drives Orange despite the MIT licence and active pushes.

tscircuit is a React/TypeScript framework for designing electronics as code, and this repository packages its authoring guidance as an agent skill. The skill walks the agent through creating, editing, and debugging circuits, schematics, PCB layouts, and assembly drawings, covering component and footprint selection, electrical connections, schematic organization, PCB placement, trace routing, and fabrication exports.

The canonical entrypoint is SKILL.md, with companion references for the tsci CLI, JSX syntax, the recommended workflow, bus-lane routing, schematic placement, and a pre-export checklist. Templates hold reference TSX examples to copy into a project, and scripts provide helper shell commands.

## Installation

Install the skill from skills.sh:

```bash
npx skills add tscircuit/skill
```

The README uses this same command. To use a template, create a project with `tsci init`, copy the desired template in, install any extra dependencies such as `npm install @tscircuit/common`, then run `tsci build` or `tsci dev`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tscircuit | 1,348 | Create, edit, and debug electronic circuits, schematics, PCB layouts, and assembly drawings in React/TypeScript |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill shows how to scope an agent to a framework's documented behavior instead of letting it improvise. It instructs the agent to prefer tscircuit's documented primitives and CLI behavior, and to confirm anything unclear by reading local files or running `tsci --help` before inventing JSX props or CLI flags. Routing failures are directed to tscircuit's built-in autorouting and documented APIs, with a custom router allowed only on explicit request. A checklist reference turns pre-export and pre-fabrication verification into a repeatable sequence rather than a judgment call. For builders, the transferable lesson is that a skill can encode a domain's correctness rules up front, which keeps a coding agent from producing plausible but invalid output in a domain where mistakes are costly to catch later.

## Usage

| You say | What happens |
|---|---|
| "Design a USB-C powered board" | The skill recommends `tsci init`, then uses built-in `<connector standard="usb_c" />` syntax for the receptacle |
| "Find a footprint for this part" | The skill runs `tsci search` or `tsci add <author/pkg>` to discover registry packages and footprints |
| "Route this board" | The skill uses built-in autorouting such as bus lanes and dogbone fanout instead of a custom router |
| "Split this chip across sheets" | The skill declares the chip once and uses `<schematicbox chipRef=".U1" />` per schematic sheet |
| "Add a PCB antenna" | The skill places an `<antenna />` with local copper geometry and connects its feed with a trace |
| "Check my board before export" | The skill runs the pre-export and pre-fabrication checklist |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/tscircuit/skill/main/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tscircuit | Pass | Pass | Fail |

Across the single sampled skill there are 2 Pass and 1 Fail cells; Snyk flags the Fail.

## Limitations

- Snapshot data, verified 2026-12-03: 1,348 combined installs across 1 indexed listing; 40 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- One Snyk Fail verdict means you should re-check the security pages before production use.
- The templates are reference examples, not standalone runnable projects; they must be copied into a `tsci init` project and given any extra dependencies.
- The install index lists a single skill; the many element files in the tree are reference docs, not separately indexed skills.

## Related

- [KiCad Happy - Electronics Design Review Skills Setup](/hermes/skills/catalog/kicad-happy-setup)
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)
- [Embedded Skills - Firmware and Debugger Setup](/hermes/skills/catalog/embeddedskills-setup)
- [ESP32 Firmware Engineer Skill - ESP-IDF Embedded Setup](/hermes/skills/catalog/esp32-firmware-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer documented primitives and CLI behavior; run `tsci --help` or a subcommand's `--help` when anything is unclear.
- Use `<schematicsheet />` and `<schematicsection />` to organize related circuitry instead of leaving it flat.
- Use built-in autorouting such as bus lanes and dogbone fanout; do not implement a custom router unless the user asks.
- Prefer a footprinter string from FOOTPRINTS.md before writing custom footprint TSX.
- Add debug globs to `ignoredFiles` in tscircuit.config.json to keep generated files out of `tsci push`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

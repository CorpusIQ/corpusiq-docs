---
title: "PCBA Design Skills - Modular Electronics Design Setup"
description: "keitark/pcba-design-skills: 0.4K combined installs across 8 listings; Codex and Claude Code skills for circuit review, PCB layout and JLCPCB ordering."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/keitark-pcba-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "pcb design", "circuit review", "electronics", "jlcpcb"]
---

# PCBA Design Skills - Setup Guide

**Source:** [keitark/pcba-design-skills](https://www.skills.sh/keitark/pcba-design-skills) via skills.sh - 0.4K combined installs across 8 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 101 stars, MIT license, `main` branch, last pushed 2026-09-22, eight skills under `.agents/skills/<name>/SKILL.md`, 110 files.
**Category:** Electronic product and PCBA design (circuit review, schematic humanization, PCB layout, fabrication release, JLCPCB ordering)
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 2 Warn, 1 Fail.

keitark/pcba-design-skills is a modular, evidence-gated electronics design team for Codex and Claude Code, packaged as eight skills that turn an idea, circuit description, schematic, netlist, PCB, BOM or fabrication package into a sequence of reviewable engineering artifacts. Use one specialist for a focused job or the manager for the complete design-to-order workflow.

The suite's design principle is that a clean drawing is not a correct circuit, zero opens is not a releasable PCB, and a successful upload is not correct assembly placement: every stage has explicit evidence and invalidation rules. Documentation ships in English and Japanese, and a real nescart case study records the workflow that formed the skills.

## Installation

`npx skills add keitark/pcba-design-skills` is the skills.sh listing command; the GitHub README carries none and defers to docs/installation.md, which covers personal and project-local installation for Codex and Claude Code, PowerShell and macOS/Linux.

Ask Codex to install one skill:

```text
Use $skill-installer to install schematic-humanizer from Keitark/pcba-design-skills at .agents/skills/schematic-humanizer, pinned to v1.0.0.
```

Start a workflow in Claude Code:

```text
/manage-pcba-program inspect this project and coordinate the required stages through an order-ready manufacturing release.
```

For a focused job, ask Codex to install one skill by name. For the full team, use the commands in the installation guide, which covers updates, removal and verification.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pcb-layout-review | 77 | Audit, finish or port PCB placement and routing using circuit intent, mechanical constraints and DRC findings. |
| design-and-review-circuit | 67 | Design, audit or correct a circuit from a brief, schematic, netlist, block diagram or circuit description. |
| schematic-humanizer | 58 | Reorganize label-heavy or netlist-like schematics into readable functional diagrams while preserving connectivity. |
| release-pcba-fabrication | 39 | Build and verify a vendor-neutral PCB and PCBA manufacturing release from one frozen design revision. |
| qualify-pcba-sourcing | 37 | Verify a PCBA BOM and components (MPN, package, stock, cost, substitutes) before circuit or placement freeze. |
| operate-jlcpcb-order | 37 | Operate and review a JLCPCB quote, placement and order without silently accepting placement errors or payment. |
| plan-electronic-product | 34 | Turn a product idea or behavior description into a decision-ready engineering brief and architecture. |
| manage-pcba-program | 32 | Coordinate the evidence-gated workflow from idea through a reviewed order, tracking stage gates and change invalidation. |

No indexed listings fall below the table cutoff; all 8 appear above.

## Why This Matters for Hermes Agents

Hardware has no undo: a wrong footprint, a silently swapped part or a mixed-revision upload becomes a scrapped board run. This suite encodes that discipline as evidence gates, so an agent cannot wave a clean drawing past a real circuit review, or treat a successful browser upload as correct assembly placement. Every stage produces a named artifact (product brief, sourcing lock, circuit review, layout record, release manifest) and invalidates its downstream gates when a netlist, footprint or placement changes. For builders, the value is not eight skills but a reviewable trail from idea to order that a human can approve at each gate. The workflow also keeps design-critical approvals such as substitution, placement, price and payment separate, which is exactly where an agent should stop and ask.

## Usage

| You say | What happens |
|---|---|
| "Plan an electronic product from this idea" | Loads plan-electronic-product and produces a decision-ready brief and architecture. |
| "Review my circuit for correctness" | Loads design-and-review-circuit and audits power, timing, states and constraints. |
| "Make this netlist schematic readable" | Loads schematic-humanizer and rebuilds it into functional diagrams with visible wiring. |
| "Review my PCB layout before fabrication" | Loads pcb-layout-review and checks placement, routing, DRC and DFM. |
| "Build the release package for this board" | Loads release-pcba-fabrication and generates Gerber, drill, BOM and CPL with hashes. |
| "Review my JLCPCB quote and placement" | Loads operate-jlcpcb-order and checks component matching, CPL preview and cost before ordering. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/keitark/pcba-design-skills/main/.agents/skills/pcb-layout-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/keitark/pcba-design-skills/main/.agents/skills/manage-pcba-program/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pcb-layout-review | Pass | Pass | Pass |
| design-and-review-circuit | Pass | Pass | Pass |
| schematic-humanizer | Pass | Pass | Pass |
| release-pcba-fabrication | Pass | Pass | Fail |
| qualify-pcba-sourcing | Pass | Pass | Warn |
| operate-jlcpcb-order | Pass | Pass | Pass |
| plan-electronic-product | Pass | Pass | Pass |
| manage-pcba-program | Pass | Pass | Warn |

All eight indexed listings are sampled. Every skill clears Gen Agent Trust Hub and Socket; Snyk flags release-pcba-fabrication with one Fail, and qualify-pcba-sourcing and manage-pcba-program each carry one Warn. The remaining 21 cells are Pass, but the suite's real security posture is procedural: it keeps design-critical substitution, placement, price and payment approvals separate and treats browser-only fixes as non-evidence.

## Limitations

- Snapshot data, verified 2026-12-30: 381 combined installs across 8 indexed listings; 101 GitHub stars; MIT; last pushed 2026-09-22. Counts drift over time.
- The install index and the repository both carry 8 skills, but the combined count is modest (381), so the suite is niche.
- Code is MIT; the nescart-derived case-study and banner assets are CC-BY-SA 4.0 with attribution, under ASSET-LICENSES.md.
- The README quick-install uses Codex `$skill-installer` and defers the full team install to docs/installation.md.
- Some skills need a local EDA toolchain or a JLCPCB browser session, which an agent must drive carefully.

## Related

- [KiCad Happy - Electronics Design Review Skills Setup](/hermes/skills/catalog/kicad-happy-setup)
- [KiStack - KiCad Hardware Design Skills Setup](/hermes/skills/catalog/kistack-setup)
- [Diode PCB - Zener Hardware Design Skills Setup](/hermes/skills/catalog/diode-pcb-setup)
- [tscircuit Skill - Electronics Design Agent Setup](/hermes/skills/catalog/tscircuit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use plan-electronic-product before schematic design, so functions and constraints exist before any review.
- Run schematic-humanizer before pcb-layout-review, so layout starts from readable connectivity.
- Edit the source or generator, not only the output: browser-only CPL fixes are never manufacturing evidence.
- Keep substitution, placement, price and payment approvals separate, and stop at each gate.
- Read docs/choose-a-skill.md to see which skills work without the manager for focused jobs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

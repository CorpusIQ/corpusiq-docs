---
title: "AutonomousGuy - Embedded Automotive Skills Setup"
description: "ptsilivis/autonomousguy: 0.9K combined installs across 17 listings; embedded automotive skills for AUTOSAR, MISRA C and ISO 26262."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ptsilivis-autonomousguy-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "autosar", "misra c", "iso 26262", "embedded"]
---

# AutonomousGuy - Setup Guide

**Source:** [ptsilivis/autonomousguy](https://www.skills.sh/ptsilivis/autonomousguy) via skills.sh - 0.9K combined installs across 17 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 43 stars, MIT license, `master` branch, last pushed 2026-07-06, skills in category folders like `skills/code-quality/misra/SKILL.md` with references, 31 files.
**Category:** Embedded automotive engineering (AUTOSAR Classic and Adaptive, MISRA C, ISO 26262 functional safety, ECU software)
**Quality Tier:** 🟢 Green. 17 of 17 sampled skills, 3 scanners each: 30 Pass, 0 Warn, 0 Fail.

AutonomousGuy is an open-source set of AI agent skills for embedded automotive engineers, encoding the AUTOSAR, MISRA C and ISO 26262 domain context that general coding assistants lack. Each skill is mode-aware, routing from the input to the right sub-workflow so one skill covers several related tasks across the ECU software lifecycle.

The 17 indexed listings break into 10 mode-aware skills and 7 human-readable title listings that mirror seven of them (for example MISRA C:2025 maps to misra, and ISO 26262 Functional Safety maps to iso26262) at 7 installs each. The GitHub README recommends starting with codebase-analysis, which writes a `.autonomousguy/CODEBASE_MAP.md` the other skills reference.

## Installation

```bash
# Install all skills (global)
npx skills add ptsilivis/autonomousguy -g

# Browse what is inside before installing
npx skills add ptsilivis/autonomousguy --list

# Install one skill by name
npx skills add ptsilivis/autonomousguy --skill autosar-bsw

# Target a specific agent, or install non-interactively for CI
npx skills add ptsilivis/autonomousguy -a claude-code
npx skills add ptsilivis/autonomousguy -y
```

After install, each skill lands in the agent's native location (for example `.claude/skills/<name>/SKILL.md`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| misra | 96 | Audit C against MISRA C:2025 or write compliant code by construction. |
| autosar-bsw | 92 | AUTOSAR BSW configuration, ARXML debugging and CAN COM-stack debugging. |
| autosar-swc | 87 | AUTOSAR SWC design, port interfaces, RTE API code and integration review. |
| iso26262 | 86 | HARA/ASIL determination and Safety Goal derivation to ISO 26262. |
| embedded-testing | 86 | MC/DC unit tests and boundary-value analysis for embedded C. |
| code-review | 85 | Embedded C correctness and AUTOSAR naming review. |
| change-and-impact | 84 | Change-request and impact analysis with ASPICE and ISO 26262 practices. |
| embedded-debugging | 83 | Field problem-report triage and targeted embedded fault debugging. |
| requirements | 82 | Elicit, refine and trace requirements in EARS notation. |
| codebase-analysis | 81 | Map a repository into .autonomousguy/CODEBASE_MAP.md for the other skills. |

The remaining 7 indexed listings range from 7 to 7 installs. These seven listings are the human-readable titles of seven of the skills above, indexed separately at 7 installs each.

## Why This Matters for Hermes Agents

Embedded automotive work carries heavy domain context (AUTOSAR layering, MISRA C rules, ISO 26262 ASIL logic) that a general agent does not have, so engineers re-explain the same background on every prompt. These skills encode that context once so a Hermes agent gives consistent, expert-level answers the first time.

Each skill defaults to Classic AUTOSAR and switches to Adaptive when the input names AP concepts (ara::com, ara::exec, C++14, POSIX, manifests), which keeps the guidance correct across both platforms. The skills return decision-ready output with a built-in self-check and explicit confidence and gaps, and several can emit a self-contained HTML report, so the work is reviewable before it ships.

## Usage

| You say | What happens |
|---|---|
| "Review this C file against MISRA C:2025" | Loads misra and reports violations with rule IDs and corrected code. |
| "Debug my CAN COM stack" | Loads autosar-bsw and walks CanDrv to Com for the missing signal. |
| "Run a HARA for this item" | Loads iso26262 and derives ASIL and Safety Goals with FTTI. |
| "Generate MC/DC unit tests for this function" | Loads embedded-testing and produces a coverage matrix. |
| "Trace the impact of this change request" | Loads change-and-impact and returns a regression scope. |
| "Map this new AUTOSAR project" | Loads codebase-analysis and writes CODEBASE_MAP.md. |
| "Triage this HardFault field report" | Loads embedded-debugging and ranks root-cause hypotheses. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ptsilivis/autonomousguy/master/skills/code-quality/misra/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ptsilivis/autonomousguy/master/skills/autosar/autosar-bsw/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| misra | Pass | Pass | Pass |
| autosar-bsw | Pass | Pass | Pass |
| autosar-swc | Pass | Pass | Pass |
| iso26262 | Pass | Pass | Pass |
| embedded-testing | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| change-and-impact | Pass | Pass | Pass |
| embedded-debugging | Pass | Pass | Pass |
| requirements | Pass | Pass | Pass |
| codebase-analysis | Pass | Pass | Pass |
| Requirements Engineering | not parsed | not parsed | not parsed |
| MISRA C:2025 | not parsed | not parsed | not parsed |
| ISO 26262 Functional Safety | not parsed | not parsed | not parsed |
| Embedded C Code Review | not parsed | not parsed | not parsed |
| Change Management | not parsed | not parsed | not parsed |
| AUTOSAR SWC Design & Development | not parsed | not parsed | not parsed |
| AUTOSAR BSW & COM Stack | not parsed | not parsed | not parsed |

The 10 mode-aware skills carry a clean Pass across all three scanners (30 Pass, 0 Warn, 0 Fail). The 7 human-readable title listings all returned "not parsed" on every scanner, so there is no sampled verdict for those duplicate listings.

## Limitations

- Snapshot data, verified 2026-12-29: 911 combined installs across 17 indexed listings; 43 GitHub stars; MIT; last pushed 2026-07-06. Counts drift over time.
- The repository default branch is `master`, not `main`, so keep `master` in every raw URL.
- Seven indexed listings are human-readable titles that mirror seven of the ten skills; they carry "not parsed" security verdicts and duplicate the kebab-case listings.
- The skills reference the copyrighted MISRA C:2025 and ISO 26262 standards by citing rule and clause identifiers and paraphrasing intent; you must hold a licensed copy of each standard to apply them on a real project.
- The author describes the project as early, with feedback on gaps welcome.

## Related

- [Embedded Skills - Firmware and Debugger Setup](/hermes/skills/catalog/embeddedskills-setup)
- [ESP32 Firmware Engineer Skill - ESP-IDF Embedded Setup](/hermes/skills/catalog/esp32-firmware-skill-setup)
- [Embed AI Tool - Embedded Firmware Skill Suite Setup](/hermes/skills/catalog/leokemp223-embed-ai-tool-setup)
- [Embedded Engineering Skills - Arduino Maker Setup](/hermes/skills/catalog/embedded-engineering-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run codebase-analysis first on a new project so every other skill can read CODEBASE_MAP.md instead of re-reading the repo.
- Install one skill by name with `--skill <name>`; the title listings are duplicates, so install the kebab-case names.
- Hold a licensed copy of MISRA C:2025 and ISO 26262 before applying the skills to real work; the skills paraphrase, they do not redistribute.
- Target a specific agent with `-a claude-code` or `-a copilot` when you know where the skills will run.
- Use the built-in self-check and HTML report options to make each skill's output reviewable before it ships.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

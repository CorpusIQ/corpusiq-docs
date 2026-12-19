---
title: "MaaTutorial Skills - MaaFramework App Development Setup"
description: "windsland52/maatutorial: 0.9K combined installs across 4 listings; development-stage Agent Skills for building MaaFramework apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/windsland52-maatutorial-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "maaframework", "automation", "game automation"]
---

# MaaTutorial Skills - Setup Guide

**Source:** [windsland52/maatutorial](https://www.skills.sh/windsland52/maatutorial) via skills.sh - 0.9K combined installs across 4 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `master` branch, last pushed 2026-10-28, four skills at `skills/maafw-*/SKILL.md` (31 files).
**Category:** MaaFramework app development skills
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

MaaTutorial is a Chinese-language tutorial site for MaaFramework (MaaFW) application development, plus a set of four development-stage Agent Skills that load on demand in Claude Code, Codex and similar harnesses. The tutorial content and skill bodies are written in Chinese, while the skill names and intent routing stay clear for any agent.

The four skills map one to one onto the MaaFW layers: maafw-pipeline authors pipeline JSON, maafw-interface wires the interface.json, maafw-custom handles logic that pure JSON cannot express, and maafw-debug diagnoses and acceptance-tests a running app. They cover the full loop from first task through pre-delivery acceptance on a real device.

## Installation

The README lists the available skills and installs them globally:

```bash
npx skills add https://github.com/Windsland52/MaaTutorial --list
npx skills add https://github.com/Windsland52/MaaTutorial --global
```

The repo is a VuePress docs site plus the `skills/` directory; the local development and build commands are `pnpm docs:dev` and `pnpm docs:build`. Triage routing and capability boundaries live in `skills/README.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| maafw-pipeline | 235 | Authoring and reviewing MaaFW pipeline JSON: tasks, nodes, ROI sizing and next-chain refactors. |
| maafw-interface | 234 | Writing and reviewing interface.json with task entry points, presets and GUI option wiring. |
| maafw-custom | 233 | Implementing, registering and debugging MaaFW custom recognition and action logic. |
| maafw-debug | 232 | Debugging and acceptance-testing a MaaFW app on a device: recognition, clicks, ROI and stuck flows. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

MaaFW apps are built from pipeline JSON, interface files and custom logic, and the four skills map one to one onto those layers: pipeline authoring, interface wiring, custom code and debugging. For a Hermes agent the useful pattern is the triage split: maafw-debug diagnoses by five layers and hands the fix to the right authoring skill. The skills cover the full development loop from first task through pre-delivery acceptance on a real device. The tutorial and skill bodies are Chinese-language, so an agent that reads them directly needs translation. Note the repo carries no LICENSE file, so treat the skills as unlicensed until you confirm terms with the author.

## Usage

| You say | What happens |
|---|---|
| "Add a new task to this MaaFW pipeline" | maafw-pipeline drafts the pipeline JSON with nodes, ROI and next-chain branches. |
| "Wire a GUI option into the interface" | maafw-interface edits interface.json and its pipeline_override order. |
| "This logic needs custom recognition" | maafw-custom judges whether to write custom code and registers the custom action. |
| "Clicks are not landing on this screen" | maafw-debug diagnoses recognition and click placement against a live device. |
| "Acceptance-test the whole app before delivery" | maafw-debug runs end-to-end checks across pipeline, interface and custom changes. |
| "Refactor this pipeline for coordinate hygiene" | maafw-pipeline searches references and reviews the pipeline for anti-patterns. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Windsland52/MaaTutorial/master/skills/maafw-pipeline/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/Windsland52/MaaTutorial/master/skills/maafw-debug/SKILL.md | head -20
```

Then list the repo's installable skills to confirm all four are present:

```bash
npx skills add https://github.com/Windsland52/MaaTutorial --list
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| maafw-pipeline | Pass | Pass | Pass |
| maafw-interface | Pass | Pass | Pass |
| maafw-custom | Pass | Pass | Pass |
| maafw-debug | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings with 12 Pass and no Warn or Fail findings across all three scanners. The verdicts are clean, but the repo carries no LICENSE file, so licensing remains an open question separate from the security scans.

## Limitations

- Snapshot data, verified 2026-12-18: 934 combined installs across 4 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-10-28. Counts drift over time.
- The tutorial site and skill bodies are written in Chinese; agents that read the reference docs directly need translation.
- The repo carries no LICENSE file, so the skills have no stated license and should not be redistributed without confirming terms.
- The skills are development-stage and assume a device is attached for debug and acceptance work.
- The `master` branch is the default; keep it in any raw URLs rather than assuming `main`.

## Related

- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load skills by intent, not order: pipeline for authoring, interface for wiring, custom for code, debug for diagnosis.
- Run the `--list` install command first to see the four available skills before a global install.
- Debug with a device attached; the acceptance checks assume a real MaaFW app is running.
- Keep a translator handy if you read the reference docs, which are Chinese-language.
- Confirm licensing with the author before production use, since the repo ships no LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

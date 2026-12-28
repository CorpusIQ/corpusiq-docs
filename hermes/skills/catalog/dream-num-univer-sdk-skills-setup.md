---
title: "Univer SDK Skills - Spreadsheet Agent Tools Setup"
description: "dream-num/univer-sdk-skills: 0.6K combined installs across 3 listings; developer skills for integrating, extending and running Univer spreadsheets."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dream-num-univer-sdk-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "spreadsheets", "univer", "sdk"]
---

# Univer SDK Skills - Setup Guide

**Source:** [dream-num/univer-sdk-skills](https://www.skills.sh/dream-num/univer-sdk-skills) via skills.sh - 0.6K combined installs across 3 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 14 stars, Apache-2.0 license, `main` branch, last pushed 2026-04-24, one skill per folder under `skills/<skill>/SKILL.md`, 44 files.
**Category:** Univer (spreadsheet, document and presentation engine) developer skills
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

dream-num/univer-sdk-skills ships developer skills for Univer, the open-source spreadsheet, document and presentation engine. They give AI agents accurate guidance for embedding Univer into React, Vue 3, Web Component or Node.js projects, writing custom plugins, and integrating the Pro edition. Three skills are indexed on skills.sh; the repository also carries a fourth directory, `univer-integrate`, that the index does not list.

Each skill pairs a SKILL.md with reference files, and the plugin-development skill adds a scaffold script. The suite targets external app developers, Pro users, backend developers, plugin developers and AI agents, and is designed for the open-source `@univerjs/*` packages, meant to be used alongside the official Univer docs.

## Installation

Install every skill with the skills CLI, or one skill by name:

```bash
npx skills add dream-num/univer-sdk-skills
npx skills add dream-num/univer-sdk-skills --skill univer-plugin-dev
npx skills add dream-num/univer-sdk-skills --skill univer-pro-integrate
npx skills add dream-num/univer-sdk-skills --skill univer-node-backend
npx skills add dream-num/univer-sdk-skills --global
```

Or clone and symlink into your agent's skills folder; the README documents `~/.codex/skills/`, `~/.claude/skills/`, `~/.cursor/skills/`, `~/.gemini/skills/`, `~/.kimi/skills/` and the universal `~/.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| univer-plugin-dev | 246 | Write custom Univer plugins: commands, Facade API extensions, toolbars, shortcuts and events. |
| univer-node-backend | 214 | Run Univer in Node.js for headless spreadsheet processing and server-side formulas. |
| univer-pro-integrate | 188 | Integrate Univer Pro: collaboration, XLSX/DOCX import-export, printing, pivot tables and licensing. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Spreadsheet work through an AI agent fails most often on API detail: the wrong plugin registration order, a Facade class called the wrong way, or a Pro feature wired without its license. These skills encode the specifics an agent would otherwise invent, so a Hermes agent gets the correct Facade API surface and plugin lifecycle instead of guessing.

The backend skill matters for builders who process workbooks without a browser: it covers Node.js plugin registration, the RPC formula worker setup, and batch report generation, so server-side spreadsheet work runs headless and reliably.

The plugin-dev skill closes the loop for teams that extend Univer themselves, grounding command registration, UI extensions and event wiring in the real APIs rather than a model's recollection of them.

## Usage

| You say | What happens |
|---|---|
| "Write a custom Univer plugin" | Loads univer-plugin-dev and walks the command system, Facade extension and toolbar wiring. |
| "Generate a report from spreadsheets on the server" | Loads univer-node-backend and runs Univer headless in Node.js with formula workers. |
| "Add real-time collaboration to my sheets" | Loads univer-pro-integrate and sets up collaboration clients and license plugins. |
| "Import XLSX and export DOCX" | Loads univer-pro-integrate and configures the exchange client for import and export. |
| "Add a toolbar button and a shortcut" | Loads univer-plugin-dev and registers the command plus its UI extension. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dream-num/univer-sdk-skills/main/skills/univer-plugin-dev/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dream-num/univer-sdk-skills/main/skills/univer-node-backend/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| univer-plugin-dev | Pass | Pass | Pass |
| univer-node-backend | Pass | Pass | Pass |
| univer-pro-integrate | Pass | Pass | Pass |

The sample covers all 3 indexed listings, with 9 Pass, 0 Warn and 0 Fail across the three scanners. No findings in this sample; still re-check the skills.sh pages before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 648 combined installs across 3 indexed listings; 14 GitHub stars; Apache-2.0; last pushed 2026-04-24. Counts drift over time.
- The repository also ships `skills/univer-integrate/` (React, Vue, Web Component and Node embedding), which skills.sh does not index; it is installed via `--skill univer-integrate`.
- Designed for the open-source `@univerjs/*` packages; APIs change across Univer releases, so pair the skills with the official docs.
- Univer Pro features need a license and, for some capabilities, a server backend.
- Last pushed 2026-04-24, so the guidance may lag newer Univer releases.

## Related

- [Teable Agent Skills - AI Spreadsheet Operations Setup](/hermes/skills/catalog/teable-agent-skills-setup)
- [Agent-XLSX - Excel CLI for Agents Setup](/hermes/skills/catalog/apetta-agent-xlsx-setup)
- [OfficeCLI Skills - Word, Excel and PowerPoint Setup](/hermes/skills/catalog/iofficeai-officecli-setup)
- [Claude Office Skills - XLSX, DOCX and PPTX Setup](/hermes/skills/catalog/tfriedel-claude-office-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Read the reference files alongside the SKILL.md; the Facade API guide and common-task recipes carry the detail the main file summarizes.
- For server-side work, prefer univer-node-backend over browser tooling; it avoids spinning up a headless browser for plain data processing.
- Register the license plugin first when integrating Pro features; the license-first order is the documented requirement.
- Keep the official Univer docs open alongside the skill; the skills target a specific Univer version range and do not replace the docs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

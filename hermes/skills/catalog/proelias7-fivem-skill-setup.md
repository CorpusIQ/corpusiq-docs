---
title: "FiveM Skill - GTA Roleplay Framework Skills Setup"
description: "proelias7/fivem-skill: 0.8K combined installs across 7 listings; FiveM development skills for vRP, QBCore, Qbox and ESX frameworks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/proelias7-fivem-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "fivem", "lua", "game development"]
---

# FiveM Skill - Setup Guide

**Source:** [proelias7/fivem-skill](https://www.skills.sh/proelias7/fivem-skill) via skills.sh - 0.8K combined installs across 7 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 7 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-11-26, framework skills in `skills/<name>/SKILL.md` with split references, 36 files.
**Category:** Game development / FiveM server scripting
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 1 Warn, 1 Fail.

proelias7/fivem-skill is a source of truth for FiveM patterns, consumed by the fxmind tooling as the `fivem` knowledge pack. It covers development best practices that apply across frameworks, plus dedicated skills for vRP Creative Network, QBCore, Qbox and ESX Legacy, and a React-based NUI guide.

The fivem-development skill is a thin router with split references (communication, performance, architecture, style, security, api, audit-passes, quality-gates), and audit reports are produced through fxmind's `/fxmind audit` workflow. Skills install to `.fxmind/skills/` in the FiveM project.

## Installation

Via fxmind (recommended), which consumes this repo as the `fivem` knowledge pack:

```bash
npx github:fx-mind/fxmind --pack fivem -y
```

Or via the skills CLI only:

```bash
npx skills add proelias7/fivem-skill
```

Skills install to `.fxmind/skills/` in the FiveM project; audit reports write to `.fxmind/audits/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fivem-development | 343 | Framework-agnostic best practices: performance, security, client/server communication, cache, quality gates and /fxmind audits. |
| qbox-framework | 163 | Qbox Project (qbx_core) resources: exports-based API, bridge compatibility, Ox integration and best practices. |
| esx-framework | 117 | ESX Framework (Legacy) resources: core object, xPlayer functions, events, callbacks, items, jobs and oxmysql. |
| qbcore-framework | 93 | QBCore Framework resources: core object, player management, callbacks, events, items, jobs, gangs and oxmysql. |
| fivem-react-nui | 72 | NUI interfaces with React 18, TypeScript, Vite, Tailwind CSS v3 and Zustand, for any backend framework. |
| vrp-framework | 38 | vRP Creative Network with Lua: Proxy/Tunnel system, Passport, inventory, money, groups, identity and vRPEX. |
| qbcore-development | 1 | No counterpart directory in the current skills/ tree (the repo ships qbcore-framework). |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

FiveM development mixes Lua server code, client scripts and NUI interfaces, and the framework choice (vRP, QBCore, Qbox, ESX) changes the entire API surface. These skills give an agent the correct core-object patterns, event and callback conventions, and database usage for each framework instead of a generic Lua answer.

The fivem-development router is the portable part: performance rules, security and quality gates that apply regardless of framework, plus an audit workflow that writes a report instead of just an answer.

## Usage

| You say | What happens |
|---|---|
| "Audit this FiveM resource" | Runs the /fxmind audit workflow and reads SKILL.md plus audit-passes and security sections. |
| "Scaffold an ESX resource" | Builds a resource with core object, xPlayer functions, events and callbacks. |
| "Build a QBCore job script" | Uses QBCore.Functions, GetCoreObject and oxmysql patterns. |
| "Make a React NUI for my server" | Sets up React 18, TypeScript, Vite, Tailwind and Zustand with observe/Post hooks. |
| "Convert this resource to Qbox" | Applies the exports-based qbx_core API and Ox integration. |
| "Write a vRP money script" | Uses the Proxy/Tunnel system, Passport and datatable conventions. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/proelias7/fivem-skill/main/skills/fivem-development/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/proelias7/fivem-skill/main/skills/esx-framework/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fivem-development | Pass | Pass | Pass |
| qbox-framework | Pass | Pass | Pass |
| esx-framework | Pass | Pass | Pass |
| qbcore-framework | Pass | Pass | Pass |
| fivem-react-nui | Pass | Pass | Fail |
| vrp-framework | Pass | Pass | Warn |
| qbcore-development | Pass | Pass | Pass |

The sample covers all 7 indexed listings. fivem-react-nui carries a Snyk Fail and vrp-framework a Warn; the rest pass. These are Lua and TypeScript reference skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 827 combined installs across 7 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-11-26. Counts drift over time.
- The README states MIT but the repository ships no LICENSE file; treat the repo root as unlicensed unless a file appears upstream.
- The qbcore-development listing has no counterpart directory in the current tree (the repo ships qbcore-framework).
- The recommended install path goes through the separate fxmind tooling, so the skills are split across two repos (this one and fx-mind/fxmind).
- Audit output lands in `.fxmind/audits/`, which requires the fxmind toolchain rather than the skills CLI alone.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Agently Skills - Framework Agent Development Setup](/hermes/skills/catalog/agently-skills-setup)
- [Skybridge - MCP Apps Framework Setup](/hermes/skills/catalog/alpic-skybridge-setup)
- [Angular Ecosystem Skills - Angular Development Setup](/hermes/skills/catalog/angular-ecosystem-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install through fxmind when you want the audit workflow; use the skills CLI when you only want the reference docs.
- Run `/fxmind audit resources/[novos]/myresource` and let the agent read audit-passes and security sections on demand.
- Pick the framework skill by the server's framework, and let fivem-development handle the framework-agnostic rules.
- Use fivem-react-nui for any in-game interface regardless of the backend framework, since NUI is backend-agnostic.
- Read each framework SKILL.md before generating code, because the core-object and event conventions differ per framework.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

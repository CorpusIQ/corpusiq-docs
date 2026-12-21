---
title: "FiveAI Skills - FiveM (cfx.re) Skills Setup"
description: "germanfndez/fiveai-skills: 4.4K combined installs across 13 listings; curated FiveM (cfx.re) skills for AI assistants."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/germanfndez-fiveai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "fivem", "cfx.re", "lua", "game development"]
---

# FiveAI Skills - Setup Guide

**Source:** [germanfndez/fiveai-skills](https://www.skills.sh/germanfndez/fiveai-skills) via skills.sh - 4.4K combined installs across 13 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 21 stars, MIT license, `main` branch, last pushed 2026-10-17, 13 skills at `skills/<name>/SKILL.md` with per-skill `rules/` directories plus a `.agents/skills/skill-creator` copy (106 files).
**Category:** FiveM / cfx.re game development
**Quality Tier:** 🟢 Green. 13 of 13 sampled skills, 3 scanners each: 39 Pass, 0 Warn, 0 Fail.

FiveAI Skills is a community-driven collection that gives AI assistants and coding agents accurate, up-to-date knowledge of FiveM, the GTA V multiplayer modification framework from the cfx.re platform. The thirteen skills span the whole stack: Lua basics, resource structure, NUI interfaces, security hardening, the Ox library suite (ox_lib, oxmysql, ox_inventory, ox_target), the ESX and QBCore frameworks, deployment, and the Fivemanage SDK.

The suite is authored once under `skills/` and shipped as a plugin for Codex, Cursor, Hermes, DeepSeek Harness, Claude Code and CodeBuddy, while staying compatible with `npx skills`. Each skill pairs a SKILL.md discovery entry with a `rules/` directory of concrete guidance, and every skill has a companion guide with common mistakes, install steps and FAQ at usefiveai.vercel.app/skills. The same skills also power FiveAI, a FiveM AI assistant that runs beside a server and reads its txAdmin console and resources.

## Installation

The repository installs as a native plugin on several hosts, or as plain skill files. For Hermes:

```bash
hermes plugins install germanfndez/fiveai-skills --no-enable
hermes plugins list
hermes plugins enable fiveai-skills
```

For skill files only:

```bash
npx skills add germanfndez/fiveai-skills
npx skills add germanfndez/fiveai-skills -g
```

Other hosts use their own plugin commands: Codex uses `codex plugin marketplace add germanfndez/fiveai-skills` then `codex plugin add fiveai-skills@fiveai`; Claude Code and CodeBuddy use `/plugin marketplace add germanfndez/fiveai-skills` and `/plugin install fiveai-skills@fiveai`. DeepSeek Harness installs the repo as a bundle with `dsh plugin --profile web add github:germanfndez/fiveai-skills`. A checkout validates with `npm test` or `npm run validate`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fivem-nui | 731 | Build FiveM NUI pages, wire Lua-browser messaging, callbacks and focus. |
| fivem-security | 645 | Harden FiveM net events and server-side validation. |
| fivem-basics | 576 | Structure resources, manifests, events and exports for FiveM Lua. |
| lua-basics | 491 | Write effective, performant Lua for FiveM resources. |
| fivemanage | 413 | Install and use the Fivemanage SDK for images and centralized logs. |
| esx-framework | 371 | Build ESX Legacy resources with server/client functions, xPlayer methods, callbacks and events. |
| qbcore-framework | 319 | Build qb-core resources with player methods, callbacks and events. |
| oxmysql | 177 | Write server-side SQL with oxmysql. |
| oxlib | 171 | Use ox_lib UI, callbacks, commands and zones. |
| fivem-deployment | 162 | Pick, pin and deploy a supported FXServer build. |
| ox-inventory | 154 | Server and client exports for ox_inventory. |
| ox-target | 151 | Add targetable entities, models, players and zones with exports.ox_target. |
| skill-creator | 43 | Guide for creating effective skills with frontmatter, workflows and output patterns. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Generic AI knowledge gets FiveM wrong: the client/server split, events, exports, state bags, `fxmanifest.lua` structure and the Ox library APIs are all platform-specific, and a wrong suggestion means broken resources. FiveAI Skills encode that domain knowledge as rules, so an agent answers against the official FiveM and Ox docs instead of half-remembered patterns.

For a builder the layout is the point: each skill is a SKILL.md discovery entry plus a `rules/` directory the agent reads on demand, so a resource-writing task loads only the relevant guidance. The security skill is worth singling out, since FiveM servers run untrusted client code and the standard hardening rules (server authority, distance checks, rate limiting, event validation) prevent exploits.

The suite also reaches beyond writing: fivem-deployment pins a supported FXServer build, and fivemanage handles images and centralized logs, so one install covers the operational side of running a server too.

## Usage

| You say | What happens |
|---|---|
| "Create a new FiveM resource with a fxmanifest" | The fivem-basics skill guides the resource structure, manifest and client/server script split. |
| "Add a NUI menu to my resource" | The fivem-nui skill covers ui_page, SendNUIMessage and RegisterNUICallback wiring. |
| "Is this server event exploitable?" | The fivem-security skill reviews server authority, validation and rate limiting. |
| "Query the database from my resource" | The oxmysql skill shows prepared statements, placeholders and transactions. |
| "Make an object players can target" | The ox-target skill adds targetable entities, models, players and zones. |
| "Update my server to a supported FXServer build" | The fivem-deployment skill picks and pins the recommended build. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/germanfndez/fiveai-skills/main/skills/fivem-nui/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/germanfndez/fiveai-skills/main/skills/oxmysql/SKILL.md | head -12
```

After installing, list the skills with `hermes plugins list` and load one with `skill_view`; a checkout can be validated with `npm run validate`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fivem-nui | Pass | Pass | Pass |
| fivem-security | Pass | Pass | Pass |
| fivem-basics | Pass | Pass | Pass |
| lua-basics | Pass | Pass | Pass |
| fivemanage | Pass | Pass | Pass |
| esx-framework | Pass | Pass | Pass |
| qbcore-framework | Pass | Pass | Pass |
| oxmysql | Pass | Pass | Pass |
| oxlib | Pass | Pass | Pass |
| fivem-deployment | Pass | Pass | Pass |
| ox-inventory | Pass | Pass | Pass |
| ox-target | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |

The sample covers 13 of 13 indexed listings. All 39 verdicts across the three scanners are Pass, with no Warn or Fail results.

## Limitations

- Snapshot data, verified 2026-12-21: 4,404 combined installs across 13 indexed listings; 21 GitHub stars; MIT license; last pushed 2026-10-17. Counts drift over time.
- The skills target the FiveM (cfx.re) stack specifically; they are not general-purpose game or web development skills.
- The repository ships plugin manifests for several hosts, but the skills themselves remain the single authored source under `skills/`.
- Twelve skills are published under `skills/`, while skill-creator is a bundled copy under `.agents/skills/skill-creator` used for authoring new skills.
- The `hermes plugins` install path is documented in the README; confirm the plugin name against the marketplace before enabling.

## Related

- [Oakoss Agent Skills - Curated Web Dev Skills Setup](/hermes/skills/catalog/oakoss-agent-skills-setup)
- [Reverse Skill - Security Research Router Pack](/hermes/skills/catalog/reverse-skill-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point the agent at the per-skill `rules/` directory for the exact topic instead of loading the whole suite for one change.
- Read the skill's guide at usefiveai.vercel.app/skills before a first install; each covers common mistakes and FAQ.
- Keep the Fivemanage and deployment skills updated, since server artifacts and SDK endpoints change over time.
- Use `npm run validate` on a checkout to confirm the plugin structure before wiring it into an agent.
- Prefer the `skills/` source as the single truth when several plugin manifests are present.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

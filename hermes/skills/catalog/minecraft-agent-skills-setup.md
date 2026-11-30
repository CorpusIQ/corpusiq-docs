---
title: "Minecraft Agent Skills - Mod and Datapack Suite"
description: "jahrome907/minecraft-agent-skills: 4.5K combined installs. 13 skills for Minecraft mods, plugins, datapacks, resource packs and server admin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/minecraft-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "minecraft", "modding", "datapacks", "game development"]
---

# Minecraft Agent Skills - Setup Guide

**Source:** [jahrome907/minecraft-agent-skills](https://www.skills.sh/jahrome907/minecraft-agent-skills) via skills.sh - 4.5K combined installs across 13 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)
**GitHub:** 219 stars, MIT license, `main` branch, last pushed 2026-11-24, `SKILL.md` files mirrored under `.agents/skills/`, `.claude/skills/`, `.codex/skills/` and `plugins/minecraft-codex-skills/skills/`
**Category:** Game Development - Minecraft modding, datapacks, resource packs, server admin and WorldEdit
**Quality Tier:** 🟠 Orange - two sampled listings fail Snyk and five warn on Snyk; the other scanners pass across all 13.

Minecraft Agent Skills is a 13-skill bundle from jahrome907 for building Minecraft mods, plugins, datapacks, resource packs, art and server administration. It ships as a dual-target plugin bundle for Codex and Claude Code, and the same skills are mirrored under `.agents/skills/`, `.claude/skills/` and `.codex/skills/` so each host can load the folders directly.

The suite targets Minecraft 26.x as the current baseline, with examples and reference material for legacy 1.21.x and Forge 1.20.1. Each skill is a self-contained SKILL.md with reference docs plus bundled validator scripts that check datapack, resource pack, plugin, world generation, testing and CI layouts, so an agent can validate file structure before handing work back.

## Installation

Copy the skill folders for the host you use, or install the plugin bundle. For Claude Code:

```bash
claude --plugin-dir ./plugins/minecraft-codex-skills
```

For Codex, Google Antigravity or Gemini CLI, copy `.agents/skills/` into the project's `.agents/skills/`; older Codex hosts use the `.codex/skills/` legacy location. For the Codex plugin, keep `.agents/plugins/marketplace.json` and `plugins/minecraft-codex-skills/` under the same project root, open the plugins surface and install `minecraft-codex-skills`. Install one copy per host and preserve unrelated local skills; `minecraft-imagegen` needs an image-generation tool supplied by the host.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| minecraft-modding | 1,072 | NeoForge, Fabric and Forge 1.20.1 mods |
| minecraft-resource-pack | 435 | Textures, models, sounds, fonts and shaders |
| minecraft-testing | 423 | JUnit, MockBukkit and GameTests |
| minecraft-datapack | 321 | Vanilla datapacks, functions, loot and advancements |
| minecraft-server-admin | 296 | Hosting, tuning, backups, proxies and operations |
| minecraft-world-generation | 290 | Biomes, dimensions, structures and features |
| minecraft-plugin-dev | 284 | Paper, Bukkit and Spigot plugins |
| minecraft-multiloader | 257 | Architectury projects targeting NeoForge and Fabric |
| minecraft-commands-scripting | 257 | Commands, scoreboards, NBT and RCON scripting |
| minecraft-ci-release | 244 | GitHub Actions and Modrinth/CurseForge releases |
| minecraft-imagegen | 227 | Pack art, concepts, thumbnails and UI mockups |
| minecraft-worldedit-ops | 213 | Safe WorldEdit selections, schematics and brushes |
| minecraft-essentials-ops | 192 | EssentialsX configuration, moderation and economy |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Minecraft's loader ecosystem is fragmented across NeoForge, Fabric, Forge, Paper and Bukkit, and version syntax shifted between 1.21.x and the 26.x baseline, so an agent working from memory mixes up API names and pack formats. Each skill here pins one subsystem to the correct loaders and versions, giving the agent a recall path instead of a guess.

The bundled validators are the notable part: datapack, resource pack, plugin, world generation, testing and CI skills each ship a script that checks file structure and common mistakes before the agent declares success. That turns agent output into something verifiable in a project where a single malformed JSON file silently breaks a pack.

For a builder agent, the suite is a vendor-maintained reference for mod and plugin development with cross-references between skills, so a task that spans loaders, tests and releases routes to the right SKILL.md instead of one bloated document.

## Usage

| You say | What happens |
|---|---|
| "Fix this Paper 1.21.11 command without upgrading the server." | minecraft-plugin-dev and minecraft-commands-scripting recall the Bukkit and command APIs for the legacy version. |
| "Add a 26.3 datapack recipe and verify its files." | minecraft-datapack provides the function, recipe and pack metadata layout plus the validate-datapack script. |
| "Review this Velocity configuration and suggest changes." | minecraft-server-admin covers proxy setup, tuning and live operations. |
| "Generate a pack icon and concept art for my mod." | minecraft-imagegen scaffolds the asset brief and prompt patterns for the host image model. |
| "Set up CI that publishes to Modrinth and CurseForge." | minecraft-ci-release provides the workflow and publishing reference. |
| "Add a custom biome and dimension to my datapack." | minecraft-world-generation recalls worldgen JSON structure and registration. |
| "Safely select and flatten a region with WorldEdit." | minecraft-worldedit-ops provides safe selection, mask and brush procedures. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/jahrome907/minecraft-agent-skills/main/.agents/skills/minecraft-modding/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/jahrome907/minecraft-agent-skills/main/plugins/minecraft-codex-skills/skills/minecraft-datapack/SKILL.md | head -20
```

Confirm each skill's SKILL.md names the loaders and Minecraft versions it covers, then check the reference docs under `references/` and the validator scripts under `scripts/` exist before relying on a skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| minecraft-modding | Pass | Pass | Warn |
| minecraft-resource-pack | Pass | Pass | Warn |
| minecraft-testing | Pass | Pass | Pass |
| minecraft-datapack | Pass | Pass | Warn |
| minecraft-server-admin | Pass | Pass | Fail |
| minecraft-world-generation | Pass | Pass | Pass |
| minecraft-plugin-dev | Pass | Pass | Pass |
| minecraft-multiloader | Pass | Pass | Pass |
| minecraft-commands-scripting | Pass | Pass | Fail |
| minecraft-ci-release | Pass | Pass | Warn |
| minecraft-imagegen | Pass | Pass | Pass |
| minecraft-worldedit-ops | Pass | Pass | Pass |
| minecraft-essentials-ops | Pass | Pass | Warn |

All 13 sampled listings pass Gen Agent Trust Hub and Socket. Two listings fail Snyk (minecraft-server-admin and minecraft-commands-scripting), five warn on Snyk and six pass Snyk.

## Limitations

- Snapshot data, verified 2026-11-30: 4,511 combined installs across 13 indexed listings; 219 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- The suite targets Minecraft 26.x as the current baseline; the 1.21.x and Forge 1.20.1 references are legacy and may not reflect newer loader behavior.
- The same 13 skills are mirrored across `.agents/skills/`, `.claude/skills/`, `.codex/skills/` and the plugin bundle; loading both raw folders and the plugin can expose duplicate skills.
- `minecraft-imagegen` needs an image-generation tool supplied by the host or a connected integration; it does not generate images on its own.
- Two listings (minecraft-server-admin and minecraft-commands-scripting) carry Snyk Fail verdicts; review them before production use.

## Related

- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup)
- [Three.js Skills - 3D Graphics Toolkit for Agents](/hermes/skills/catalog/threejs-skills-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one copy per host and skip copying the repository's AGENTS.md into a Minecraft project.
- Copy only the selected skill folders when you do not need the whole 13-skill bundle.
- State the Minecraft version in each prompt; the skills treat 26.x, 1.21.x and Forge 1.20.1 differently.
- Use minecraft-modding for a single loader and minecraft-multiloader only when one codebase must target both NeoForge and Fabric.
- Use minecraft-datapack for complete datapack structures and minecraft-commands-scripting for command-only work.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

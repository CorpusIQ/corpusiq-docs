---
title: "Minecraft Agent Skills Bundle - Setup Guide"
description: "aikusan/minecraft-agent-skills-bundle: 0.7K combined installs across 20 listings; Minecraft server, mod, plugin and datapack agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aikusan-minecraft-agent-skills-bundle-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "minecraft", "game development", "server administration"]
---

# Minecraft Agent Skills Bundle - Setup Guide

**Source:** [aikusan/minecraft-agent-skills-bundle](https://www.skills.sh/aikusan/minecraft-agent-skills-bundle) via skills.sh - 0.7K combined installs across 20 indexed listings; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 15 stars, MIT license, `main` branch, last pushed 2026-10-03, 20 skills under `.agents/skills/<name>/SKILL.md` with byte-aligned mirrors in `.claude/skills/`, `.codex/skills/` and `plugins/minecraft-codex-skills/skills/`, 673 files.
**Category:** Minecraft server administration and mod/plugin development
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

aikusan/minecraft-agent-skills-bundle is an original, owner-managed set of Minecraft agent skills for Codex, Claude Code, and plugin-based hosts. Its 20 indexed listings route Minecraft work across Java server administration, Bedrock operations, plugin and mod development, datapacks, resource packs, crossplay, testing, bot-QA playthroughs, release automation and generated-asset planning.

The repository is a standalone project (not a fork) and is unaffiliated with Mojang or Microsoft. Multi-step requests are split across specialist subagents where the host supports them, with minecraft-task-router as the entry point that classifies a request, applies tie-breakers between overlapping skills, orders the work with safety gates and hands each part to a specialist. Canonical content lives under `.agents/skills/`, mirrored byte-for-byte to `.claude/skills/` and `.codex/skills/` and shipped as the minecraft-codex-skills plugin.

## Installation

The README installs by cloning the repository and copying the tree for the host you use. The skills.sh listing uses `npx skills add aikusan/minecraft-agent-skills-bundle` (from the listing).

```bash
git clone https://github.com/AIKUSAN/minecraft-agent-skills-bundle.git
cd minecraft-agent-skills-bundle
# Codex raw skills (project-local routing)
cp -R .agents /path/to/your/project/
# Claude Code raw skills (plus the five specialist subagents)
cp -R .claude /path/to/your/project/
# Claude Code plugin
claude --plugin-dir ./plugins/minecraft-codex-skills
```

Codex local-marketplace installs expect the full repository layout, so `.agents/plugins/marketplace.json` and `plugins/minecraft-codex-skills/` stay under one repo root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| minecraft-bedrock-addon-dev | 75 | Bedrock add-ons for 1.21.x: resource and behavior packs, manifests, Script API JS/TS, custom blocks and items, .mcpack packaging. |
| minecraft-modding | 51 | NeoForge and Fabric mod development: blocks, items, entities, recipes, commands, GUIs and data generation. |
| minecraft-resource-pack | 44 | Java resource packs: block and item models, textures, sounds, MCMETA animations, fonts and pack.mcmeta. |
| minecraft-bedrock-server-admin | 35 | Bedrock Dedicated Server operation: install, server.properties, allowlists, packs, backups and incident response. |
| minecraft-resource-pack-conversion | 35 | Java-to-Bedrock resource pack conversion with .mcpack output and unsupported-asset reports. |
| minecraft-imagegen | 34 | Minecraft raster assets (pack icons, banners, promo art, thumbnails) via the host's image tool. |
| minecraft-testing | 33 | Automated tests for mods and plugins: GameTests, JUnit 5, MockBukkit and CI workflows. |
| minecraft-permissions-admin | 33 | LuckPerms and Vault permissions: groups, tracks, contexts, grants, audits and rollback. |
| minecraft-crossplay-ops | 31 | Geyser and Floodgate Java-to-Bedrock crossplay, auth choices and pack delivery. |
| minecraft-bot-qa | 31 | Bot playthroughs of a dev server on Java (Mineflayer) and Bedrock, with logs and judge reports. |
| minecraft-server-admin | 30 | Java server orchestration for Paper, Purpur, Folia and Velocity: plugins, tuning, backups, incidents. |
| minecraft-plugin-dev | 30 | Paper/Bukkit plugin development: commands, events, schedulers, PDC, Adventure and Vault. |
| minecraft-world-generation | 29 | Custom biomes, dimensions, features, structure sets and biome modifiers for 1.21.x. |
| minecraft-ci-release | 29 | CI/CD and release automation: GitHub Actions, Modrinth and CurseForge publishing, versioning. |
| minecraft-task-router | 26 | Routes multi-skill requests: classifies, breaks ties, orders work with safety gates and delegates. |
| minecraft-worldedit-ops | 25 | WorldEdit selections, masks, schematics, brushes and safe rollback for build/admin work. |
| minecraft-multiloader | 25 | Architectury multiloader mods targeting NeoForge and Fabric from one codebase. |
| minecraft-essentials-ops | 25 | EssentialsX operation: kits, warps, homes, economy, moderation and permissions. |

The remaining 2 indexed listings range from 24 to 24 installs (minecraft-datapack and minecraft-commands-scripting).

## Why This Matters for Hermes Agents

Minecraft server work is a deep, easy-to-hallucinate domain: version-specific APIs (Paper 26.x versus 1.21.x, NeoForge versus Fabric), pack format numbers and permission/rollout order all drift between releases. This bundle encodes that knowledge in named skills so an agent loads the right reference instead of guessing from memory.

The routing skill is the real value. A broad request such as "set up crossplay for Bedrock players" spans server admin, crossplay, permissions and rollback, and minecraft-task-router breaks it into ordered, safety-gated steps rather than one flat answer. Hosts with subagents (Claude Code) parallelize the parts; Codex runs the same plan one skill at a time.

The skills are also explicit about scope: they target 1.21.x and flag that 26.x mod loaders are not yet updated, and the bot-QA kit insists on throwaway accounts on dev servers only. That boundary-stating is what keeps an agent from shipping unsafe server changes.

## Usage

| You say | What happens |
|---|---|
| "Set up a Paper survival server" | Loads minecraft-server-admin and plans plugins, tuning, backups and hardening. |
| "Build a Paper plugin that gives a speed boost on eating a golden apple" | Loads minecraft-plugin-dev and writes the command, event and PDC cooldown. |
| "Convert this Java resource pack to Bedrock" | Loads minecraft-resource-pack-conversion and produces a .mcpack with unsupported-asset notes. |
| "Make a Bedrock add-on with a Script API welcome message" | Loads minecraft-bedrock-addon-dev and writes the behavior pack plus manifests. |
| "Join my dev server with bots and click every menu" | Loads minecraft-bot-qa and runs the Java and Bedrock bot walkthrough. |
| "Plan a Velocity network with Geyser for Bedrock players" | Loads minecraft-task-router and routes across server admin, crossplay and permissions. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AIKUSAN/minecraft-agent-skills-bundle/main/.agents/skills/minecraft-server-admin/SKILL.md | head -8
```

After installing, confirm the skills are present under `.agents/skills/` (or `.claude/skills/`) and read minecraft-task-router's SKILL.md for the routing map.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| minecraft-bedrock-addon-dev | Pass | Pass | Pass |
| minecraft-modding | Pass | Pass | Pass |
| minecraft-resource-pack | Pass | Pass | Pass |
| minecraft-bedrock-server-admin | Pass | Pass | Pass |
| minecraft-resource-pack-conversion | Pass | Pass | Pass |
| minecraft-imagegen | Pass | Pass | Warn |
| minecraft-testing | Pass | Pass | Pass |
| minecraft-permissions-admin | Pass | Pass | Pass |
| minecraft-crossplay-ops | Pass | Pass | Pass |
| minecraft-bot-qa | Pass | Pass | Pass |
| minecraft-server-admin | Pass | Pass | Pass |
| minecraft-plugin-dev | Pass | Pass | Pass |
| minecraft-world-generation | Pass | Pass | Pass |
| minecraft-ci-release | Pass | Pass | Pass |
| minecraft-task-router | Pass | Pass | Pass |
| minecraft-worldedit-ops | Pass | Pass | Pass |
| minecraft-multiloader | Pass | Pass | Pass |
| minecraft-essentials-ops | Pass | Pass | Pass |
| minecraft-datapack | Pass | Pass | Pass |
| minecraft-commands-scripting | Pass | Warn | Fail |

The sample covers 20 of 20 indexed listings, with 57 Pass, 2 Warn and 1 Fail across the three scanners. minecraft-imagegen carries a Snyk Warn, and minecraft-commands-scripting carries a Socket Warn plus a Snyk Fail, so review that page before use.

## Limitations

- Snapshot data, verified 2026-12-31: 669 combined installs across 20 indexed listings; 15 GitHub stars; MIT; last pushed 2026-10-03. Counts drift over time.
- Adoption is modest (15 stars, 2026-10-03 last push), so treat it as a slow-moving, possibly stale collection.
- One sampled skill fails a scanner: minecraft-commands-scripting carries a Snyk Fail and a Socket Warn.
- NeoForge and Fabric references are 1.21.x only; the README states 26.x mod loaders are not updated yet.
- The bot-QA kit needs Node 20+ (Java bots) and Node 24+ (Bedrock bots), and a C++ toolchain unless you pass `--ignore-scripts`.
- It is an independent community project, not affiliated with Mojang or Microsoft.

## Related

- [Minecraft Agent Skills - Mod and Datapack Suite](/hermes/skills/catalog/minecraft-agent-skills-setup)
- [Yuki001 Game Dev Skills - Agent Game Development Setup](/hermes/skills/catalog/yuki001-game-dev-skills-setup)
- [fcsouza Agent Skills - Game Dev and Agent Toolkit Setup](/hermes/skills/catalog/fcsouza-agent-skills-setup)
- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from minecraft-task-router for any request that spans skills or is unclear about Java versus Bedrock.
- Target Paper 26.2 for new plugins but keep the 1.21.x line in mind for older servers.
- Use throwaway accounts and a dev/staging server only for minecraft-bot-qa.
- Edit canonical content in `.agents/`, then sync mirrors with `bash ./scripts/sync-skills-layout.sh sync`.
- Copy only the individual skill directories you need instead of the whole 673-file tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

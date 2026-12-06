---
title: "Unreal Engine Skills - UE 5.9 Agent Knowledge Library Setup"
description: "kevinpbuckley/unreal-engine-skills: 4,164 installs across 96 listings; UE 5.9 domain skills with engine-source citations, C++, Blueprints and Python."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kevinpbuckley-unreal-engine-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "unreal engine", "game development", "cpp", "python"]
---

# Unreal Engine Skills - Setup Guide

**Source:** [kevinpbuckley/unreal-engine-skills](https://www.skills.sh/kevinpbuckley/unreal-engine-skills) via skills.sh - 4.2K combined installs across 96 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [kevinpbuckley/unreal-engine-skills](https://github.com/kevinpbuckley/unreal-engine-skills), 125 stars, None license, branch master, last pushed 2026-11-29, not archived. 83 SKILL.md files in a 285-file tree. Under skills/<category>/<skill-id>/, with references, evals and three install paths: hosted MCP, in-engine skill root, or plain SKILL.md folders.

**Category:** Unreal Engine Skills - C++, Blueprints, editor Python, rendering, lighting, packaging and UE 5.9 AI toolsets.

**Quality Tier:** 🟡 Yellow - every sampled skill is all-Pass across the three scanners, and the repository ships no license file.

An Unreal Engine knowledge library written for an autonomous agent rather than a human clicking through the editor. The audience is stated up front: an agent that writes and edits Unreal C++, works with Blueprints and assets, and has the engine source on disk to cross-reference exact APIs. Skills carry real class names, API signatures, patterns and gotchas with references into the 5.9 source, and a citation checker validates that every cited path exists. Third-party tool setup is deliberately excluded; the library answers what is correct in Unreal, not which plugin to operate.

The delivery is the most engineered part of the set. Skills install three ways: a hosted MCP server with `search`, `load` and `categories`; in-engine for UE 5.9 through `ToolsetRegistry.AgentSkillToolset`, where `scripts/install-engine-skills.mjs` rewrites each frontmatter to a one-line form the engine reader accepts; or as plain `SKILL.md` folders for any host. The repository also ships golden-task evals that measure whether a skill actually improves output, which is rare in this ecosystem.

## Installation

```bash
# In-engine root for UE 5.9 (agent skills served by the editor MCP server)
node scripts/install-engine-skills.mjs --out "<Project>/Skills/UnrealEngineSkills"

# Validate without writing, or install a subset
node scripts/install-engine-skills.mjs --check
node scripts/install-engine-skills.mjs --out "<Project>/Skills/UnrealEngineSkills" --only ue-cpp-fundamentals,ue-materials-and-shaders

# Any other agent: copy the skill folders directly
cp -r skills/*/* ~/.claude/skills/
```

The README recommends giving the agent the library in at least one of the three ways and telling it when to use it; it includes a paste-in paragraph for `AGENTS.md` or `CLAUDE.md` and an MCP instructions line for `Config/DefaultGame.ini`. Re-run the installer after pulling the repository, and replace earlier copies rather than keeping both versions, because skill ids gained a `ue-` prefix.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ue-editor-scripting-and-python | 78 | Editor Python through the unreal module: API names, return shapes and error messages. |
| ue-lighting-and-lumen | 76 | Lighting setup and Lumen behaviour, from exposure to indirect lighting setup. |
| ue-landscape-and-foliage | 68 | Landscape creation, layer blending and foliage placement at scale. |
| ue-profiling-and-optimization | 67 | Profiling tools and the optimization levers that actually move frame time. |
| ue-materials-and-shaders | 66 | Material and shader authoring, including the node and parameter rules that matter to an agent. |
| ue-importing-content | 66 | Content import settings and the failure modes around meshes and textures. |
| ue-control-rig-and-ik | 66 | Control rig authoring and inverse kinematics setup. |
| ue-meshes-static-and-skeletal | 61 | Static and skeletal mesh concepts, sockets and asset conventions. |
| ue-nanite-and-rendering | 60 | Nanite constraints and rendering configuration. |
| ue-automation-and-testing | 59 | Automation, test harnesses and scripted verification inside the engine. |
| ue-packaging-and-deployment | 58 | Cook and packaging configuration, including platform-specific pitfalls. |
| ue-game-thread-performance | 58 | Game-thread budget work: where frame time goes and which fixes actually recover it. |

The remaining 84 indexed listings range from 17 to 57 installs.

## Why This Matters for Hermes Agents

Unreal is hostile to model memory: the API surface is enormous, class names differ from adjacent engine patterns, and a plausible-looking guess compiles or fails in ways that cost hours. A library that cites the engine source is the right shape for an agent, because it can be re-verified rather than trusted. The three install paths also match how agent work actually happens in UE 5.9 - editor Python served through the editor s own MCP server is different from a chat client reading SKILL.md folders, and the installer handles the frontmatter rewrite the engine reader demands. The evals are the part worth copying into other skill libraries: most claim effectiveness, this one measures it.

## Usage

| You say | What happens |
|---|---|
| "Write editor Python to batch-rename these assets" | ue-editor-scripting-and-python applies the unreal module API with its return shapes. |
| "Why is my Lumen scene flickering?" | ue-lighting-and-lumen diagnoses the lighting path against known causes. |
| "Set up a material that reacts to distance" | ue-materials-and-shaders gives the node structure and parameter rules. |
| "Package this project for Windows" | ue-packaging-and-deployment walks the cook and packaging configuration. |
| "Profile this level and tell me where time goes" | ue-profiling-and-optimization applies the engine profiling tools and levers. |
| "Create a control rig with IK for this character" | ue-control-rig-and-ik builds the rig and the IK setup. |

## Verification

```bash
# Confirm a skill landed in the project skill root
ls "<Project>/Skills/UnrealEngineSkills/ue-materials-and-shaders/SKILL.md"
# Read the C++ fundamentals contract
curl -s https://raw.githubusercontent.com/kevinpbuckley/unreal-engine-skills/master/skills/ue-cpp-fundamentals/SKILL.md | head -n 15
# Validate sources against the engine install
node scripts/install-engine-skills.mjs --check
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ue-editor-scripting-and-python | Pass | Pass | Pass |
| ue-lighting-and-lumen | Pass | Pass | Pass |
| ue-landscape-and-foliage | Pass | Pass | Pass |
| ue-profiling-and-optimization | Pass | Pass | Pass |
| ue-materials-and-shaders | Pass | Pass | Pass |
| ue-importing-content | Pass | Pass | Pass |
| ue-control-rig-and-ik | Pass | Pass | Pass |
| ue-meshes-static-and-skeletal | Pass | Pass | Pass |
| ue-nanite-and-rendering | Pass | Pass | Pass |
| ue-automation-and-testing | Pass | Pass | Pass |
| ue-packaging-and-deployment | Pass | Pass | Pass |
| ue-game-thread-performance | Pass | Pass | Pass |
| ue-niagara-vfx | Pass | Pass | Pass |
| ue-debugging-techniques | Pass | Pass | Pass |
| ue-gameplay-architecture-planning | Pass | Pass | Pass |
| ue-memory-and-gc | Pass | Pass | Pass |
| ue-animation-system | Pass | Pass | Pass |
| ue-navigating-engine-source | Pass | Pass | Pass |
| ue-levels-and-world-partition | Pass | Pass | Pass |
| ue-asset-management | Pass | Pass | Pass |

Of the 60 sampled cells, 60 are Pass, 0 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 4,164 combined installs across 96 indexed listings; 125 GitHub stars; None; last pushed 2026-11-29. Counts drift over time.
- No LICENSE file: GitHub reports none, so confirm terms with the author before redistribution.
- Skills target UE 5.9 and the library moved from 5.8 in November 2026; older prose was not re-reviewed line by line for behaviour changes.
- The 96 indexed listings still carry pre-rename entries (cpp-fundamentals, levels-and-world-partition) beside the ue- prefixed ids, and the top row carries only 78 installs, so the total is spread thin.
- An engine source install is required for the citation cross-references; without it the agent can read skills but cannot verify APIs.
- Epic s own toolset skills and third-party plugin skills are separate; the README tells the agent to use all of them, not this library alone.

## Related

- [Unreal Engine Skills - Game Dev Suite for Agents](/hermes/skills/catalog/unreal-engine-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the in-engine install for UE 5.9 work: the engine serves skills through AgentSkillToolset, which is what the editor agents read.
- Paste the README s AGENTS.md paragraph into the project so the agent searches the library before guessing an API.
- Re-run the installer after pulling and delete the previous copy; ids changed when the ue- prefix was added.
- Install a subset with --only when context is tight; the full library is large.
- Keep the engine source on disk: the skills cite specific paths and the agent can verify them only if the source is present.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

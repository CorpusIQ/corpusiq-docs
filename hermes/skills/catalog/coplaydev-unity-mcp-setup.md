---
title: "Unity MCP - Editor Bridge and Orchestrator Setup"
description: "coplaydev/unity-mcp: 0.8K combined installs across 3 listings; MCP bridge between AI assistants and Unity with orchestrator skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/coplaydev-unity-mcp-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "unity", "mcp", "game development"]
---

# Unity MCP - Setup Guide

**Source:** [coplaydev/unity-mcp](https://www.skills.sh/coplaydev/unity-mcp) via skills.sh - 0.8K combined installs across 3 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 16,732 stars, MIT license, `beta` branch (default), last pushed 2026-12-15, skills under `.claude/skills/<name>/SKILL.md` with the Unity package under `MCPForUnity/`.
**Category:** Unity game development MCP bridge
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 8 Pass, 1 Warn, 0 Fail.

`coplaydev/unity-mcp` (MCP for Unity) bridges AI assistants to the Unity Editor over the Model Context Protocol, exposing roughly 50 tool entrypoints for managing assets, controlling scenes, editing scripts, running tests and automating game-dev workflows. It works with any MCP client.

The skills.sh listings are `unity-mcp-orchestrator` (the operator guide), `mcp-source` (package source switching) and `blender-to-unity` (Blender handoff). The `unity-mcp-orchestrator` listing maps to the tree directory `unity-mcp-skill/SKILL.md`, whose frontmatter name is `unity-mcp-orchestrator`.

## Installation

Install the package through Unity Package Manager by adding from a git URL:

`https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main` (pin `#v10.0.0` for that release, or `openupm add com.coplaydev.unity-mcp`)

Then run Window > MCP for Unity > Configure All Detected Clients and start prompting. Requirements are Unity 2021.3 LTS through 6.x and Python 3.10+ via `uv`.

The README carries no `npx skills` command; the skills.sh listing command is `npx skills add coplaydev/unity-mcp` (from the listing, not the README).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unity-mcp-orchestrator | 576 | Orchestrating the Unity Editor via MCP tools and resources: creating or modifying GameObjects, editing scripts, managing scenes, running tests and editor automation, with tool schemas and a resource-first workflow. |
| mcp-source | 117 | Switching the MCP for Unity package source in connected projects via `/mcp-source [main|beta|branch|local]`. |
| blender-to-unity | 111 | Handing off a model from Blender (via BlenderMCP) into Unity (via MCP for Unity), importing through import_model_file and placing it in the open scene. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Game development is editor-heavy: most of the work lives inside the Unity Editor, which has historically been hard for an external agent to reach. MCP for Unity removes that barrier, giving an agent direct tools for scenes, GameObjects, scripts, tests, profiling and builds.

The orchestrator skill is the important layer on top. It encodes a resource-first workflow: read editor state and scene resources before calling tools, verify results with the console or a screenshot, and treat tool templates as placeholders to adapt per project. That discipline is what keeps an agent from issuing blind edits into a live editor.

The bridge is MIT licensed and among the most-starred MCP servers on GitHub (16,732 stars), with a beta branch that is the default and contributions branching off `beta`.

## Usage

| You say | What happens |
|---|---|
| "Create a cube at the origin and add a Rigidbody" | The bridge creates the GameObject in the open scene in seconds. |
| "Add a UI button to this scene" | The agent uses the UI and GameObject tools to build and place the element. |
| "Run the tests in this project" | The run_tests tool executes the project's test suite from the editor. |
| "Check the console for errors after that change" | read_console returns the editor console output. |
| "/mcp-source beta" | mcp-source swaps the package source to the beta branch in connected projects. |
| "Bring this Blender model into my scene" | blender-to-unity exports from Blender and imports through import_model_file, placed in the open scene. |

## Verification

Probe the skills before installing. All three SKILL.md files return 200 on the `beta` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/CoplayDev/unity-mcp/beta/.claude/skills/unity-mcp-skill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/CoplayDev/unity-mcp/beta/.claude/skills/mcp-source/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/CoplayDev/unity-mcp/beta/.claude/skills/blender-to-unity/SKILL.md | head -12
```

The default branch is `beta`, not `main`; use `beta` in every raw URL. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unity-mcp-orchestrator | Pass | Pass | Warn |
| mcp-source | Pass | Pass | Pass |
| blender-to-unity | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings. unity-mcp-orchestrator carries one Snyk Warn while mcp-source and blender-to-unity are all Pass; review the security page on skills.sh for the specific Warn finding before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 804 combined installs across 3 indexed listings; 16,732 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The default branch is `beta`, not `main`; use `beta` in every raw URL and when opening contributions.
- The README carries no `npx skills` install command; the skills.sh listing command is `npx skills add coplaydev/unity-mcp` (from the listing).
- The `unity-mcp-orchestrator` listing maps to the tree directory `unity-mcp-skill`, which differs from its listing name; keep the frontmatter name in mind when referencing files.
- Requires Unity 2021.3 LTS through 6.x and Python 3.10+ via `uv`; older editors are not supported.

## Related

- [Unity Claude Skills - Game Development Setup](/hermes/skills/catalog/nice-wolf-studio-unity-claude-skills-setup)
- [Unity Agent Plugin - Official Game Dev Skills Setup](/hermes/skills/catalog/unity-technologies-unity-agent-plugin-setup)
- [Unity AI Skills - Official 29-Skill Game Dev Suite](/hermes/skills/catalog/unity-ai-skills-setup)
- [Blender Agent Studio - Blender 3D Workflow Setup](/hermes/skills/catalog/ifbars-blender-agent-studio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install via Package Manager and pin the release tag (`#v10.0.0`) for a stable, reproducible setup.
- Run "Configure All Detected Clients" after install so your MCP client picks up the bridge.
- Follow the orchestrator's resource-first workflow: read editor state and scene resources before calling tools.
- Remember the default branch is `beta` when fetching raw files or opening pull requests.
- blender-to-unity needs both BlenderMCP and MCP for Unity connected before the handoff works.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

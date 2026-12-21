---
title: "Unreal Engine Skills - MCP Editor Control Setup"
description: "epicgames/unreal-engine-skills-for-claude-code-plugin: 0.8K combined installs across 3 listings; drive Unreal Editor from Claude Code via MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/epicgames-unreal-engine-skills-for-claude-code-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "unreal engine", "game development", "mcp", "claude code"]
---

# Unreal Engine Skills - Setup Guide

**Source:** [epicgames/unreal-engine-skills-for-claude-code-plugin](https://www.skills.sh/epicgames/unreal-engine-skills-for-claude-code-plugin) via skills.sh - 0.8K combined installs across 3 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 2,200 stars, MIT license, `main` branch, last pushed 2026-10-27, skills under `skills/<name>/SKILL.md` (12 files).
**Category:** Game development / Unreal Engine
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

This is Epic Games' official Claude Code plugin for controlling Unreal Editor directly from an agent via MCP. It exposes hundreds of tools across 30+ toolsets through Unreal's ToolsetRegistry: actors, blueprints, materials, Niagara, Control Rigs, Sequencer, State Trees, widgets, Gameplay Ability System, automation testing and more.

Three skills accompany the plugin: unreal-mcp drives the editor over a live MCP connection, unreal-skill authors Agent Skills registered with the server, and create-toolset authors static AI-callable functions. A SessionStart hook injects a note identifying the repo as an Unreal project so Claude defaults to Unreal conventions.

## Installation

The plugin ships in Anthropic's official Claude Code plugin marketplace. In Claude Code:

```
/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official
```

If the official marketplace is not present, add it first:

```
/plugin marketplace add anthropics/claude-plugins-official
```

For a team, commit this to `.claude/settings.json` so anyone who trusts the project is prompted to install it:

```json
{
  "enabledPlugins": {
    "unreal-engine-skills-for-claude-code@claude-plugins-official": true
  }
}
```

Prerequisites: Unreal Editor with the ModelContextProtocol and AllToolsets plugins enabled, the editor running with the MCP server started, and a bash shell on PATH for the SessionStart hook.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unreal-mcp | 367 | Drive Unreal Editor via a live MCP connection: transform actors, edit Blueprints, recompile C++, modify assets. |
| unreal-skill | 219 | Create, edit and review Unreal Engine Agent Skills registered with the unreal-mcp server. |
| create-toolset | 172 | Author or extend an Unreal toolset: static AI-callable functions registered with ToolsetRegistry. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Editing a game project is stateful work: the editor holds thousands of live UObject references, and a wrong move is hard to undo. This plugin gives an agent that same surface, which is powerful and risky in equal measure.

The three skills split the work cleanly: unreal-mcp for acting inside the project, unreal-skill for defining what an in-editor agent can do, and create-toolset for exposing new capabilities. That separation is the pattern worth copying: one skill to use, one to author, one to extend.

The README's security stance is unusually blunt for a plugin: localhost is not a trust boundary, and one tool executes arbitrary Python inside the editor. Builders wiring agents into game tooling should read that section before enabling anything.

## Usage

| You say | What happens |
|---|---|
| "List all actors in the current level" | Queries the live editor through unreal-mcp and returns the actors. |
| "Create a Blueprint for this door" | Spawns and configures the Blueprint through the MCP connection. |
| "Add a skill for this level-design workflow" | Uses unreal-skill to author and register a new Agent Skill. |
| "Expose this function so the agent can call it" | Uses create-toolset to register a static method with ToolsetRegistry. |
| "Recompile after my C++ change" | Triggers Live Coding recompile through the MCP server. |
| "Move this actor next to the PlayerStart" | Transforms the actor in the level through the live connection. |

## Verification

Confirm the unreal-mcp skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/epicgames/unreal-engine-skills-for-claude-code-plugin/main/skills/unreal-mcp/SKILL.md | head -12
```

After installing, launch Unreal Editor and run `ModelContextProtocol.StartServer` in the console, then check the Output Log for MCP startup messages. In Claude Code, `/mcp` should list `unreal-mcp`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unreal-mcp | Pass | Pass | Pass |
| unreal-skill | Pass | Pass | Pass |
| create-toolset | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings, all clean: 9 Pass across the three scanners with no Warn or Fail. The clean verdicts do not remove the runtime risk: the plugin gives an agent live access to the editor, and the README warns that localhost is not a trust boundary and one tool runs arbitrary Python in-process.

## Limitations

- Snapshot data, verified 2026-12-20: 758 combined installs across 3 indexed listings; 2,200 GitHub stars; MIT license; last pushed 2026-10-27. Counts drift over time.
- The plugin needs a running Unreal Editor with ModelContextProtocol and AllToolsets enabled; without the editor running, no tool executes.
- The MCP server binds to localhost:8000, but any process running as the same user can connect, so do not run it on shared machines.
- ProgrammaticToolset.execute_tool_script executes arbitrary Python inside the editor; treat every invocation as a privileged operation.
- Running Claude Code with --dangerously-skip-permissions while this plugin is loaded removes the per-tool approval gate entirely.

## Related

- [AdsPower Browser - Skill, MCP and CLI Setup](/hermes/skills/catalog/adspower-adspower-browser-setup)
- [Anatomy Skill - Isometric SVG Explainer Setup](/hermes/skills/catalog/anatomy-skill-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Enable `bAutoStartServer` through `skills/unreal-mcp/references/setup.md` so the MCP server starts with the editor.
- Commit or shelve before a long MCP-driven session; MCP tools mutate tracked assets in a single call.
- Leave tool search on: the server exposes list_toolsets, describe_toolset and call_tool so the agent discovers toolsets on demand and the prompt cache stays warm.
- Use the proxy only when you need the client connection to survive an editor restart; a cached catalog does not prove live calls succeed.
- On Windows, run Claude Code under Git Bash or WSL so the SessionStart hook's bash dependency is met.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

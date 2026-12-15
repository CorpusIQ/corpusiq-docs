---
title: "Blender Agent Studio - Blender 3D Workflow Setup"
description: "ifbars/blender-agent-studio: 1.6K combined installs across 13 listings; Blender AI plugin skills that return editable .blend files and renders."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ifbars-blender-agent-studio-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "blender", "3d", "mcp"]
---

# Blender Agent Studio - Setup Guide

**Source:** [ifbars/blender-agent-studio](https://www.skills.sh/ifbars/blender-agent-studio) via skills.sh - 1.6K combined installs across 13 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 146 stars, MIT license, `main` branch, last pushed 2026-12-13, a plugin with a root router SKILL.md and twelve specialist skills under `plugins/blender-agent-studio/skills/`.
**Category:** Blender 3D / agent-driven content generation
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 24 Pass, 14 Warn, 1 Fail.

`ifbars/blender-agent-studio` is a free, open-source Blender AI plugin: describe a model, scene or animation to Codex or Claude Code and get back an editable `.blend` file, the Python that built it, and renders the agent has checked. It runs your local Blender and needs no extra service or API key.

The plugin routes a request through a root SKILL.md into twelve specialist workflows (modeling, character, animation, rendering, procedural, simulation, signage, asset validation, art direction, iterative refinement, MCP integration and benchmarking), backed by a local MCP server for inspection, rendering and asset downloads.

## Installation

You need Claude Code or Codex, Blender 5.2 LTS (the tested version) and Bun 1.3.5 or newer:

```bash
# Claude Code
claude plugin marketplace add ifBars/blender-agent-studio
claude plugin install blender-agent-studio@blender-agent-studio

# Codex
codex plugin marketplace add ifBars/blender-agent-studio
codex plugin add blender-agent-studio@blender-agent-studio
```

Then check the setup by starting a session and asking "Check my Blender Agent Studio setup." The agent runs `blender_check_setup`, which finds Blender, saves and reopens a tiny scene, and renders a small preview. The same check runs without an agent via `bun run doctor` from the plugin directory. If Blender is not found automatically, point at it with the `BLENDER_EXECUTABLE` environment variable (set it to the executable itself, not its folder).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blender-agent-studio | 211 | Route a Blender creation request to the right specialist workflow and return an editable .blend, the Python that built it, and checked renders. |
| blender-character-workflow | 146 | Create, repair, rig, skin, animate and export characters, creatures, avatars and facial rigs with deformation and runtime validation. |
| blender-asset-validation | 140 | Inspect and validate .blend, .glb, .gltf, .fbx or .obj assets: topology and export review, triangle/material/hierarchy metrics, multiview renders and fresh-import verification. |
| blender-modeling-workflow | 137 | Build or substantially refine reproducible Blender models through Python and the Blender CLI, up to game-ready GLB assets. |
| blender-animation-workflow | 131 | Author, diagnose and refine animation for humanoid locomotion, grounded turns, interaction IK, mechanical assemblies and game-ready actions. |
| blender-iterative-refinement | 119 | Critique and refine props, assemblies and scenes against accepted references with evidence-backed source repairs. |
| blender-rendering-workflow | 118 | Build, diagnose and deliver still, turntable, sequence and animation renders with reproducible lighting, camera, compositing and output settings. |
| blender-procedural-workflow | 110 | Create reproducible Geometry Nodes, modifiers, instancing systems and procedural environments. |
| blender-mcp-integration | 108 | Choose, configure and troubleshoot Blender MCP integrations for live scene control or deterministic asset evaluation. |
| blender-art-direction-intake | 107 | Clarify a Blender creation request and optionally generate a concept or mockup image before modeling. |
| blender-simulation-workflow | 104 | Create, diagnose, bake and validate deterministic Blender physics simulations (fluid, smoke, fire, rigid bodies, cloth, soft bodies, particles, hair). |
| blender-agent-benchmark | 97 | Benchmark Blender modeling agents, skills, prompts, scripts or MCP tools with paired isolated runs. |
| blender-signage-workflow | 28 | Create readable signs, labels, placards, graphic panels and static display faces with distance-readability review. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Blender is powerful but punishing: a modeling request can succeed geometrically yet fail export, look wrong, or leave no reusable source. This plugin gives an agent structured specialist workflows plus a local MCP server, so it works through checked steps instead of ad hoc Python-in-Blender.

The .blend-plus-Python-source contract is the differentiator: every result is editable and rebuildable, so follow-up edits do not start from scratch. The evidence-backed checks (fresh-import verification, multiview renders, topology review) close the loop between generating a mesh and confirming it actually works.

For builders, the plugin is a worked example of routing: one root skill reads the request and hands off to the smallest set of specialist workflows, each bundling its own references and scripts.

## Usage

| You say | What happens |
|---|---|
| "Build a walnut desk lamp and render it from two angles" | The router picks modeling and rendering workflows; you get a .blend, the Python source and renders. |
| "Inspect this .blend and fix the worst problem" | blender-asset-validation checks geometry and exports, then blender-iterative-refinement repairs it. |
| "Rig and animate this character" | blender-character-workflow and blender-animation-workflow author the rig, motion and export. |
| "Make a procedural terrain with Geometry Nodes" | blender-procedural-workflow builds the Geometry Nodes setup. |
| "Run a fluid simulation" | blender-simulation-workflow creates, bakes and validates the simulation. |
| "Connect my agent to a live Blender session" | blender-mcp-integration chooses and configures the MCP integration. |

## Verification

Probe the skills before installing. The modeling skill, the router SKILL.md and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/ifbars/blender-agent-studio/main/plugins/blender-agent-studio/skills/blender-modeling-workflow/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ifbars/blender-agent-studio/main/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/ifbars/blender-agent-studio/main/README.md | head -20
```

Skills live under `plugins/blender-agent-studio/skills/<name>/SKILL.md`; the router SKILL.md sits at the repo root. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blender-agent-studio | Pass | Warn | Warn |
| blender-character-workflow | Pass | Pass | Warn |
| blender-asset-validation | Pass | Pass | Fail |
| blender-modeling-workflow | Pass | Pass | Warn |
| blender-animation-workflow | Pass | Pass | Warn |
| blender-iterative-refinement | Pass | Pass | Warn |
| blender-rendering-workflow | Pass | Pass | Warn |
| blender-procedural-workflow | Pass | Pass | Warn |
| blender-mcp-integration | Pass | Pass | Warn |
| blender-art-direction-intake | Pass | Pass | Warn |
| blender-simulation-workflow | Pass | Pass | Warn |
| blender-agent-benchmark | Pass | Warn | Warn |
| blender-signage-workflow | Pass | Pass | Warn |

The sample covers 13 of 13 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,556 combined installs across 13 indexed listings; 146 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Requires Blender 5.2 LTS and Bun 1.3.5 or newer; the setup check and renders need a working local Blender.
- blender-asset-validation carries a Snyk Fail, and most other skills carry Socket or Snyk Warns, so review the security pages before production use.
- The benchmark gallery shows selected results, not averages; five pairs cannot give a reliable success rate for arbitrary prompts.
- The optional scene-understanding tools need a compiled Rust runtime; the rest of the plugin does not.
- Headless Linux machines may lack the OpenGL the studio inspection views need (the doctor check reports this as an EEVEE warning).

## Related

- [Blender Product Skills - 3D and Camera Workflow Setup](/hermes/skills/catalog/blender-product-skills-setup)
- [Blender Skills - MCP Production Pipeline](/hermes/skills/catalog/blender-skills-setup)
- [vladmdgolam Agent Skills - Blender and Cinema 4D Setup](/hermes/skills/catalog/vladmdgolam-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the setup check first: ask "Check my Blender Agent Studio setup" or run `bun run doctor` from the plugin directory.
- Ask for a GLB export plus an import check when producing game assets.
- Keep the Python source and .blend together so later edits rebuild instead of restarting.
- Set `BLENDER_EXECUTABLE` to the executable (not its folder) if discovery picks the wrong Blender.
- For a second review, ask the agent to check the result from multiple views.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

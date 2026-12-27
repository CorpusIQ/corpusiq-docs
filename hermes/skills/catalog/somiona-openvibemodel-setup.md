---
title: "OpenVibeModel - Blender Character Modeling Skills Setup"
description: "somiona/openvibemodel: 1.9K combined installs across 25 listings; quad-mesh character modeling skills for AI coding agents working in Blender."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/somiona-openvibemodel-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "blender", "3d modeling", "character design"]
---

# OpenVibeModel - Setup Guide

**Source:** [somiona/openvibemodel](https://www.skills.sh/somiona/openvibemodel) via skills.sh - 1.9K combined installs across 25 indexed listings; first seen Dec 26, 2026 (evening sweep)

**GitHub:** 197 stars, MIT license, `main` branch, last pushed 2026-12-23, 19 workflow skill directories under `skills/` (`skills/ovm-*/SKILL.md` with `references/` and `scripts/`), 215 files.

**Category:** 3D character modeling in Blender (quad-mesh character and creature workflows for AI coding agents)

**Quality Tier:** 🟠 Orange. 20 of 25 sampled skills, 3 scanners each: 49 Pass, 8 Warn, 3 Fail.

Somiona/OpenVibeModel packages quad-mesh character modeling as 19 orthogonal workflow skills that a coding agent composes per intent inside a live foreground Blender canvas. It is built for Claude Code, Codex, Cursor, Antigravity and Astra, driven through Blender MCP plus native bpy and bmesh so every edit stays undoable. The pipeline splits into scouting and reference sheets, an ovm-core controller, modeling disciplines (head, body, hard surface, lookdev, rigging, fabrication), and a dual-track review loop.

The README counts 19 workflow skills while skills.sh indexes 25 listings; six indexed names (ovm-rig-deform, ovm-review, ovm-native, ovm-native-mesh, ovm-imgen-nano-banana, ovm-imgen-gpt-image) have no matching directory in the current tree. Core work runs fully offline on local Blender; image generation and style scouting are optional and network-bound.

## Installation

Install all 19 workflow skills in one command, with Blender 5.1+ installed locally:

```bash
npx skills add Somiona/OpenVibeModel
```

On Windows PowerShell 5.1 the default execution policy blocks npx.ps1, so use:

```bash
npx.cmd skills add Somiona/OpenVibeModel
```

To install only the review skills, add them by name. Or clone the repo and point your agent at it, or export the 19 skill directories with the bundled script (pure Python 3.9+ standard library):

```bash
npx skills add Somiona/OpenVibeModel --skill ovm-review-aesthetic --skill ovm-review-tech
git clone https://github.com/Somiona/OpenVibeModel.git
python3 tools/export.py dist/
```

The README recommends configuring two Blender MCP servers (the official Blender Lab MCP on port 9876 and the community `uvx mcp-for-blender` on port 9877) before modeling; details live in `skills/ovm-core/references/environment-and-mcp.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ovm-head-face | 124 | Head, face, eyes, ears, muzzle and hair modeling across stylized, realistic, anime and furry styles. |
| ovm-body-wardrobe | 124 | Body, limbs, hands, paws, tails and layered clothing for characters and creatures. |
| ovm-teach | 113 | Mentor mode: safe practice copies, missions and grading for learning manual modeling. |
| ovm-refsheet | 103 | Cold-start discovery, spec sheets and orthographic turnaround reference packs from vague ideas or one image. |
| ovm-board | 103 | Local incremental visual board for assets, overlays, annotations and card editing. |
| ovm-lookdev | 90 | Materials, shading, UV, lighting and NPR or PBR rendering across Blender. |
| ovm-review-aesthetic | 89 | Aesthetic review loop: multi-angle shots and independent critique until the look converges. |
| ovm-review-tech | 88 | Quantitative technical audit of topology, rigs, weights and print-ready meshes. |
| ovm-poly-topology | 88 | Native quad edge-flow modeling, retopology and control cages with BMesh. |
| ovm-rig-perform | 86 | Joint topology, bones, weights, PSD corrective keys and mechanical constraints. |
| ovm-core | 84 | Master controller: environment setup, dual Blender MCP, cross-skill routing. |
| ovm-blockout-sculpt | 84 | Early blocking, voxel/SDF massing and sculpting with a retopology handoff. |
| ovm-blockbench | 84 | Blockbench, YSM and Minecraft Bedrock model binding, only on explicit request. |
| ovm-hardsurface | 83 | Hard-surface modeling, curved armor, mechanical props and isolated Python CAD. |
| ovm-fabricate | 83 | 3D printing prep and 3D-to-2D sewing patterning for physical deliverables. |
| ovm-visual-research | 82 | Style scouting, ecosystem scanning and graded visual research archives. |
| ovm-live2d | 82 | Live2D part splitting, mesh and parameter rigging with VTS checks. |
| ovm-imgen | 82 | Image generation and editing prompts routed to GPT-Image-2.6 and Nano Banana 3. |
| ovm-contribute | 82 | Upstream contribution: sanitize lessons into issues and pull requests with permission. |

The remaining 6 indexed listings range from 18 to 33 installs.

## Why This Matters for Hermes Agents

One-click 3D generators produce dense triangle soup that is painful to edit, while a real production model needs clean quad topology, undoable steps and a review gate. OpenVibeModel gives a Hermes agent those as small, task-scoped skills it can load on intent, so it models in the user's foreground Blender file with bpy and bmesh instead of shelling out to a black box.

The dual-track review loop is the standout: ovm-review-tech runs domain scripts (check_quad_mesh.py, pose_audit.py and friends) against the mesh, while ovm-review-aesthetic shoots the model from multiple angles and critiques it independently, so the agent converges instead of declaring success because a script printed no errors. For builders, the payoff is a pipeline whose output is actually editable and re-checkable, not a render that looks fine until you try to change it.

## Usage

| You say | What happens |
|---|---|
| "Build a head from this reference, keep the back as editable assumptions" | Loads ovm-core plus ovm-head-face and models a clean quad head in the foreground Blender file. |
| "Turn this character.blend into an anime style with animal ears" | Loads ovm-visual-research to find style references, then iterates in Blender. |
| "Fix just the ear seam and rear profile, leave the eyes alone" | Loads ovm-head-face and edits only the named regions, pushing an undo step per change. |
| "Run both reviews on model.blend" | Loads ovm-review-aesthetic and ovm-review-tech and returns a multi-angle visual critique plus a topology and weight audit. |
| "Prep this head for 3D printing" | Loads ovm-fabricate and produces print-ready shells or 2D sewing patterns. |
| "Teach me to model instead of doing it for me" | Loads ovm-teach, copies the project into a safe practice area and runs a short guided exercise. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Somiona/OpenVibeModel/main/skills/ovm-core/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Somiona/OpenVibeModel/main/skills/ovm-head-face/SKILL.md | head -8
```

After installing, check the skill directories are present and read the ovm-core SKILL.md frontmatter for the controller entry point.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ovm-head-face | Pass | Pass | Pass |
| ovm-body-wardrobe | Pass | Pass | Pass |
| ovm-teach | Pass | Pass | Warn |
| ovm-refsheet | Pass | Pass | Warn |
| ovm-board | Pass | Pass | Pass |
| ovm-lookdev | Pass | Pass | Pass |
| ovm-review-aesthetic | Pass | Pass | Warn |
| ovm-review-tech | Pass | Pass | Warn |
| ovm-poly-topology | Pass | Pass | Pass |
| ovm-rig-perform | Pass | Pass | Fail |
| ovm-core | Pass | Pass | Fail |
| ovm-blockout-sculpt | Pass | Pass | Pass |
| ovm-blockbench | Fail | Pass | Warn |
| ovm-hardsurface | Pass | Pass | Pass |
| ovm-fabricate | Pass | Pass | Pass |
| ovm-visual-research | Pass | Pass | Warn |
| ovm-live2d | Pass | Pass | Pass |
| ovm-imgen | Pass | Pass | Warn |
| ovm-contribute | Pass | Pass | Pass |
| ovm-rig-deform | Pass | Pass | Warn |

The sample covers 20 of 25 indexed listings, with 49 Pass, 8 Warn and 3 Fail across the three scanners. The three Fail cells land on ovm-rig-perform and ovm-core (Snyk) and ovm-blockbench (Gen Agent Trust Hub). The other 5 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 1,921 combined installs across 25 indexed listings; 197 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The README counts 19 workflow skills while skills.sh indexes 25 listings; six indexed names have no matching directory in the current tree.
- Modeling runs on the user's foreground Blender file; the agent treats it as the single live workspace rather than checking out copies.
- Deep coverage is strongest for the biped feline test character (Snow); other species, CAD and companion pipelines are less battle-tested.
- Image generation and style scouting are the only network-dependent parts; the repo ships no model inference service.

## Related

- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [CC Blender Skill - 3D Production for Agents](/hermes/skills/catalog/cc-blender-skill-setup)
- [Blender Skills - MCP Production Pipeline](/hermes/skills/catalog/blender-skills-setup)
- [Blender Agent Studio - Blender 3D Workflow Setup](/hermes/skills/catalog/ifbars-blender-agent-studio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the Setup Chore first: register the project structure, check `blender --version` and configure both Blender MCP servers before touching the model.
- Treat `is_dirty == True` as the user's latest state, not an excuse to save copies elsewhere.
- Let ovm-review-tech prove topology while ovm-review-aesthetic judges look; a clean script run is not a finished model.
- Keep the review loop running until it converges instead of stopping at the first fix.
- Only load ovm-blockbench when the user explicitly asks for Blockbench or Minecraft Bedrock, never for general Blender work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

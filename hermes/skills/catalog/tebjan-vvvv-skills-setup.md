---
title: "vvvv Skills - vvvv Gamma Development Setup"
description: "tebjan/vvvv-skills: 1.5K combined installs across 14 listings; skills to help AI agents master the vvvv gamma visual programming ecosystem."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tebjan-vvvv-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "vvvv", "dotnet", "visual programming", "shaders"]
---

# vvvv Skills - Setup Guide

**Source:** [tebjan/vvvv-skills](https://www.skills.sh/tebjan/vvvv-skills) via skills.sh - 1.5K combined installs across 14 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 35 stars, CC BY-SA 4.0 license (per README; the GitHub API reports NOASSERTION), `main` branch, last pushed 2026-12-17, one skill per `skills/<name>/SKILL.md` with supporting reference and template files, 89 files.
**Category:** Visual programming and .NET (vvvv gamma live programming: patches, C# nodes, SDSL shaders, node libraries)
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 40 Pass, 2 Warn, 0 Fail.

tebjan/vvvv-skills teaches coding agents the vvvv gamma ecosystem, a live programming environment for .NET where C# source files are compiled by vvvv itself through Roslyn and take effect without restarting. The 14 skills cover the fundamentals (data types, execution model, pins and pads), Spread collections, C# node classes, node libraries, editor extensions, channels, patching patterns, .NET integration, SDSL shaders, the .vl file format, startup, debugging, testing and troubleshooting.

The suite follows the open Agent Skills standard and works with Claude Code, Codex CLI, Cursor, Windsurf, GitHub Copilot and others. The fileformat skill ships a complete patch editor (a Python, CLI and MCP tool sharing one operation registry) so an agent can generate and edit .vl files programmatically with exact VL IDs and human-preserving layout.

## Installation

Install all 14 skills with the skills CLI:

```bash
npx skills add tebjan/vvvv-skills
```

Or clone and copy the skills directory into the agent's skills folder:

```bash
git clone https://github.com/tebjan/vvvv-skills /tmp/vvvv-skills
cp -r /tmp/vvvv-skills/skills/* ~/.claude/skills/
```

Each skill folder must sit one level deep in the skills directory so each SKILL.md loads correctly; a project-local `.claude/skills/` directory gives per-project scope. On Windows, use `xcopy /E /I` from `%TEMP%` into `%USERPROFILE%\.claude\skills\`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vvvv-spreads | 114 | Spread<T> and SpreadBuilder<T>: iteration, mapping, filtering and zipping. |
| vvvv-fundamentals | 114 | vvvv gamma core concepts, execution model, pins, pads and the node browser. |
| vvvv-node-libraries | 113 | C# node libraries: project setup, service registration and import attributes. |
| vvvv-editor-extensions | 113 | Editor extensions: command nodes, SkiaWindow types, docking and the Session API. |
| vvvv-channels | 113 | Public channels: IChannelHub, subscriptions and reactive data flow from C#. |
| vvvv-patching | 112 | Visual patching patterns: dataflow, regions, event handling and anti-patterns. |
| vvvv-dotnet | 112 | .NET integration: NuGet packages, project config and async patterns. |
| vvvv-shaders | 111 | SDSL shaders: TextureFX, shader mixins and compute shaders for Stride. |
| vvvv-troubleshooting | 110 | Diagnosing C# node, shader and runtime errors. |
| vvvv-custom-nodes | 109 | C# node classes: the ProcessNode lifecycle, pins and change detection. |
| vvvv-fileformat | 98 | Reading and editing the .vl XML format programmatically. |
| vvvv-startup | 88 | Launching vvvv from the CLI, arguments and filesystem paths. |
| vvvv-debugging | 87 | Debugger setup: VS Code launch configs and process attach. |
| vvvv-testing | 85 | Automated tests: VL.TestFramework with NUnit and CI integration. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

vvvv gamma is a niche but demanding target: it compiles C# live, has its own Spread collection type, a custom .vl XML document format and a Stride-based shader dialect (SDSL). A general .NET agent produces code that compiles but does not register nodes, does not respect the ProcessNode lifecycle, or edits .vl files in a way that destroys the visual layout. These skills encode exactly that domain knowledge.

The skills are deliberately narrow, one topic each, so an agent loads only what the current patch needs. That keeps context small while covering the whole surface, from writing a stateful node class to generating a valid .vl patch by hand.

For a Hermes agent working with vvvv, the payoff is the live loop: write a C# ProcessNode, vvvv hot-swaps it, and the user sees the result in real time. The fileformat skill and its bundled editor turn the .vl format from a black box into something an agent can safely read and edit.

## Usage

| You say | What happens |
|---|---|
| "How do I process a Spread with LINQ" | Loads vvvv-spreads and shows mapping, filtering and zipping on Spread<T>. |
| "Create a stateful counter node" | Loads vvvv-custom-nodes and writes a ProcessNode class with Create pins. |
| "Write a shader that blends two textures" | Loads vvvv-shaders and writes an SDSL shader mixin. |
| "Set up a new node library project" | Loads vvvv-node-libraries and scaffolds the library with service registration. |
| "Generate a .vl patch from code" | Loads vvvv-fileformat and edits the XML with the bundled patch editor. |
| "My node is not showing up in the browser" | Loads vvvv-troubleshooting or vvvv-dotnet and checks assembly import config. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tebjan/vvvv-skills/main/skills/vvvv-fundamentals/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/tebjan/vvvv-skills/main/skills/vvvv-fileformat/SKILL.md | head -8
```

After installing, confirm the skill folder is present under the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vvvv-spreads | Pass | Pass | Pass |
| vvvv-fundamentals | Pass | Pass | Pass |
| vvvv-node-libraries | Pass | Pass | Pass |
| vvvv-editor-extensions | Pass | Pass | Pass |
| vvvv-channels | Pass | Pass | Pass |
| vvvv-patching | Pass | Pass | Warn |
| vvvv-dotnet | Pass | Pass | Pass |
| vvvv-shaders | Pass | Pass | Pass |
| vvvv-troubleshooting | Pass | Pass | Pass |
| vvvv-custom-nodes | Pass | Pass | Warn |
| vvvv-fileformat | Pass | Pass | Pass |
| vvvv-startup | Pass | Pass | Pass |
| vvvv-debugging | Pass | Pass | Pass |
| vvvv-testing | Pass | Pass | Pass |

All 14 indexed listings were sampled, with 40 Pass and 2 Warn across the three scanners and no Fail. The only two Warn cells sit in the Snyk column, on vvvv-patching and vvvv-custom-nodes; every Gen Agent Trust Hub and Socket cell reads Pass. This is a clean security profile for a documentation-focused suite.

## Limitations

- Snapshot data, verified 2026-12-28: 1,479 combined installs across 14 indexed listings; 35 GitHub stars; CC BY-SA 4.0 (per README; GitHub API reports NOASSERTION); last pushed 2026-12-17. Counts drift over time.
- The GitHub API reports NOASSERTION for the license while the README and LICENSE state CC BY-SA 4.0; the skills themselves are shared under the same terms.
- The fileformat skill's bundled patch editor needs Python and `uv` to run; offline XML checks are not a substitute for live vvvv compilation.
- Skills assume a working vvvv gamma install and do not cover general C# or .NET fundamentals.
- The suite targets vvvv gamma specifically; other visual programming tools are out of scope.

## Related

- [Terma - Shadertoy, Bevy and Creative Coding Skills](/hermes/skills/catalog/bfollington-terma-setup)
- [p5js - Creative Coding & Generative Art Setup](/hermes/skills/catalog/p5js-setup)
- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup)
- [Animate - Procedural Animation in Code Setup](/hermes/skills/catalog/cth9191-animate-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load one skill per task; the topics are deliberately narrow so they compose.
- Ask for the result, not the skill name, and let the description decide which skill activates.
- Pair vvvv-custom-nodes with vvvv-node-libraries when a node class needs assembly import attributes.
- Use vvvv-fileformat for any programmatic .vl edit, not raw text replacement.
- For shader work, note that SDSL is a superset of HLSL, so the shader skill applies even when the request says HLSL.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

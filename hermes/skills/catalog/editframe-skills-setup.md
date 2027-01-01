---
title: "Editframe Skills - Programmatic Video Editing Suite Setup"
description: "editframe/skills: 2.9K combined installs across 42 listings; skills teaching coding agents to compose videos, build editors and use the Editframe API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/editframe-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "editframe", "programmatic video"]
---

# Editframe Skills - Setup Guide

**Source:** [editframe/skills](https://www.skills.sh/editframe/skills) via skills.sh - 2.9K combined installs across 42 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 19 stars, no LICENSE file, `main` branch, last pushed 2026-12-31, one skill per `editframe-*` folder at the repo root (`<skill>/SKILL.md` with references), 268 files.
**Category:** Programmatic video editing with Editframe (compose videos, build editors, integrate the Editframe API)
**Quality Tier:** 🟡 Yellow. 20 of 42 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

Editframe is a video editing platform, and this repository teaches a coding agent to compose videos, build editors and integrate the Editframe API. The README routes each task to one or more skills: creating a video, starting a project, building an editor, recording a screen, making a branded video, animating a composition, importing media, playing private video, processing recordings, rendering through the API and receiving webhooks.

The skills.sh index carries 42 listings, but the current tree holds only 12 `editframe-*` skill folders. Most indexed names are legacy listings from earlier layouts with no matching SKILL.md on the `main` branch, so the use descriptions below are name level. There is no LICENSE file in the repository.

## Installation

The README installs from the Editframe site through the skills CLI, pinned to version 1.12.1, with the skill names passed after the flags. For Codex:

```bash
npx skills@1.12.1 add https://editframe.com --project --agent codex --skill editframe-compose-video editframe-dev-server
```

For Claude Code, swap the agent:

```bash
npx skills@1.12.1 add https://editframe.com --project --agent claude-code --skill editframe-compose-video editframe-dev-server
```

Replace the names after `--skill` with the skills for another task from the README's task table. The README carries no plain `npx skills add editframe/skills` line; that command is the skills.sh listing form. After installing, review the installer's file list, then start a new agent session in the project and check both skills are available.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| editor-gui | 223 | Editor UI building for Editframe projects. |
| composition | 159 | Composing videos from layers, effects and timing. |
| editframe-create | 143 | Scaffold a new local Editframe HTML, React or Next.js video project, start its dev server and verify a visible edit. |
| editframe-api | 137 | Integrate the Editframe API for rendering and assets. |
| webhooks | 129 | Receive Editframe webhooks for render and pipeline events. |
| video-analysis | 93 | Analyze video inputs and content. |
| editframe-cli | 85 | Drive Editframe from the command line. |
| visual-thinking | 84 | Visual thinking and layout work. |
| css-animations | 82 | CSS animation guidance. |
| threejs-compositions | 81 | Three.js compositions and scenes. |
| diagnostic-logs | 79 | Diagnostic logging for renders and integrations. |
| elements-new-package | 76 | Working with editor elements and packages. |
| hero-demo | 74 | Hero demo building. |
| poly-pizza-api | 73 | Poly Pizza asset API for 3D assets. |
| ef-agent-panel | 73 | Agent panel UI for Editframe. |
| debug-production-renders | 73 | Debugging production renders. |

The remaining 26 indexed listings range from 3 to 72 installs.

## Why This Matters for Hermes Agents

Programmatic video is a natural fit for coding agents because the output is code (compositions, editor UI, API calls) that renders to a real, reviewable video, so an agent can iterate on something it can inspect. Editframe packages that work as task-scoped skills: create a project, compose the timeline, build the editor, and drive the API for rendering and webhooks. For builders the win is precision: the skills pin exact commands and workflows (dev server, preview verification, billable-request guards) instead of leaving an agent to guess the Editframe API surface. The suite is small and young (19 stars, no license file), so it is best treated as a working reference for Editframe integration rather than a hardened library. The churn between the index and the tree means anyone adopting it should install by task from the current README table rather than by the legacy listing names.

## Usage

| You say | What happens |
|---|---|
| "Start a new Editframe video project" | Loads editframe-create to scaffold the project and verify the preview. |
| "Compose a video from my clips" | Loads the composition workflow to build the timeline. |
| "Build me a custom editor UI" | Loads the editor-building skills to assemble the interface. |
| "Record my screen for the video" | Loads the screen recording workflow. |
| "Render this through the API" | Drives the Editframe render API for the final output. |
| "Receive webhooks when renders finish" | Wires the webhook skill for render events. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/editframe/skills/main/editframe-create/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/editframe/skills/main/editframe-compose-video/SKILL.md | head -8
```

After installing, check the skill folder is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| editor-gui | Pass | Pass | Pass |
| composition | Pass | Pass | Pass |
| editframe-create | Pass | Pass | Pass |
| editframe-api | Pass | Pass | Pass |
| webhooks | Pass | Pass | Warn |
| video-analysis | Pass | Pass | Pass |
| editframe-cli | Pass | Pass | Warn |
| visual-thinking | Pass | Pass | Pass |
| css-animations | Pass | Pass | Pass |
| threejs-compositions | Pass | Pass | Pass |
| diagnostic-logs | Pass | Pass | Pass |
| elements-new-package | Pass | Pass | Pass |
| hero-demo | Pass | Pass | Pass |
| poly-pizza-api | Pass | Pass | Warn |
| ef-agent-panel | Pass | Pass | Pass |
| debug-production-renders | Pass | Pass | Pass |
| vite-plugin | Pass | Pass | Pass |
| swiss-bauhaus-design | Pass | Pass | Pass |
| agentic-harness-design | Pass | Pass | Pass |
| agent-panel | Pass | Pass | Pass |

The sample covers 20 of 42 indexed listings, with 57 Pass, 3 Warn and 0 Fail across the three scanners. The three Warn cells are Snyk on webhooks, editframe-cli and poly-pizza-api. The other 22 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 2,945 combined installs across 42 indexed listings; 19 GitHub stars; no LICENSE file; last pushed 2026-12-31. Counts drift over time.
- The index outruns the tree: most of the 42 listings are legacy names with no matching folder in the current 12-folder tree, so many use descriptions above are name level.
- No LICENSE file is present; treat the code as unlicensed until the author clarifies terms.
- The README installs through the Editframe site with a pinned skills CLI version rather than a plain `npx skills add editframe/skills` listing command.

## Related

- [EditAtlas Skills - Video Editing for Agents Setup](/hermes/skills/catalog/editatlas-skills-setup)
- [Cut as Code - Agentic Video Editing Skills Setup](/hermes/skills/catalog/whitetowerai-cut-as-code-setup)
- [Claude Video Skills - Remotion Editing Suite Setup](/hermes/skills/catalog/imtamiliniyan-claude-video-skills-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install by task from the README table and pass the two skill names together, as the quick start does.
- Prefer the current `editframe-*` tree names over the legacy index names when picking skills.
- Review the installer's file list before accepting, and ask before sending files or making billable requests.
- Ask the agent to verify the local preview before handing anything back.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

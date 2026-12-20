---
title: "Open Artifacts Skills - Agent-Native Artifacts Setup"
description: "openartifactsai/open-artifacts: 17.0K combined installs across 23 listings; edit and export slides, designs, whiteboards, sheets, dashboards and docs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openartifactsai-open-artifacts-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "artifacts", "design", "slides", "dashboards"]
---

# Open Artifacts Skills - Setup Guide

**Source:** [openartifactsai/open-artifacts](https://www.skills.sh/openartifactsai/open-artifacts) via skills.sh - 17.0K combined installs across 23 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 1,741 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-20, one main skill at `skills/open-artifacts/SKILL.md` plus nine type skills under `artifact-types/<type>/SKILL.md` and an OMP copy under `plugins/omp/` (8,722 files).
**Category:** Agent-native artifacts (slides, design, docs, motion)
**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 27 Pass, 4 Warn, 8 Fail.

Open Artifacts lets any coding agent make artifacts people can open, edit and comment on rather than plain files. Ask for a slide deck, a UI design, a design system, a whiteboard, a spreadsheet, a data dashboard, a doc or a short animated film, and the agent writes a folder of local files; a page opens it in a real editor, and "Send to agent" routes comments back into the session.

The project (formerly baoyu-design) is open, agent- and model-agnostic: everything runs on your machine with no account, no upload and no specific vendor. A plugin exists per agent app (Claude Code, Codex, Cursor, Copilot, Hermes and more), plus a standalone skill install for any other agent, and per-type skills that run without the daemon.

## Installation

The recommended path is a plugin for your agent app; the skills.sh listing for this repo is `openartifactsai/open-artifacts`, and the prebuilt skill is published from `openartifactsai/open-artifacts-skills`:

```bash
npx skills add openartifactsai/open-artifacts-skills -g
```

The repo's own CLI can install and manage the plugin per agent app (requires Node.js 22.18+):

```bash
open-artifacts agents install claude-code
```

For a single type without the daemon, build from source, then run the type's CLI:

```bash
node artifact-types/design/scripts/cli.mjs open ./my-design --type design
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| baoyu-design | 6,985 | The original baoyu-design suite Open Artifacts grew out of; claude.ai-style artifact types delivered as one skill per type. |
| release-skills | 3,052 | Universal release workflow for any project type with a multi-language changelog; run /release-skills to auto-detect config. |
| claude-design | 1,276 | Legacy one-type Design (canvas) skill from the baoyu-design era; now covered by artifact-types/design. |
| claude-design-system | 1,228 | Legacy one-type Design System skill; now covered by artifact-types/design-system. |
| claude-slides | 1,162 | Legacy one-type Slides skill; now covered by artifact-types/slides. |
| claude-dashboard | 1,088 | Legacy one-type Dashboard skill; now covered by the Data artifact type. |
| dataviz | 875 | Data visualization as a color-by-job procedure with a validation script, so charts are right by construction. |
| claude-motion | 480 | Legacy one-type Motion skill; now covered by artifact-types/motion. |
| motion-director | 450 | Directs a motion film (purpose, sound, hand-off); claude-motion is the crew and camera. |
| claude-whiteboard | 102 | Legacy one-type Whiteboard skill; now covered by artifact-types/whiteboard. |
| open-artifact | 78 | The former plugin name (0.22 and earlier); it keeps working until you switch to open-artifacts. |
| claude-data | 63 | Legacy one-type Data skill; now covered by artifact-types/data. |
| open-artifacts | 50 | The main /open-artifacts <type> skill: make a deck, canvas, whiteboard, dashboard, doc or motion piece as a folder of files. |
| motion | 18 | The Motion artifact type: a short animated film with editable scenes and sound. |
| data | 14 | The Data artifact type: dashboards, metrics pages and reports from connectors, uploads and calculations. |
| design | 13 | The Design (canvas) artifact type: artboards on an infinite canvas as editable .dc.html files. |

The remaining 7 indexed listings range from 2 to 12 installs.

## Why This Matters for Hermes Agents

Deliverables that are files are read once and forgotten; artifacts are opened, edited and commented on. Open Artifacts gives a Hermes agent a way to hand a stakeholder something they can actually correct - retype a title, move a sticky note, leave a comment - and route those corrections back into the agent's session instead of a fresh prompt.

The format is agent-agnostic by design: the skill, the page frame and the local daemon work with any SKILL.md-capable agent, so a team that runs Hermes alongside Claude Code or Codex keeps one artifact format. Everything is local plain files, so there is nothing to upload and no vendor lock-in.

The nine type skills are self-contained and each documents its own file format, which makes them good study material for how to structure a skill that produces editable, commentable output rather than flat text.

## Usage

| You say | What happens |
|---|---|
| "/open-artifacts slides a 6-slide pitch for this repo" | Writes a Slides artifact (project/deck.json plus slide HTML files) and opens it for editing and PDF/PPTX export. |
| "/open-artifacts design three landing page options for a coffee shop" | Writes a Design (canvas) artifact with artboards you can move, retype and tweak. |
| "/open-artifacts whiteboard a retro board for last sprint" | Writes a Whiteboard artifact with sticky notes, shapes and arrows you can edit with the agent. |
| "/open-artifacts data a dashboard of signups by month from signups.csv" | Writes a Data artifact that re-runs live queries each time it is opened. |
| "/open-artifacts motion a 20-second launch animation for this app" | Writes a Motion artifact with editable scenes, sound and keyframes. |
| "Run /release-skills for this project" | Auto-detects the project and runs the universal release workflow with a multi-language changelog. |

## Verification

Confirm the main skill and one type skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openartifactsai/open-artifacts/main/skills/open-artifacts/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openartifactsai/open-artifacts/main/artifact-types/slides/SKILL.md | head -12
```

After a plugin install, confirm the page opens at `http://127.0.0.1:<port>/a/<id>` and that comments you send from a page arrive back in the session.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| baoyu-design | Pass | Fail | Pass |
| release-skills | Pass | Pass | Pass |
| claude-design | not parsed | not parsed | not parsed |
| claude-design-system | not parsed | not parsed | not parsed |
| claude-slides | not parsed | not parsed | not parsed |
| claude-dashboard | not parsed | not parsed | not parsed |
| dataviz | Pass | Pass | Pass |
| claude-motion | not parsed | not parsed | not parsed |
| motion-director | Pass | Pass | Pass |
| claude-whiteboard | not parsed | not parsed | not parsed |
| open-artifact | Pass | Warn | Warn |
| claude-data | not parsed | not parsed | not parsed |
| open-artifacts | Pass | Pass | Warn |
| motion | Warn | Pass | Fail |
| data | Pass | Pass | Fail |
| design | Pass | Pass | Fail |
| design-system | Pass | Pass | Fail |
| whiteboard | Pass | Pass | Fail |
| slides | Pass | Pass | Fail |
| sheets | Pass | Pass | Fail |

The sample covers 20 of 23 indexed listings. Eight skills carry a Fail (baoyu-design on Socket; motion, data, design, design-system, whiteboard, slides and sheets on Snyk), and seven skills (claude-design, claude-design-system, claude-slides, claude-dashboard, claude-motion, claude-whiteboard, claude-data) return not parsed on all three scanners. The runtime runs locally, but review the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 16,975 combined installs across 23 indexed listings; 1,741 GitHub stars; Apache-2.0 license; last pushed 2026-12-20. Counts drift over time.
- Seven legacy listings (claude-design, claude-design-system, claude-slides, claude-dashboard, claude-motion, claude-whiteboard, claude-data) have no counterpart in the current tree; they are the former one-skill-per-type baoyu-design skills whose functionality now lives under artifact-types/<type>.
- The prebuilt skill is published from the separate openartifactsai/open-artifacts-skills repo, not this one; the catalog source and the skill install source differ.
- Seven of the twenty sampled skills return not parsed on all three scanners, so their verdicts are effectively unreviewed.
- Pages can call your MCP connectors and models only after you allow each one; review permissions before letting an agent drive the daemon.
- External pull requests are no longer accepted (the maintainers ask for issues instead), so community patches route through issues.

## Related

- [Open Artifact - Agent-Native Artifacts Suite Setup](/hermes/skills/catalog/open-artifact-setup)
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)
- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup)
- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep to one install method per computer (plugin vs skill vs per-type); switching paths is covered in the repo's plugins README.
- Use /open-artifacts <type> to name the type explicitly, which skips the agent guessing between slides, design and docs.
- Pages can embed the live editor in VS Code, Grok Build or Antigravity; elsewhere choose "Open in browser" to edit and comment.
- For data dashboards, point the Data type at your MCP connectors so numbers re-run live instead of being pasted.
- Run the per-type CLI with no arguments to see the full command list (check, generate, upload, comments, history, share, status, stop).

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

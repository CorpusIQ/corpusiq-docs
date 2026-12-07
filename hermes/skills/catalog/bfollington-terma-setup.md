---
title: "Terma - Shadertoy, Bevy and Creative Coding Skills"
description: "bfollington/terma: 2.6K combined installs across 30 listings; an opinionated library of software development philosophy and process for LLM agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bfollington-terma-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "creative coding", "game dev", "software process"]
---

# Terma - Setup Guide

**Source:** [bfollington/terma](https://www.skills.sh/bfollington/terma) via skills.sh - 2.6K combined installs across 30 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [bfollington/terma](https://github.com/bfollington/terma), 53 stars, CC-BY-SA-4.0 license, branch main, last pushed 2026-10-27, not archived. Skills are one directory per SKILL.md under plugins/terma/skills/ and plugins/tsal/skills/, packaged as a Claude Code plugin marketplace via .claude-plugin/marketplace.json.

**Category:** Software Development Philosophy, Process and Creative Coding Skills - planning, domain modeling and code review, plus Shadertoy, Bevy, Godot and Strudel.

**Quality Tier:** 🟢 Green - all three scanners pass on every sampled skill.

Terma (a Tibetan term meaning "hidden treasure") is a highly-opinionated library of philosophy and process for developing software with LLMs. It ships two plugins: terma holds the process and philosophy skills (planning, orientation, decomposition, code review, writing), and tsal holds domain-specific creative coding skills (Shadertoy, Bevy, Godot, Strudel, pattern library). Each skill is an index card of crystallized wisdom, meant to change how a situation is seen before any work is done.

Works with any agent that reads SKILL.md (Claude Code, Codex, Cursor, Gemini CLI, Zed, Copilot) and installs as a Claude Code plugin marketplace; both read the same files.

## Installation

Install for any agent via the skills CLI:

```bash
npx skills add bfollington/terma
```

Take only some skills, or list what is available without installing:

```bash
npx skills add bfollington/terma -s convergent-planning,surface-forks
npx skills add bfollington/terma -l
```

Install globally for every project:

```bash
npx skills add bfollington/terma -g --skill '*' --agent '*' -y
```

As a Claude Code plugin marketplace:

```bash
/plugin marketplace add <git-url-or-local-path>
/plugin install terma@terma
/plugin install terma@tsal
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shadertoy | 1,516 | Write GLSL fragment shaders and procedural WebGL graphics. |
| bevy | 266 | Build Bevy (Rust) game projects: ECS architecture, UI, build strategies and pitfalls. |
| strudel | 164 | Live-code music in Strudel.cc: patterns, drums, melodies and generative composition. |
| godot | 130 | Godot Engine development: file formats, architecture patterns and validation tools. |
| skill-improver | 104 | Turn real friction into a change to the skills themselves. |
| domain-driven-design | 73 | Type-driven and data-driven domain modeling from Hickey and Wlaschin principles. |
| sqlite-db | 55 | Build composable knowledge databases with the sqlite3 CLI. |

The remaining 23 indexed listings range from 3 to 30 installs.

## Why This Matters for Hermes Agents

LLM coding agents are rarely short on speed and usually short on judgment about what to build and how to change it. Terma's process skills encode exactly that judgment as small, composable prompts: surface-forks names what a change will collide with before you make it, code-review weighs what code will cost the next person, and convergent-planning treats a plan as a sequence of ambiguity collapses. The creative-coding skills in tsal cover real, narrow domains where an agent otherwise fumbles (GLSL conventions, Bevy's ECS, Godot's scene files). Because every skill is self-contained and the plugin and skills CLI read the same files, there is one source of truth to audit or edit.

## Usage

| You say | What happens |
|---|---|
| "Plan this change" | plan routes to convergent-planning, surface-forks or another planning skill. |
| "Review my code" | code-review weighs what the code will cost the next person to change. |
| "Write a shader" | shadertoy supplies GLSL ES reference and Shadertoy conventions. |
| "Build a Bevy game" | bevy loads ECS patterns, system ordering and UI guidance. |
| "Live-code some music" | strudel generates patterns with a clickable base64-encoded URL. |
| "Model this domain" | domain-driven-design builds the ubiquitous language and visualizations. |

## Verification

```bash
# Confirm the skills are installed
ls ~/.agents/skills/
# Read a skill contract before installing
curl -fsSL https://raw.githubusercontent.com/bfollington/terma/main/plugins/tsal/skills/shadertoy/SKILL.md | head -n 20
curl -fsSL https://raw.githubusercontent.com/bfollington/terma/main/plugins/terma/skills/skill-improver/SKILL.md | head -n 20
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shadertoy | Pass | Pass | Pass |
| bevy | Pass | Pass | Pass |
| strudel | Pass | Pass | Pass |
| godot | Pass | Pass | Pass |
| skill-improver | Pass | Pass | Pass |
| domain-driven-design | Pass | Pass | Pass |
| sqlite-db | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |

Of the 8 sampled skills, all 24 cells are Pass across the three scanners.

## Limitations

- Snapshot data, verified December 7, 2026: 2,636 combined installs across 30 indexed listings; 53 GitHub stars; CC-BY-SA-4.0 license; last pushed 2026-10-27. Counts drift over time.
- The skills.sh description field holds only the Tibetan title (terma); this guide renders it as "Terma (hidden treasure)".
- A global install places skills in ~/.agents/skills/ and leaves the 6 subagents under plugins/terma/agents/ behind; copy them to ~/.claude/agents/ to use them.
- Pick one Claude Code install path (plugin or global); running both makes skills appear twice.
- The skills.sh security scanners sampled 8 of the 30 listings; the remaining listings carry no verdict.

## Related

- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)
- [Three.js Awesome Graphics - Procedural Rendering Setup](/hermes/skills/catalog/threejs-awesome-graphics-setup)
- [GD Agentic Skills - Godot 4 Agent Setup](/hermes/skills/catalog/gd-agentic-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Preview with `npx skills add bfollington/terma -l` before installing.
- Install selectively with `-s convergent-planning,surface-forks` when you want a subset.
- `plan` is the routing entry point; it dispatches to whichever planning skill fits the moment.
- Edit skills under plugins/ and push, rather than editing ~/.agents/skills/, which is overwritten on update.
- An empty ~/.codex/skills/ after a global install is normal; Codex reads ~/.agents/skills/ directly.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

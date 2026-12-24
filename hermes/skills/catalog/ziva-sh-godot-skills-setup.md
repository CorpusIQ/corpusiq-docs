---
title: "Godot 4 Skills - AI Coding Assistant Setup"
description: "ziva-sh/godot-skills: 1.3K combined installs across 6 listings; six Godot 4 skills that fix Godot 3 API mistakes and verify GDScript with the engine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ziva-sh-godot-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "godot", "gdscript", "game development"]
---

# Godot 4 Skills - Setup Guide

**Source:** [ziva-sh/godot-skills](https://www.skills.sh/ziva-sh/godot-skills) via skills.sh - 1.3K combined installs across 6 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-11-11, skills under `skills/<name>/SKILL.md`, 11 files.
**Category:** Godot 4 GDScript correctness and verification for agents
**Quality Tier:** 🟢 Green. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

ziva-sh/godot-skills is a set of six small Agent Skills about the Godot 3 code that AI assistants keep writing into Godot 4 projects: `KinematicBody2D`, `yield`, string `connect()` calls, the old `TileMap` API, and the rest. The sixth skill teaches how to check the result with the engine itself instead of trusting code that looks right.

The distinguishing feature is verification. Every GDScript snippet in the repository is parse-checked on Godot 4.7.2 by `tests/check_snippets.py`, every deliberately wrong Godot 3 example is checked to fail, and the API claims were checked against the Godot 4.7.2 class reference and the official docs.

## Installation

From your Godot project folder, with the skills CLI (needs Node.js 22.20 or later):

```bash
npx skills add ziva-sh/godot-skills                  # asks which skills and agents
npx skills add ziva-sh/godot-skills -a claude-code   # .claude/skills/
npx skills add ziva-sh/godot-skills -a universal     # .agents/skills/ (Cursor, Codex, Ziva)
```

Add `-g` to install for your user instead of the project, `--skill <name>` to pick skills, and `-y` to skip the prompts. By hand, copy the folders under `skills/` into the folder your agent reads:

```bash
git clone https://github.com/ziva-sh/godot-skills /tmp/godot-skills
mkdir -p .agents/skills && cp -r /tmp/godot-skills/skills/* .agents/skills/
```

Agents load a skill when the task matches its description; in Ziva you can also load one with `/skill:<name>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| godot-verify | 223 | Parse-check scripts, run scenes headless, and write exit-code tests from the CLI. |
| godot-4-api-pitfalls | 221 | Fix Godot 3 APIs and GDScript syntax written into Godot 4 projects. |
| godot-scene-organization | 210 | Structure projects so scenes stay reusable and references do not break. |
| godot-control-layout | 209 | Build Control UIs that resize instead of clipping or overlapping. |
| godot-signals | 206 | Wire signals with typed Signal and Callable syntax and their failure modes. |
| godot-tilemaplayer | 193 | Use the Godot 4.3+ TileMapLayer cell API and migrate from TileMap. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

AI assistants are trained on years of Godot 3 examples, so they reliably write `KinematicBody2D`, `yield`, and string `connect()` calls into Godot 4 projects where those names no longer exist. A Hermes agent that follows old tutorials will produce code that fails with "was removed in Godot 4" errors, and the fix knowledge is scattered.

This suite concentrates the migration knowledge into a single pitfall list and pairs it with a verification skill that runs the engine headless. The verification skill is the part most builders miss: Godot exits with code 0 even when scripts fail at runtime, so a naive "it ran" check proves nothing. Requiring engine evidence before claiming a change works is a discipline that transfers to any engine, not just Godot.

The suite is small and focused, with every snippet parse-checked on a specific engine version, which makes it a trustworthy reference rather than a pile of unverified advice.

## Usage

| You say | What happens |
|---|---|
| "Why does my script fail with 'not declared'?" | Loads godot-4-api-pitfalls and maps the Godot 3 name to its Godot 4 replacement. |
| "Verify my GDScript actually works" | Loads godot-verify and runs the engine headless with an exit-code test. |
| "My UI buttons overlap when the window resizes" | Loads godot-control-layout and applies anchors, size flags and stretch settings. |
| "My signal handler never runs" | Loads godot-signals and checks the connect and disconnect pattern. |
| "Fix this old TileMap code" | Loads godot-tilemaplayer and migrates to TileMapLayer's cell API. |
| "My node reference breaks after moving a file" | Loads godot-scene-organization and repairs the path and .uid handling. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ziva-sh/godot-skills/main/skills/godot-verify/SKILL.md | head -12
```

After installing, run the repository's own snippet checker with a local Godot binary to confirm every GDScript snippet still parses:

```bash
python3 tests/check_snippets.py --godot /path/to/godot
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| godot-verify | Pass | Pass | Pass |
| godot-4-api-pitfalls | Pass | Pass | Pass |
| godot-scene-organization | Pass | Pass | Pass |
| godot-control-layout | Pass | Pass | Pass |
| godot-signals | Pass | Pass | Pass |
| godot-tilemaplayer | Pass | Pass | Pass |

The sample covers all 6 indexed listings. Every skill passes all three scanners with zero Warn or Fail verdicts. These are pure documentation skills with no shipped runtime dependencies, so the clean verdicts match what the content actually contains.

## Limitations

- Snapshot data, verified 2026-12-23: 1,262 combined installs across 6 indexed listings; 3 GitHub stars; MIT; last pushed 2026-11-11. Counts drift over time.
- The API claims are checked against Godot 4.7.2 specifically; newer engine versions may deprecate further.
- Verification requires a local Godot binary, which is not bundled with the skills.
- The Ziva editor plugin itself is proprietary; only these skills are MIT licensed.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Slashskills - Reusable Agent Workflow Skills Setup](/hermes/skills/catalog/tushaarmehtaa-tushar-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run godot-verify after any GDScript edit, not just when something breaks.
- Use `-a universal` when you want the skills to reach Cursor, Codex and Ziva at once.
- Load a skill by name (`/skill:<name>` in Ziva) when you want it used for sure, since description matching is not guaranteed.
- Remember that `--check-only` catches syntax but not the Godot 3 renames, so pair the pitfalls skill with the verifier.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

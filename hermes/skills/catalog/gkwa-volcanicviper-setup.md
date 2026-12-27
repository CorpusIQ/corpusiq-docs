---
title: "Volcanicviper Skills - Personal Agent Skills Setup"
description: "gkwa/volcanicviper: 3.9K combined installs across 56 listings; personal agent skills for Obsidian notes, sourdough baking, imgur and dev scaffolding."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gkwa-volcanicviper-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "obsidian", "sourdough", "personal automation"]
---

# Volcanicviper Skills - Setup Guide

**Source:** [gkwa/volcanicviper](https://www.skills.sh/gkwa/volcanicviper) via skills.sh - 3.9K combined installs across 56 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `master` branch, last pushed 2026-12-26, one skill per folder (`skills/<name>/SKILL.md` with a `tile.json`), 128 files.
**Category:** Personal agent skills for Obsidian vault notes, sourdough baking workflows, imgur and social media, transcript cleanup, and frontend and package scaffolding
**Quality Tier:** 🟠 Orange. 20 of 56 sampled skills, 3 scanners each: 48 Pass, 9 Warn, 3 Fail.

gkwa/volcanicviper is a personal agent skills collection for Claude Code and compatible AI tools. The 56 indexed listings split into two families: a sourdough baking and Obsidian vault toolkit built around the Zephyr bake-tagging scheme, and a set of small developer scaffolding skills for frontend and package setup.

The Obsidian skills cover research notes, transcript cleanup, YouTube ingestion, imgur image handling and recipe lookup, while the Zephyr skills tag bake logs, extract Grafana annotations and judge whether a bulk-fermentation method fits a recipe. The developer skills scaffold Python packages, TypeScript configs, Vite projects, Chrome extensions and justfiles. Install runs through `pnpm dlx skills add gkwa/volcanicviper --global`, and the repo ships an eval harness under `evals/`.

## Installation

Install every skill globally with pnpm and the skills CLI:

```bash
pnpm dlx skills add gkwa/volcanicviper --global
```

Check for updates and apply them:

```bash
pnpm dlx skills check
pnpm dlx skills update
```

Skills install to `~/.agents/skills/` with symlinks in `~/.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| research-note | 119 | Turn a rough question into a cleaned research note with a source URL and search links. |
| write-readme | 117 | Write a brief README with a CLI cheatsheet. |
| view-imgur | 115 | Download and view an imgur image when WebFetch is blocked. |
| python-package | 115 | Scaffold a Python package with pyproject.toml, hatchling and ruff. |
| tsconfig | 114 | Add a tsconfig.json for TypeScript projects using Vite or Chrome extensions. |
| pnpm | 114 | Use pnpm instead of npm for package management. |
| use-vite | 112 | Set up Vite and Vitest with ESM config and vite-plugin-checker. |
| chrome-extension-multiple-entry-points | 112 | Build Chrome extensions with separate Vite configs per entry point. |
| justfile | 112 | Create a justfile with setup, test and teardown rules. |
| zephyr | 111 | Apply the Zephyr sourdough bake tagging scheme to bake logs. |
| thesourdoughjourney-method-check | 110 | Judge whether the two-factor bulk fermentation method fits a recipe. |
| grafana-bake-annotation | 106 | Extract annotatable events from a bake log and run the Grafana annotation CLI. |
| islandiguana | 105 | Search the Obsidian vault by YAML front matter with yq expressions. |
| transcript-cleanup | 103 | Clean raw transcripts and write them to a timestamped file. |
| social-to-imgur | 100 | Download a social post thumbnail and upload it to Imgur for a permanent URL. |
| moonlitlynx-food-run | 98 | Tag untagged and undated food media in the digikam collections. |
| grouchygiraffe-recipe-lookup | 98 | Identify a recipe and its URL from a grouchygiraffe media file path. |

The remaining 39 indexed listings range from 2 to 97 installs.

## Why This Matters for Hermes Agents

Personal automation is where agents fail in unglamorous ways: a transcript gets cleaned into the wrong folder, a recipe note links to nothing, or a bake log loses its event times. This collection encodes one operator's hard-won conventions as small, single-purpose skills, so a Hermes agent applies the same Obsidian tagging and Zephyr bake-log rules every time instead of improvising them.

The developer half of the suite matters for builders who scaffold a lot: pnpm, tsconfig, use-vite, python-package and justfile capture the exact tool choices and config shapes that a fresh project needs, and chrome-extension-multiple-entry-points solves a real code-splitting trap that trips up extension work.

The sourdough and vault skills are a useful reference for anyone designing their own personal skills: each skill is tiny, fires on its description frontmatter, and routes to shared conventions (the Zephyr scheme) rather than restating them.

## Usage

| You say | What happens |
|---|---|
| "Document this question as a research note" | Loads research-note and writes a cleaned note with the source URL and search links. |
| "Add this YouTube video to my vault" | Loads youtube-ingest and creates a note with the title, thumbnail and hero image. |
| "Clean up my raw transcripts" | Loads transcript-cleanup and writes timestamped files into the cleaned folder. |
| "Which bake log does this Zephyr key belong to?" | Loads zephyr and resolves the bake log from the tagging scheme. |
| "Is Tom's method right for this recipe?" | Loads thesourdoughjourney-method-check and reports the fit and error direction. |
| "Scaffold a new Vite project" | Loads use-vite and sets up Vite, Vitest and type checking. |
| "Find my notes tagged sourdough" | Loads islandiguana and searches the vault by YAML front matter. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gkwa/volcanicviper/master/skills/research-note/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/gkwa/volcanicviper/master/skills/zephyr/SKILL.md | head -8
```

After installing, confirm the skill folders appear under `~/.agents/skills/` and read each SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| research-note | Pass | Pass | Pass |
| write-readme | Pass | Pass | Pass |
| view-imgur | Pass | Pass | Pass |
| python-package | Pass | Pass | Pass |
| tsconfig | Pass | Pass | Pass |
| pnpm | Pass | Pass | Pass |
| use-vite | Pass | Pass | Pass |
| chrome-extension-multiple-entry-points | Pass | Pass | Pass |
| justfile | Pass | Pass | Pass |
| zephyr | Pass | Pass | Fail |
| thesourdoughjourney-method-check | Pass | Pass | Warn |
| grafana-bake-annotation | Pass | Pass | Warn |
| islandiguana | Pass | Warn | Pass |
| transcript-cleanup | Pass | Pass | Pass |
| social-to-imgur | Pass | Pass | Fail |
| moonlitlynx-food-run | Pass | Pass | Pass |
| grouchygiraffe-recipe-lookup | Pass | Pass | Warn |
| youtube-ingest | Fail | Warn | Warn |
| resolve-recipe-ingredient-link | Pass | Warn | Warn |
| recipe-cleanup | Pass | Pass | Warn |

The sample covers 20 of 56 indexed listings, with 48 Pass, 9 Warn and 3 Fail across the three scanners. The three Fail cells land in zephyr and social-to-imgur (Snyk) and youtube-ingest (Gen Agent Trust Hub). The other 36 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 3,875 combined installs across 56 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-26. Counts drift over time.
- The repo has no LICENSE file, so the skills carry no explicit reuse terms.
- Only 20 of the 56 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Seven low-install listings (silence-is-golden, solid-principles, return-early-pattern, logging-to-stderr, instagram-to-imgur, digikam-media-pack-copy, txtar) have no matching directory in the current tree.
- Skills are tuned to one operator's Obsidian vault and bake-log layout, so the Zephyr and grouchygiraffe skills expect those exact folder conventions.

## Related

- [Nathan Gage Python Skills - Engineering Rules Setup](/hermes/skills/catalog/nathan-gage-python-skills-setup)
- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)
- [LLM Code Skills - Cross-Tool Documentation Pack](/hermes/skills/catalog/llm-code-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` when only the Obsidian or only the developer half is needed.
- Ask for the result, not the skill name: the agent routes by description frontmatter.
- Read the Zephyr skill first when working with bake logs, since the verb skills depend on its shared rules.
- Run `pnpm dlx skills check` before a bake-heavy session to pick up updates.
- Keep the imgur and social skills handy as a fallback when WebFetch cannot load image URLs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

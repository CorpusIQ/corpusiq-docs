---
title: "Agent Stuff - Personal Claude and Cursor Skills Setup"
description: "nweii/agent-stuff: 2.3K combined installs across 49 listings; personal AI skills for Claude, from Obsidian tools to icon and idea workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nweii-agent-stuff-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "obsidian", "productivity", "writing"]
---

# Agent Stuff - Setup Guide

**Source:** [nweii/agent-stuff](https://www.skills.sh/nweii/agent-stuff) via skills.sh - 2.3K combined installs across 49 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 10 stars, MIT license, `master` branch, last pushed 2026-12-25, most skills under skills/<name>/SKILL.md plus a plugin bundle under plugins/obsidian-tools/skills/, 158 files.
**Category:** Personal agent productivity (Obsidian tooling, writing, idea validation, icons, commit hygiene)
**Quality Tier:** 🟠 Orange. 20 of 49 sampled skills, 3 scanners each: 52 Pass, 6 Warn, 2 Fail.

Agent Stuff is a personal subset of AI skills and plugins for Claude, Cursor and other agents. Some skills are specific to the author's own setup, like the Obsidian vault, while others are general-purpose workflows for writing, idea validation, commit hygiene and icon selection. The repository also documents the Agent Skills and Agent Plugins formats, with per-skill ZIP downloads and a plugin bundle.

skills.sh indexes 49 listings, but the repository README documents 31 skills plus 10 internal ones. A few indexed listings, including culinary-assistant, things-mac and sync-things-tasks, have no matching directory in the current tree. Several others were moved or retired, which the README records in a dedicated table.

## Installation

Install individual skills with the skills CLI, or read them without installing:

```bash
bunx skills add nweii/agent-stuff
# or
npx skills add nweii/agent-stuff
```

Install a specific skill by name:

```bash
bunx skills add nweii/agent-stuff --skill obsidian-clis
```

Read a skill without installing, then have the agent pick one:

```bash
bunx skills use nweii/agent-stuff
```

As a Codex plugin:

```bash
codex plugin marketplace add nweii/agent-stuff
codex plugin add obsidian-tools@agent-stuff
```

Update with `bunx skills update`, or `bunx skills update -g` for global installs. Internal skills are skipped by a plain add and opt in with `--skill`; after the author moves a skill, `bunx skills update` can falsely report it deleted, which the README documents.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| suggest-lucide-icons | 693 | Pick verified Lucide icon names for a concept, UI placement, or vault note. |
| archive-conversation | 121 | Create analytical archival summaries of AI conversations with key insights and technical logs. |
| obsidian-templater | 98 | Generate, understand, or debug Obsidian Templater templates and tp.* snippets. |
| validating-startup-ideas | 92 | Find and validate startup ideas by mining complaints and navigating the idea maze. |
| file-naming | 84 | Propose meaningful filenames from file contents and context. |
| quantify-impact | 62 | Draw defensible metrics from work descriptions for resume bullets and case studies. |
| spec-shaping | 59 | Shape product ideas into actionable specs and sprint plans. |
| culinary-assistant | 59 | Indexed listing with no counterpart in the current repository tree. |
| visual-keywords | 57 | Generate search keywords for images, screenshots, or typeface specimens. |
| raycast-extensions | 55 | Build Raycast extensions: commands, views, hooks, AI integration and manifest. |
| use-tailwind-v4 | 54 | Tailwind CSS v4 syntax and v3-to-v4 migration reference. |
| commit | 54 | Create well-formatted commits with conventional commit messages. |
| set-note-description | 53 | Write a note's description property for recall and retrieval. |
| update-changelog | 47 | Add or revise a Keep-a-Changelog-format changelog with version bumps. |
| things-mac | 45 | Indexed listing with no counterpart in the current repository tree. |
| sync-things-tasks | 45 | Indexed listing with no counterpart in the current repository tree. |
| react-useeffect | 45 | React useEffect best practices and alternatives like useMemo and key props. |

The remaining 32 indexed listings range from 1 to 43 installs.

## Why This Matters for Hermes Agents

This repository is a realistic example of a mature personal skills library, and it is useful for two reasons at once. The general-purpose skills are directly reusable: picking Lucide icons, writing conventional commits, shaping specs and updating changelogs are tasks any agent does repeatedly.

The Obsidian cluster shows how a skills library handles tool-specific workflows: Templater templates, terminal operation, web-clipper templates and note descriptions are each scoped tightly, with references and scripts shipped alongside. That structure is a good model for packaging a Hermes agent's own tooling.

The internal-skills distinction is worth copying. The author marks personal workflows with metadata.internal so they are excluded from ZIP downloads and skipped by a plain install, which keeps a shared library clean while preserving private workflows in the same repo.

## Usage

| You say | What happens |
|---|---|
| "Pick an icon for this button" | Loads suggest-lucide-icons and returns real, verified Lucide icon names. |
| "Write a conventional commit message" | Loads commit and produces a formatted commit with the right type and scope. |
| "Help me shape this product idea" | Loads spec-shaping and turns a vague idea into scoped specs and sprints. |
| "Add this change to the changelog" | Loads update-changelog and revises the Keep-a-Changelog entry with a version bump. |
| "Make a Templater template for my daily note" | Loads obsidian-templater and generates or debugs tp.* snippets. |
| "Search keywords for this screenshot" | Loads visual-keywords and returns keywords instead of prose descriptions. |

## Verification

Confirm the suggest-lucide-icons skill file exists on the master branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nweii/agent-stuff/master/skills/suggest-lucide-icons/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| suggest-lucide-icons | Pass | Pass | Warn |
| archive-conversation | Pass | Pass | Pass |
| obsidian-templater | Warn | Pass | Pass |
| validating-startup-ideas | Pass | Pass | Warn |
| file-naming | Pass | Pass | Warn |
| quantify-impact | Pass | Pass | Pass |
| spec-shaping | Pass | Pass | Pass |
| culinary-assistant | Pass | Pass | Pass |
| visual-keywords | Pass | Pass | Warn |
| raycast-extensions | Pass | Warn | Pass |
| use-tailwind-v4 | Pass | Pass | Pass |
| commit | Pass | Pass | Pass |
| set-note-description | Pass | Pass | Pass |
| update-changelog | Pass | Pass | Pass |
| things-mac | Pass | Pass | Fail |
| sync-things-tasks | Pass | Pass | Pass |
| react-useeffect | Pass | Pass | Pass |
| project-teacher | Pass | Pass | Pass |
| obsidian-clis | Pass | Pass | Fail |
| extract-flow-scenario | Pass | Pass | Pass |

The sample covers 20 of 49 indexed listings, with 52 Pass, 6 Warn and 2 Fail across the three scanners. The two Fail cells land in things-mac and obsidian-clis (both Snyk). The other 29 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 2,318 combined installs across 49 indexed listings; 10 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- The default branch is master, not main; keep master in any raw URL.
- skills.sh indexes 49 listings, but several have no counterpart in the current tree (culinary-assistant, things-mac, sync-things-tasks among them); the README also records build-lab as moved and teach-me as retired.
- Internal skills are personal workflows tied to the author's vault and are excluded from ZIP downloads.
- Some skills depend on external apps or services; installing the skill does not install those.

## Related

- [SilvainFM Claude Skills - Personal Agent Skills Setup](/hermes/skills/catalog/silvainfm-claude-skills-setup)
- [Belumume Claude Skills - Documents and Obsidian Setup](/hermes/skills/catalog/belumume-claude-skills-setup)
- [Lasse JLV Skills - Personal Developer Skill Suite](/hermes/skills/catalog/lassejlv-skills-setup)
- [Volcanicviper Skills - Personal Agent Skills Setup](/hermes/skills/catalog/gkwa-volcanicviper-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short list loads faster and routes more reliably.
- Read a skill with `bunx skills use` before committing to an install.
- Name a tailored copy of an internal skill to keep a later `add` or `update` from overwriting it.
- Use `INSTALL_INTERNAL_SKILLS=1` with `bunx skills update` if the CLI falsely reports an internal skill deleted.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

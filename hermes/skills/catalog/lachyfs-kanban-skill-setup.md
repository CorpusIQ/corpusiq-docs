---
title: "Kanban Markdown - Markdown Kanban Board Setup"
description: "lachyfs/kanban-skill: 0.4K combined installs across 1 listing; agent skill for markdown files with YAML frontmatter kanban features."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lachyfs-kanban-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "kanban", "markdown", "task tracking"]
---

# Kanban Markdown - Setup Guide

**Source:** [lachyfs/kanban-skill](https://www.skills.sh/lachyfs/kanban-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-03-14, a single SKILL.md at the repo root with a references/ data-model doc (4 files in tree).
**Category:** Kanban boards / markdown task tracking
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

lachyfs/kanban-skill teaches an agent to manage kanban board features stored as markdown files with YAML frontmatter. Each feature is a `.md` file carrying id, status, priority, assignee, dueDate, created, modified, completedAt, labels and order fields; features live in a `.devtool/features/` directory (configurable) with completed work moved into a `done/` subfolder.

It pairs with the kanban-markdown VS Code extension, which watches the feature directory and renders the files as a live board, so Claude edits the files and the board updates in real time.

## Installation

```bash
npx skills add https://github.com/LachyFS/kanban-skill
```

Pair it with the kanban-markdown VS Code extension so the feature files render as a board. Features live in `.devtool/features/` by default, with the full field specs and conventions documented in `references/data-model.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kanban-markdown | 420 | Create, read, update and move kanban feature files as markdown with YAML frontmatter, rendered as a board by the kanban-markdown VS Code extension. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Kanban data that lives as plain markdown files is agent-native: it is diffable, greppable, and editable without a board API. This skill turns task tracking into a file operation, so an agent can create features, read board state, update fields and move work between columns while preserving the exact YAML serialization format the renderer expects.

For Hermes agents the appeal is the loose coupling: the skill produces the files, the extension renders them, and either side can be swapped without losing the board state. Completed work is handled with a `done/` subfolder boundary and a `completedAt` timestamp, so history stays clean rather than accumulating open cards.

## Usage

| You say | What happens |
|---|---|
| "Create a feature for dark mode" | Writes a `.md` feature file with the correct id and YAML frontmatter. |
| "What is on the board?" | Scans the features directory and summarizes each column. |
| "Move this feature to done" | Sets status to done, moves the file to the `done/` subfolder and sets `completedAt`. |
| "Assign the dark mode feature to Lachlan" | Edits the assignee field, preserving the serialization format. |
| "Change its priority to high" | Updates the priority field in the frontmatter. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `kanban-markdown` name:

```bash
curl -fsSL https://raw.githubusercontent.com/lachyfs/kanban-skill/main/SKILL.md | head -8
```

The repo ships four files: SKILL.md, README.md, references/data-model.md and .gitignore.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kanban-markdown | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. kanban-markdown is clean across all three scanners; the Yellow tier reflects the missing LICENSE file rather than a scanner warning.

## Limitations

- Snapshot data, verified 2026-12-16: 420 combined installs across 1 indexed listing; 7 GitHub stars; no LICENSE file; last pushed 2026-03-14. Counts drift over time.
- No LICENSE file in the tree, so reuse terms are unspecified.
- The board only renders with the separate kanban-markdown VS Code extension; the skill itself manages files, not a UI.
- Single-skill repo with a small install base, so community support is limited.

## Related

- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)
- [gh-issue-sync - Local Markdown GitHub Issues Sync](/hermes/skills/catalog/gh-issue-sync-setup)
- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup)
- [Linear CLI - Issue Tracking from the Terminal](/hermes/skills/catalog/linear-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the `done/` subfolder so completed features leave the active columns but stay in git history.
- Mirror the extension's exact field names (id, status, priority, assignee, dueDate, created, modified, completedAt, labels, order) to avoid board rendering issues.
- Configure the feature directory via the skill if `.devtool/features/` does not fit your repo layout.
- Treat the files as the source of truth and let the extension rebuild the board from them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

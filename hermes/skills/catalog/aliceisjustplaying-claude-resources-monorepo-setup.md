---
title: "Claude Resources - EPUB and PDF Skills Setup"
description: "aliceisjustplaying/claude-resources-monorepo: 0.5K combined installs across 3 listings; EPUB, PDF and iOS simulator skills plus plan-saving plugins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aliceisjustplaying-claude-resources-monorepo-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "pdf", "epub", "document processing"]
---

# Claude Resources - Setup Guide

**Source:** [aliceisjustplaying/claude-resources-monorepo](https://www.skills.sh/aliceisjustplaying/claude-resources-monorepo) via skills.sh - 0.5K combined installs across 3 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2025-12-22, skills under `skills/<name>/SKILL.md` with plugins under `plugins/`, 38 files.
**Category:** Document processing and iOS simulator control for agents
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

aliceisjustplaying/claude-resources-monorepo is a central repo for Claude Code extensions that bundles three skills with a set of plugins, slash commands and scripts. The three indexed skills cover EPUB reading, PDF-to-Markdown conversion, and axe, an iOS Simulator control skill that drives the simulator through accessibility APIs.

The repo also ships two Claude Code plugins (plan-saver and handoff) and three slash commands (/latest-plan, /reflect, /handoff), plus a setup.sh that symlinks everything into place. The skills themselves are not distributed through the plugin marketplace, so they are installed by clone and symlink instead.

## Installation

The README carries no `npx skills add` line; it installs via the Claude Code marketplace, a setup script, or manual symlinks. The skills.sh listing command is `npx skills add aliceisjustplaying/claude-resources-monorepo`. For the plugins, add the repo as a marketplace:

```
/plugin marketplace add aliceisjustplaying/claude-resources-monorepo
/plugin install plan-saver@alice-marketplace
/plugin install handoff@alice-marketplace
```

The three skills are not distributed via the marketplace. Clone and symlink them into `~/.claude/skills/` (or copy into a project's `.claude/skills/`), for example `ln -s /path/to/repo/skills/epub ~/.claude/skills/epub`. For Codex, symlink the same folders into `~/.codex/skills/`. The `./setup.sh` script automates the symlinks for both Claude Code and Codex, plus generates Codex prompt files from the commands.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pdf-to-markdown | 287 | Convert entire PDFs to structured Markdown for full-context loading. |
| epub | 246 | Read and extract EPUB content, metadata, chapters and search within ebooks. |
| axe | 7 | Control iOS Simulators via accessibility APIs: tap, type, swipe, describe UI. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

The two document skills solve a real agent pain point: partial extraction or grep misses context, while whole-document loading lets an agent reason over an entire PDF or book. The PDF skill specifically targets "load the whole PDF into context" as the use case, with table extraction and image handling beyond a naive text dump.

axe adds a lightweight iOS Simulator control channel that uses the accessibility tree, which is a useful pattern for a Hermes agent doing mobile UI verification without a heavyweight automation stack. The surrounding plugins and slash commands turn the repo into a small workflow kit, not just a skill dump, with plan-saving and handoff continuity for long sessions.

Builders should note the split: the skills are plain markdown folders, while the plugins are Claude Code marketplace artifacts, so the install paths differ even though they ship from the same repo.

## Usage

| You say | What happens |
|---|---|
| "Load the whole PDF into context" | Loads pdf-to-markdown and converts the document to structured Markdown. |
| "Read this EPUB and list its chapters" | Loads epub and extracts metadata, table of contents and text. |
| "Tap the button labeled Login in the simulator" | Loads axe and drives the iOS Simulator through the accessibility tree. |
| "Save my current plan to the project" | The plan-saver plugin persists the plan to the project directory. |
| "Continue from my last session" | The handoff plugin injects the handoff file on the next session start. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aliceisjustplaying/claude-resources-monorepo/main/skills/pdf-to-markdown/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/aliceisjustplaying/claude-resources-monorepo/main/skills/epub/SKILL.md | head -12
```

After installing, confirm the symlinks resolve into `~/.claude/skills/` and that the pdf-to-markdown skill's Python virtual environment is created on first use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pdf-to-markdown | Pass | Pass | Pass |
| epub | Pass | Pass | Pass |
| axe | Pass | Pass | Pass |

The sample covers all 3 indexed listings. Every skill passes all three scanners with zero Warn or Fail verdicts. These are lightweight skills over local tools (Python, Node, Xcode), so the clean verdicts match the small attack surface.

## Limitations

- Snapshot data, verified 2026-12-23: 540 combined installs across 3 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2025-12-22. Counts drift over time.
- The README states MIT, but the tree carries no LICENSE file, so treat licensing as unresolved.
- axe needs Xcode and the `axe` CLI on PATH, and the epub skill needs Node.js built with Bun.
- The setup.sh symlink paths in the README example use a different repo folder name than the actual repo, so verify paths before running it.

## Related

- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Huashu Skills - 22-Skill Content Production Pack](/hermes/skills/catalog/huashu-skills-setup)
- [MinerU Skill - PDF to Markdown Parser Setup](/hermes/skills/catalog/nebutra-mineru-skill-setup)
- [PDF Converter (MinerU) - PDF to Markdown Skill Setup](/hermes/skills/catalog/pdf-converter-mineru-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer pdf-to-markdown for full-context PDF work and grep only when you need a quick search.
- Symlink rather than copy so updates to the repo reach your skills automatically.
- Use plan-saver and handoff together for session continuity across long projects.
- Build the epub reader once (`bun install && bun run build`) before first use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

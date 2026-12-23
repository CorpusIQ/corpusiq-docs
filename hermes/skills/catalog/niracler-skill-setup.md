---
title: "Niracler Skills - Personal Agent Workflow Plugins Setup"
description: "niracler/skill: 0.9K combined installs across 21 listings; personal Codex and Claude Code workflow skills in three plugins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/niracler-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "codex", "claude code", "writing"]
---

# Niracler Skills - Setup Guide

**Source:** [niracler/skill](https://www.skills.sh/niracler/skill) via skills.sh - 0.9K combined installs across 21 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-11-09, plugin layout `plugins/<plugin>/skills/<name>/SKILL.md` across three plugins, 33 files.
**Category:** Personal workflows / developer tooling (writing, diary, scheduling, markdown linting, skill review)
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 45 Pass, 12 Warn, 3 Fail.

Niracler Skills packages the author's personal Codex and Claude Code workflows as three general-purpose plugins: developer-workflows (markdown-lint and skill-reviewer), personal-knowledge (anki-card-generator) and creative-fun (zaregoto-miko). The same bundled skills remain discoverable through the skills CLI.

The install index counts 21 listings, but the current tree only carries four skills across those three plugins. Most of the other indexed names (schedule-manager, writing-assistant, weekly-report, diary-assistant, git-workflow, code-sync, pinboard-manager, note-to-blog, yunxiao, ha-integration-reviewer and others) were removed from or merged out of the public repo in recent releases, as the CHANGELOG documents, while their install counts persist in the skills.sh index. The cells below describe those from the CHANGELOG and README.

## Installation

Register the marketplace and install the plugins you need (Codex):

```bash
codex plugin marketplace add niracler/skill --ref main
codex plugin add developer-workflows@niracler-skills
codex plugin add personal-knowledge@niracler-skills
codex plugin add creative-fun@niracler-skills
```

Start a new task after installation so Codex loads the bundled skills. For the skills CLI:

```bash
npx skills add niracler/skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| schedule-manager | 179 | Manage Apple Calendar and Reminders via osascript and reminders-cli (macOS). |
| writing-assistant | 88 | Dual-mode writing helper: inspiration and proofreading merged into one skill. |
| writing-proofreading | 84 | Proofreading with formatting preferences such as numbered headings and no horizontal rules; merged into writing-assistant. |
| diary-assistant | 80 | Daily diary workflow that depends on schedule-manager; writes for the writer's future self. |
| anki-card-generator | 61 | Generate atomic Anki flashcards in simple-anki-sync format for memorization. |
| yunxiao | 59 | Alibaba Cloud DevOps (Yunxiao/Codeup) integration for MR creation and task management. |
| skill-reviewer | 35 | Audit Claude Code skills for quality, compatibility and trigger accuracy. |
| weekly-report | 32 | Corporate weekly report collecting from git logs, Obsidian, GitHub PRs and Yunxiao MRs. |
| markdown-lint | 29 | Set up markdownlint-cli2 and pre-commit hooks; batch-fix MD violations. |
| git-workflow | 26 | Conventional Commits and PR/MR workflow with a commit message validator. |
| note-to-blog | 25 | Obsidian note-to-blog workflow; moved to the author's local vault in a recent release. |
| zaregoto-miko | 24 | Rewrite text in the voice of Aoi Miko from the Zaregoto series. |
| ha-integration-reviewer | 23 | Home Assistant integration code review for Quality Scale compliance. |
| code-sync | 23 | Batch sync git repos across machines: push end-of-day, pull start-of-day. |
| diary-note | 21 | Lightweight quick-append diary entries, split from diary-assistant. |
| writing-inspiration | 14 | Writing inspiration mode; merged into writing-assistant. |

The remaining 5 indexed listings range from 10 to 13 installs.

## Why This Matters for Hermes Agents

This repo is a useful reference for how a heavy Codex/Claude Code user structures personal workflow skills, and the two developer-workflows skills are directly reusable. markdown-lint wraps markdownlint-cli2 setup and batch repair of MD013/MD040/MD060 violations, and skill-reviewer audits a skill for quality, cross-platform compatibility and trigger accuracy, delegating structure checks to a validate script.

The personal-workflow skills (schedule-manager, weekly-report, diary-assistant, git-workflow, code-sync) show a concrete pattern for agents that manage a writer or engineer's calendar, notes and reporting, but most were removed from the public repo, so their install counts reflect the index rather than the current tree. Treat them as patterns to study rather than installable skills.

## Usage

| You say | What happens |
|---|---|
| "Fix these markdownlint errors" | Runs markdown-lint and batch-repairs MD013/MD040/MD060 violations. |
| "Audit this skill for compatibility" | Runs skill-reviewer and reports quality and trigger issues. |
| "Make flashcards from this text" | Runs anki-card-generator and emits Anki-formatted cards. |
| "Rewrite this in zaregoto style" | Runs zaregoto-miko and applies the character-voice pattern. |
| "Write my weekly report" | Runs weekly-report and collects from git, Obsidian and PR sources. |
| "Sync my repos end of day" | Runs code-sync to push across machines. |

## Verification

Confirm two bundled skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/niracler/skill/main/plugins/developer-workflows/skills/markdown-lint/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/niracler/skill/main/plugins/personal-knowledge/skills/anki-card-generator/SKILL.md | head -12
```

After installing, list the skills the repo actually ships (for example `npx skills add . --list --full-depth`) to confirm which indexed names have a matching directory, since the index outruns the tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| schedule-manager | Pass | Pass | Pass |
| writing-assistant | Pass | Pass | Pass |
| writing-proofreading | Pass | Pass | Warn |
| diary-assistant | Pass | Pass | Pass |
| anki-card-generator | Pass | Pass | Pass |
| yunxiao | Pass | Pass | Warn |
| skill-reviewer | Pass | Warn | Warn |
| weekly-report | Pass | Pass | Warn |
| markdown-lint | Fail | Pass | Warn |
| git-workflow | Pass | Pass | Pass |
| note-to-blog | Pass | Pass | Fail |
| zaregoto-miko | Pass | Pass | Pass |
| ha-integration-reviewer | Pass | Pass | Warn |
| code-sync | Pass | Warn | Warn |
| diary-note | Pass | Pass | Pass |
| writing-inspiration | Pass | Pass | Pass |
| biweekly-collector | Fail | Pass | Warn |
| pinboard-manager | Pass | Pass | Warn |
| workspace-init | Pass | Pass | Warn |
| workspace-planning | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings. Two listings carry a Gen Agent Trust Hub Fail (markdown-lint, biweekly-collector), one carries a Snyk Fail (note-to-blog), and twelve verdicts are Warn; the rest pass. Re-check before production use, especially for the listings no longer in the public tree.

## Limitations

- Snapshot data, verified 2026-12-23: 859 combined installs across 21 indexed listings; 11 GitHub stars; MIT license; last pushed 2026-11-09. Counts drift over time.
- The install index lists 21 listings, but the current tree only carries four skills (markdown-lint, skill-reviewer, anki-card-generator, zaregoto-miko); the other indexed names were removed or merged upstream per the CHANGELOG, and their Use For cells above are derived from the CHANGELOG and README rather than live SKILL.md files.
- Several skills depend on local applications, APIs, MCP servers or personal paths, each documented in its own SKILL.md.
- The repository's guidance and several skill files are written in Chinese, which a non-Chinese-speaking agent must translate before use.

## Related

- [Khazix Skills - Agent Workflow Toolkit](/hermes/skills/catalog/khazix-skills-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Skills for OpenCode - Engineering Workflow Suite Setup](/hermes/skills/catalog/skills-for-open-code-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only developer-workflows if you want reusable linting and review skills; the personal-knowledge and creative-fun plugins are niche.
- Run `bash scripts/validate.sh` locally to validate the marketplace and plugin contracts before trusting the repo.
- Use `npx skills add . --list --full-depth` to see what the skills CLI actually discovers versus the index.
- Study schedule-manager and weekly-report as patterns for calendar and reporting workflows rather than as installable skills, since they were removed upstream.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

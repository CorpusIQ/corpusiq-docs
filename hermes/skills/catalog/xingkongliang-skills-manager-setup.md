---
title: "Skills Manager - Desktop Skill Manager App Setup"
description: "xingkongliang/skills-manager: 0.5K combined installs across 1 listing; a desktop app that manages and syncs agent skills across 50+ coding tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xingkongliang-skills-manager-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "skill management", "desktop app", "cli"]
---

# Skills Manager - Setup Guide

**Source:** [xingkongliang/skills-manager](https://www.skills.sh/xingkongliang/skills-manager) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 8,229 stars, MIT license, main branch, last pushed 2026-12-23, single skill at skills/manage-skills/SKILL.md alongside a Tauri desktop app and Rust CLI, 389 files.
**Category:** Skill management tooling (desktop app and CLI for agent skills)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Skills Manager is a lightweight desktop app for managing, syncing, and organizing AI agent skills across 56 coding tools, including Claude Code, Codex, Cursor, Copilot, Gemini CLI, and Hermes Agent. It is built on Tauri 2 with a React front end, a Rust backend, and SQLite storage.

The single indexed skill, manage-skills, is the agent-facing layer: it lets an agent install, update, remove, deploy, and organize skills by driving the skills-manager-cli instead of writing into agent folders directly, which preserves source metadata, preset membership, and per-agent deployment state.

## Installation

The README documents npx skills add for the published skill:

```bash
npx skills add xingkongliang/skills-manager
```

The skill is a thin layer over the app, so you also need a way to run it. The desktop app installs with Homebrew on macOS:

```bash
brew install --cask skills-manager
```

Windows and Linux installers ship from the latest GitHub release (.exe, .msi, .AppImage, .deb, .rpm). Every installer bundles the CLI, and the app publishes a copy at ~/.skills-manager/bin/skills-manager-cli so agents can find it without PATH setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| manage-skills | 530 | Manage the shared agent-skill library via skills-manager-cli: install, update, remove, deploy, presets, tags, and search. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Skills Manager solves the operational problem that appears the moment an agent starts managing its own skills: direct folder edits lose source metadata, preset membership, and deployment state. The manage-skills skill routes those operations through a single CLI so installs, updates, and cross-agent deploys stay consistent.

The agent-friendly CLI is the transferable part: it has command groups for repo, agents, skills, presets, and git, a --json flag for machine-readable output, and --dry-run on deploy, undeploy, sync, remove, and adopt. Failures print structured JSON with codes such as TARGET_CONFLICT, so a caller can react programmatically instead of parsing prose.

For Hermes agents specifically, the README includes a WSL note: the Windows app cannot create symlinks inside WSL, so agents living in WSL should run the Linux CLI there, which keeps its own library and deploys with real symlinks.

## Usage

| You say | What happens |
|---|---|
| "Install this skill for Claude Code" | Loads manage-skills and installs into the central library, then deploys to the agent. |
| "Deploy react-best-practices to Codex" | Runs skills deploy with the codex agent target. |
| "What skills do I have installed globally?" | Runs skills status or skills list against the library. |
| "Update all my Git-based skills" | Runs skills check --all then skills update --all. |
| "Back up my skill library to GitHub" | Connects a private backup repository and enables versioned snapshots. |
| "Adopt the skills already in this agent's folder" | Runs skills adopt with a dry-run to preview before applying. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xingkongliang/skills-manager/main/skills/manage-skills/SKILL.md | head -12
```

After installing, confirm the CLI is reachable (skills-manager-cli skills list) or use the desktop app's Global Workspace to see the library it manages.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| manage-skills | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. Two of three scanner cells pass, with a single Snyk Warn on the manage-skills skill.

## Limitations

- Snapshot data, verified 2026-12-23: 530 combined installs across 1 indexed listing; 8,229 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The skill does nothing useful without the desktop app or CLI binary behind it.
- Backup uses a Git remote, and secrets such as API keys and tokens never leave the machine, but skills over 100 MB are excluded from backup automatically.
- The single skill is the only indexed listing, so there is no broader skill suite to sample beyond it.
- Skills over 100 MB and the SQLite metadata database are intentionally kept out of Git backups.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [pstack Skills - Portable Coding-Agent Workflows Setup](/hermes/skills/catalog/painhardcore-pstack-setup)
- [PracticalSwan Agent Skills - 253 Skill Library](/hermes/skills/catalog/practicalswan-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --dry-run on deploy, adopt, and remove before committing changes.
- Prefer --json output when scripting so failures surface as structured codes.
- Run the Linux CLI inside WSL rather than the Windows app, since only the CLI deploys with real symlinks there.
- Let the app's Library page set up agent access once, then manage per-agent installs from the card badges.
- Connect the Backup page early so versioned snapshots exist before a destructive edit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

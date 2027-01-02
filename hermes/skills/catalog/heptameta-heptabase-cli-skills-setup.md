---
title: "Heptabase CLI Skills - Knowledge Base Agent Skills Setup"
description: "heptameta/heptabase-cli-skills: 0.4K combined installs across 3 listings; Heptabase CLI skills for notes, search and release guardrails."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/heptameta-heptabase-cli-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "heptabase", "knowledge base", "notes", "cli"]
---

# Heptabase CLI Skills - Setup Guide

**Source:** [heptameta/heptabase-cli-skills](https://www.skills.sh/heptameta/heptabase-cli-skills) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 162 stars, MIT license, `main` branch, last pushed 2027-01-02, skills under `skills/heptabase-cli/SKILL.md` plus two maintenance skills under `.claude/skills/`, 25 files.
**Category:** Heptabase knowledge base (CLI search and notes, release workflow, public repository guard)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 8 Pass, 1 Warn, 0 Fail.

heptameta/heptabase-cli-skills packages agent skills for the Heptabase CLI, the local interface to the Heptabase visual note-taking and knowledge base app. The main skill (heptabase-cli) reads, creates and edits notes, journals, tags, cards and whiteboards through the running desktop app, while release and public-repo-guard are maintenance skills for the plugin repository itself.

The skill follows the Agent Skills specification, so it works with Claude Code, Codex CLI, OpenCode and other compatible agents. The skill defers detailed command rules to the CLI's own System Manual and declares the oldest CLI version it needs in frontmatter, so app updates do not force skill updates.

## Installation

Install via the Claude Code marketplace, the npx skills CLI, or by copying the skill folder for Codex:

```bash
/plugin marketplace add heptameta/heptabase-cli-skills
/plugin install heptabase@heptabase-cli-skills
```

```bash
npx skills add git@github.com:heptameta/heptabase-cli-skills.git
```

```bash
mkdir -p ~/.agents/skills
cp -R skills/heptabase-cli ~/.agents/skills/heptabase-cli
```

For OpenCode, clone the full repository into the OpenCode skills directory:

```bash
git clone https://github.com/heptameta/heptabase-cli-skills.git ~/.opencode/skills/heptabase-cli-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| heptabase-cli | 347 | Search, read, create and edit Heptabase notes, journals, tags, cards and whiteboards. |
| release | 5 | Release a new version of the skills plugin: version bump, preflight, tagging, GitHub release. |
| public-repo-guard | 5 | Scan staged changes for sensitive data before commits, pushes, PRs or releases in a public repository. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

A knowledge base is only useful if an agent can reach it, and the Heptabase CLI is the bridge: search by meaning or keyword, read and write notes and journals, process the Inbox, and drive whiteboards through the running app. For a Hermes agent supporting someone who keeps their thinking in Heptabase, this turns "what did I note about X" into a real lookup instead of a guess.

The skill is deliberately thin: it points agents at the CLI's System Manual for command detail and declares its version floor in frontmatter. That design keeps the skill stable across app updates, which matters because the Heptabase desktop app ships the CLI. The public-repo-guard skill is a useful sidecar for anyone committing to a public repository: it scans staged changes for credentials, tokens, internal URLs and personal paths before anything leaves the machine.

## Usage

| You say | What happens |
|---|---|
| "Search my Heptabase for this topic" | heptabase-cli queries the knowledge base by keyword or meaning. |
| "Create a note about this" | heptabase-cli writes the note in Hepta Markdown. |
| "Process my Inbox" | heptabase-cli works through pending Inbox items. |
| "Release the skills plugin" | release bumps versions, runs preflight and publishes the GitHub release. |
| "Check my commit before pushing" | public-repo-guard scans staged changes for sensitive or internal data. |
| "Lay out this whiteboard" | heptabase-cli organizes and visualizes the whiteboard through the desktop app. |

## Verification

Confirm the main skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/heptameta/heptabase-cli-skills/main/skills/heptabase-cli/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory. On Codex, if the desktop app is open but commands still cannot connect, check that the sandbox is not blocking localhost.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| heptabase-cli | Pass | Pass | Warn |
| release | Pass | Pass | Pass |
| public-repo-guard | Pass | Pass | Pass |

The sample covers all 3 indexed listings, with 8 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell sits in heptabase-cli (Snyk).

## Limitations

- Snapshot data, verified 2027-01-02: 357 combined installs across 3 indexed listings; 162 GitHub stars; MIT; last pushed 2027-01-02. Counts drift over time.
- The heptabase-cli skill requires the Heptabase desktop app (which ships the CLI) and an authenticated session to reach local data.
- The release and public-repo-guard skills are maintenance skills for the repository itself, not for end-user knowledge work.
- The npx install route uses the git SSH URL, which needs an SSH key configured on the machine.
- Only 1 of 3 listings carries a sampled Warn cell; the security surface of the CLI itself is not fully covered here.

## Related

- [Claude Obsidian - Self-Organizing Second Brain Setup](/hermes/skills/catalog/claude-obsidian-setup)
- [DeepPaperNote - Research Paper to Obsidian Note Skills Setup](/hermes/skills/catalog/917dhj-deeppapernote-setup)
- [Obsidian Visual Skills - Canvas, Excalidraw and Mermaid](/hermes/skills/catalog/axton-obsidian-visual-skills-setup)
- [Notion CLI - Full Notion API from the Terminal Setup](/hermes/skills/catalog/4ier-notion-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with a meaning search, not just keyword search, to surface related notes across the knowledge base.
- Keep the desktop app open with the CLI enabled so the agent can reach live data.
- On Codex, add `network_access = true` under `[sandbox_workspace_write]` if localhost calls fail.
- Use public-repo-guard before every commit in a public repository, not just before releases.
- Let the CLI's System Manual drive command detail rather than hardcoding flags in prompts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

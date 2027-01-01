---
title: "Arjun Mahishi Dotfiles - Agent Skills and CLI Setup"
description: "arjunmahishi/dotfiles: 0.4K combined installs across 10 listings; personal agent skills and CLI tooling for Jira, tmux and Playwright."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arjunmahishi-dotfiles-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "dotfiles", "cli", "jira"]
---

# Arjun Mahishi Dotfiles - Setup Guide

**Source:** [arjunmahishi/dotfiles](https://www.skills.sh/arjunmahishi/dotfiles) via skills.sh - 0.4K combined installs across 10 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 12 stars, no LICENSE file, `master` branch, last pushed 2027-01-01, agent skills under `common/agent-skills/<name>/SKILL.md` (some mirrored in `common/opencode/skills/`), 247 files.
**Category:** Developer productivity dotfiles and agent skills (Jira CLI, tmux, Playwright, observability)
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 24 Pass, 4 Warn, 2 Fail.

arjunmahishi/dotfiles is a personal dotfiles repository that also carries a set of agent skills under common/agent-skills/, covering the acli Jira CLI, Excalidraw diagrams in Obsidian, the tsq tree-sitter query tool, the pup Datadog CLI, Playwright browser automation, tmux, Tim Henson presets, blind PR review, handoff and grill-me. skills.sh indexes ten of these as installable listings.

The repository is a personal collection rather than a packaged skill suite: the README is a dotfiles setup list (brew, zsh, nvim, tmux) and there is no LICENSE file. The `master` branch and the mirroring of some skills under common/opencode/skills/ are worth noting if you plan to copy them out.

## Installation

The README is a dotfiles setup list and carries no skills install command. The skills.sh listing command is `npx skills add arjunmahishi/dotfiles`:

```bash
npx skills add arjunmahishi/dotfiles
```

Otherwise, copy individual skill folders from `common/agent-skills/` (or `common/opencode/skills/` for handoff and grill-me) into your agent's skills directory. The README's own setup installs the surrounding toolchain:

```bash
brew install tmux nvim fzf git-delta ripgrep htop jq fd wget
```

Each skill is a self-contained SKILL.md; acli-jira also carries a boards.md reference.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| acli-jira | 287 | Manage Jira tickets from the command line: search, view, create, edit, transition, assign and comment. |
| excalidraw-obsidian | 14 | Create or update Excalidraw diagrams in an Obsidian vault as .md files for the obsidian-excalidraw-plugin. |
| tsq | 13 | Extract structured code information with tree-sitter queries, symbols, outlines and references. |
| pup | 12 | Query Datadog metrics and logs from the command line. |
| playwright-cli | 8 | Automate browser interactions for testing, form filling, screenshots and data extraction. |
| tmux | 7 | Manage tmux sessions, windows and panes via the tmux CLI. |
| tim-henson-presets | 5 | Generate Archetype Tim Henson X preset files from parameter overrides. |
| handoff | 2 | Compact the current conversation into a handoff document for another agent. |
| grill-me | 2 | Interview the user relentlessly about a plan or design until reaching shared understanding. |
| blind-pr-review | 2 | Review a GitHub pull request blindly, before deciding which observations to post. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Dotfiles repos are an underrated source of agent skills: they encode the exact CLI workflows a developer actually uses daily, distilled into short SKILL.md files. This one packages a Jira CLI, a Datadog query tool, a tree-sitter query tool and Playwright browser automation, all of which are immediately useful to a Hermes agent working in a terminal.

The acli-jira skill is the standout (287 of the 352 combined installs), and it shows the pattern: a thin SKILL.md wrapping a real CLI (acli) with a boards.md reference for the workflows. The remaining skills are smaller and more personal, but the Playwright skill is a solid example of grounding browser automation with per-feature reference files (request mocking, running code, session management, storage state, tracing, video).

Because the repository is a personal dotfiles collection with no LICENSE file and a `master` branch, treat the skills as read-and-adapt rather than copy-into-production. The value is the distilled command knowledge, not a maintained package.

## Usage

| You say | What happens |
|---|---|
| "Create a Jira ticket for this bug" | Loads acli-jira and creates the ticket from the command line. |
| "Find my open Jira issues" | Loads acli-jira and lists, filters and assigns issues. |
| "Draw this as an Excalidraw diagram in Obsidian" | Loads excalidraw-obsidian and writes a compatible .md file. |
| "Fill out this web form for me" | Loads playwright-cli and drives the browser. |
| "What are the recent metrics for this service?" | Loads pup and queries Datadog. |
| "Set up a split-pane layout in tmux" | Loads tmux and manages sessions, windows and panes. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/arjunmahishi/dotfiles/master/common/agent-skills/acli-jira/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/arjunmahishi/dotfiles/master/common/agent-skills/playwright-cli/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. Note the `master` branch and the common/agent-skills/ path in every URL.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| acli-jira | Pass | Pass | Warn |
| excalidraw-obsidian | Pass | Pass | Pass |
| tsq | Pass | Pass | Pass |
| pup | Pass | Pass | Warn |
| playwright-cli | Pass | Pass | Fail |
| tmux | Pass | Pass | Fail |
| tim-henson-presets | Warn | Pass | Pass |
| handoff | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| blind-pr-review | Pass | Pass | Warn |

The sample covers 10 of 10 indexed listings, with 24 Pass, 4 Warn and 2 Fail. The two Fail cells land on playwright-cli (Snyk) and tmux (Snyk), and Warn cells on acli-jira (Snyk), pup (Snyk), tim-henson-presets (Gen Agent Trust Hub) and blind-pr-review (Snyk). Review those before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 352 combined installs across 10 indexed listings; 12 GitHub stars; no LICENSE file; last pushed 2027-01-01. Counts drift over time.
- This is a personal dotfiles repository, not a maintained skill package; there is no LICENSE file and no install guide for the skills.
- The default branch is `master`, not `main`; keep it in every raw URL and Verification snippet.
- Some skills are mirrored across common/agent-skills/ and common/opencode/skills/; handoff and grill-me only exist under opencode/skills/.
- acli-jira depends on the acli CLI being installed; the other skills assume their tools (tmux, pup, tsq, Playwright) are on the machine.

## Related

- [Atlassian aCLI Skill - Jira and Confluence Setup](/hermes/skills/catalog/peetzweg-acli-skill-setup)
- [Lufox Jira Skills - Issue, Worklog and Sprint CLI Setup](/hermes/skills/catalog/lufox-digital-jira-skill-setup)
- [Obsidian Visual Skills - Canvas, Excalidraw and Mermaid](/hermes/skills/catalog/axton-obsidian-visual-skills-setup)
- [E2E Skills - Playwright and Cypress Test Truth Setup](/hermes/skills/catalog/voidmatcha-e2e-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the individual skill folders you need from common/agent-skills/, not the whole dotfiles tree.
- Use `master` in every raw URL and Verification snippet; the repository does not use `main`.
- Install the underlying CLI (acli, tmux, pup, tsq) before relying on the skill that wraps it.
- For handoff and grill-me, pull from common/opencode/skills/; they are not under common/agent-skills/.
- Read the Playwright references (request mocking, session management, tracing) to use the skill well.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

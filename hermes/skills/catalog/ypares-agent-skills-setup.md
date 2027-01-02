---
title: "ypares Agent Skills - SearXNG, Nix and TUI Tooling Setup"
description: "ypares/agent-skills: 1.7K combined installs across 13 listings; SearXNG search, Nix, Nushell and Typst skills for coding assistants."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ypares-agent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "searxng", "nix", "nushell", "typst"]
---

# ypares Agent Skills - Setup Guide

**Source:** [ypares/agent-skills](https://www.skills.sh/ypares/agent-skills) via skills.sh - 1.7K combined installs across 13 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 32 stars, MIT license, `main` branch, last pushed 2027-01-01, one skill per top-level folder (`<skill>/SKILL.md` plus references, scripts and assets), 89 files.
**Category:** Coding-assistant skills (SearXNG search, Nix, Nushell, JJ, Typst, TUI apps, GitHub PRs, research)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 35 Pass, 4 Warn, 0 Fail.

ypares/agent-skills is a small collection of skills for AI coding assistants in the Claude skills format. The suite spans a local SearXNG web and package search, Textual terminal UIs, Typst typesetting, GitHub pull requests via the gh CLI, Jujutsu version control, Nushell usage and plugins, Nix packaging and profile management, binary document extraction, and research writing.

The repository installs as a Claude Code plugin marketplace, exposes every skill through openskills for other harnesses, and is Nix-packaged both in nix-ai-tools and as riglet modules for the rigup Agent Rig System.

## Installation

The README installs via the Claude Code plugin marketplace:

```bash
/plugin marketplace add ypares/agent-skills
/plugin
```

The second command opens a TUI to activate the plugins you want. The README carries no `npx skills add` line; for any harness that supports Agent Skills, the skills.sh listing command is:

```bash
npx skills add ypares/agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| searxng-search | 857 | Enhanced web and package repository search through a local SearXNG instance, with agent usage and category guides. |
| textual-builder | 150 | Build terminal UI apps with the Textual Python framework, including a card game starter template. |
| typst-writer | 133 | Write correct, idiomatic Typst code for document typesetting, avoiding common syntax confusion. |
| github-pr-workflow | 83 | Work with GitHub pull requests via the gh CLI, covering review comments and CI status. |
| working-with-jj | 73 | Expert guidance for the Jujutsu version control system: commands, revsets, templates and git interop. |
| cursor-agent-supervisor | 73 | Offload well-scoped tasks to sub-agents when a task should not need broad project knowledge. |
| nushell-usage | 66 | Essential patterns, idioms and gotchas for writing Nushell code and its type system. |
| read-bin-docs | 61 | Straightforward text extraction from document files, text-based PDF only for now. |
| package-npm-nix | 56 | Package npm, TypeScript and Bun CLI tools as Nix derivations. |
| jj-todo-workflow | 55 | Structured TODO commit workflow on Jujutsu with task flags and parallel task DAGs. |
| nushell-plugin-builder | 49 | Create Nushell plugins in Rust using the nu_plugin and nu_protocol crates. |
| nix-profile-manager | 47 | Manage local Nix profiles for installing tools and dependencies, including flakes and registry config. |
| research-assistant | 10 | Conduct good research and write exploitable reports regardless of source format. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Most of these skills encode niche tooling knowledge an agent otherwise guesses at: Jujutsu revsets, Nushell's type system, Nix derivations for npm packages, and Typst syntax that trips up people who know LaTeX. Having the reference loaded on demand beats the model improvising flags it half-remembers.

Several skills pair naturally. The jj-todo-workflow skill explicitly requires working-with-jj, and nushell-plugin-builder complements nushell-usage, so the suite is designed to be loaded as a set rather than one-off. The searxng-search skill is the highest-install entry and gives an agent a self-hosted, private search backend instead of an external API.

For Hermes agents, the value is a focused toolkit for the terminal-and-config side of development, with every skill MIT-licensed and carrying a clean security sample.

## Usage

| You say | What happens |
|---|---|
| "Search the web privately for this library" | Loads searxng-search and drives a local SearXNG instance for web and package search. |
| "Build a TUI dashboard in Python" | Loads textual-builder and scaffolds a Textual app from its starter template. |
| "Type-set this report in Typst" | Loads typst-writer and writes idiomatic Typst, avoiding arrays-versus-content errors. |
| "Review the open PRs on this repo" | Loads github-pr-workflow and fetches PR details, comments and CI status with gh. |
| "Rewrite my commit history cleanly" | Loads working-with-jj and applies Jujutsu revsets and templates. |
| "Plan my work as tracked TODO commits" | Loads jj-todo-workflow and manages task flags and parallel task DAGs. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ypares/agent-skills/main/searxng-search/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| searxng-search | Pass | Pass | Warn |
| textual-builder | Pass | Pass | Pass |
| typst-writer | Pass | Pass | Warn |
| github-pr-workflow | Pass | Pass | Warn |
| working-with-jj | Pass | Pass | Pass |
| cursor-agent-supervisor | Pass | Pass | Pass |
| nushell-usage | Pass | Pass | Pass |
| read-bin-docs | Pass | Pass | Pass |
| package-npm-nix | Pass | Pass | Pass |
| jj-todo-workflow | Pass | Pass | Pass |
| nushell-plugin-builder | Pass | Pass | Pass |
| nix-profile-manager | Pass | Pass | Pass |
| research-assistant | Pass | Pass | Warn |

The sample covers all 13 indexed listings, with 35 Pass, 4 Warn and 0 Fail across the three scanners. The four Warn cells are Snyk findings on searxng-search, typst-writer, github-pr-workflow and research-assistant. No Fail verdicts appear in the sample.

## Limitations

- Snapshot data, verified 2027-01-01: 1,713 combined installs across 13 indexed listings; 32 GitHub stars; MIT; last pushed 2027-01-01. Counts drift over time.
- Several skills depend on external tooling at runtime: searxng-search needs a running SearXNG instance, github-pr-workflow needs the gh CLI, and the JJ skills need Jujutsu installed.
- Install counts are concentrated in searxng-search; the other 12 listings sit at 150 installs or fewer.
- The README documents Claude Code plugin and Nix install paths but carries no plain npx skills command, so the listing command is shown separately above.

## Related

- [Linkup Agent Skills - Web Search and Research Setup](/hermes/skills/catalog/linkupplatform-skills-setup)
- [find-skills - Skill Discovery Tool for Hermes Agents](/hermes/skills/catalog/find-skills-setup)
- [Research Units Pipeline Skills - Evidence-First Setup](/hermes/skills/catalog/willoscar-research-units-pipeline-skills-setup)
- [Dangeles Claude Skills - Research Pipeline Setup](/hermes/skills/catalog/dangeles-claude-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install searxng-search alongside its reference files so category and engine-status guidance loads with the skill.
- Load working-with-jj before jj-todo-workflow; the TODO skill states the dependency outright.
- The plugin marketplace name is lowercase; GitHub is case-insensitive but Claude marketplaces are not.
- Activate only the plugins a job needs through the /plugin TUI to keep the skill list short.
- Pair package-npm-nix with nix-profile-manager when a project mixes new packages and profile-level tools.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

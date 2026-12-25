---
title: "Halo CLI - Halo CMS Terminal Skills Setup"
description: "halo-dev/cli: 0.9K combined installs across 18 listings; Halo CMS terminal skills for content, search, operations, moderation and shop."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/halo-dev-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "halo cms", "cli", "content management"]
---

# Halo CLI - Setup Guide

**Source:** [halo-dev/cli](https://www.skills.sh/halo-dev/cli) via skills.sh - 0.9K combined installs across 18 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-12-24, skills under `skills/<skill>/SKILL.md` with a routing skill, 171 files.
**Category:** Halo CMS management from the terminal (content, search, operations, moderation and shop).
**Quality Tier:** 🟡 Yellow. 18 of 18 sampled skills, 3 scanners each: 47 Pass, 7 Warn, 0 Fail.

halo-dev/cli is the command-line tool for Halo (halo.run), an open-source CMS. It ships a set of agent skills that turn the `halo` binary into natural-language workflows across content, search, operations, moderation and shop management. The root `halo-cli` skill is a router that dispatches to seven domain skills covering auth, content, search, operations, moderation and shop.

skills.sh indexes 18 listings, but the current tree carries 8 skill directories (the 8 `halo-cli-*` skills the README documents). The four `openspec-*` listings and the six non-prefixed `halo-*` listings (halo, halo-auth, halo-content, halo-operations, halo-moderation-notifications, halo-shared) have no counterpart in the current tree.

## Installation

Install the CLI globally, then add the skills:

```bash
npm install -g @halo-dev/cli
npx skills add halo-dev/cli
```

The README recommends `skills/halo-cli/SKILL.md` as the starting point after installation. Node.js 22 or later is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| halo-cli-content | 105 | Manage Halo posts, single pages, categories and tags from the terminal. |
| halo-cli | 103 | Routing skill that dispatches a request to the right Halo CLI domain skill. |
| halo-cli-search | 99 | Public site search over Halo content. |
| halo-cli-operations | 99 | Themes, plugins, attachments, backups and moments. |
| halo-cli-moderation-notifications | 99 | Comments, replies and notifications. |
| halo-cli-auth | 99 | Login, profile setup, profile switching and credential repair. |
| halo-cli-shared | 97 | Shared rules, command map, profiles, JSON output and destructive-action conventions. |
| openspec-propose | 57 | OpenSpec propose workflow; no counterpart in the current tree. |
| openspec-explore | 57 | OpenSpec explore workflow; no counterpart in the current tree. |
| openspec-archive-change | 57 | OpenSpec archive-change workflow; no counterpart in the current tree. |
| openspec-apply-change | 57 | OpenSpec apply-change workflow; no counterpart in the current tree. |
| halo-cli-shop | 8 | Halo Pro/Commercial shop: products, orders, customers, coupons and statistics. |
| halo-shared | 2 | Index-only listing with no counterpart in the current tree. |
| halo-operations | 2 | Index-only listing with no counterpart in the current tree. |
| halo-moderation-notifications | 2 | Index-only listing with no counterpart in the current tree. |
| halo-content | 2 | Index-only listing with no counterpart in the current tree. |
| halo-auth | 2 | Index-only listing with no counterpart in the current tree. |

The remaining 1 indexed listing is halo (1 install), with no counterpart in the current tree.

## Why This Matters for Hermes Agents

A Hermes agent that manages a Halo site otherwise needs to remember every subcommand, flag and profile convention each session. These skills pin that knowledge: the root skill routes by task, and each domain skill carries the command map, JSON-output convention and destructive-action rules for its area.

The shared defaults matter for safety: prefer an authenticated profile, use `--profile` when the environment matters, use `--json` for automation, and reach for `--force` only for destructive non-interactive operations. An agent loading these rules is less likely to fire a destructive command against the wrong site.

For builders, the suite is a thin, testable wrapper over a real CLI, so the skills stay close to the actual `halo --help` output and degrade to plain commands when a skill is missing.

## Usage

| You say | What happens |
|---|---|
| "List my Halo posts" | Loads halo-cli-content and runs `halo post list`. |
| "Log in to my Halo site" | Loads halo-cli-auth and walks through bearer or basic auth login. |
| "Search my public site" | Loads halo-cli-search and queries public content. |
| "Back up my Halo instance" | Loads halo-cli-operations and runs the backup command. |
| "Review pending comments" | Loads halo-cli-moderation-notifications and lists comments and replies. |
| "Check my shop orders" | Loads halo-cli-shop and lists products, orders and statistics. |

## Verification

Confirm the routing skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/halo-dev/cli/main/skills/halo-cli/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and confirm the `halo` binary is on the path with `halo --version`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| halo-cli-content | Pass | Pass | Warn |
| halo-cli | Pass | Pass | Pass |
| halo-cli-search | Pass | Pass | Warn |
| halo-cli-operations | Pass | Pass | Pass |
| halo-cli-moderation-notifications | Pass | Pass | Warn |
| halo-cli-auth | Pass | Pass | Pass |
| halo-cli-shared | Pass | Pass | Pass |
| openspec-propose | Warn | Pass | Pass |
| openspec-explore | Pass | Pass | Pass |
| openspec-archive-change | Pass | Pass | Pass |
| openspec-apply-change | Pass | Pass | Pass |
| halo-cli-shop | Pass | Pass | Warn |
| halo-shared | Pass | Pass | Pass |
| halo-operations | Pass | Pass | Warn |
| halo-moderation-notifications | Pass | Pass | Warn |
| halo-content | Pass | Pass | Pass |
| halo-auth | Pass | Pass | Pass |
| halo | Pass | Pass | Pass |

The sample covers all 18 indexed listings with 47 Pass, 7 Warn and 0 Fail across the three scanners. The seven Warn cells sit in six Snyk columns and one Gen Agent Trust Hub column (openspec-propose); no Fail verdicts are recorded.

## Limitations

- Snapshot data, verified 2026-12-25: 948 combined installs across 18 indexed listings; 31 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Only 8 of 18 indexed listings have a directory in the current tree; the four openspec-* and six non-prefixed halo-* listings are index-only.
- The README documents 8 skills while skills.sh indexes 18 listings, so the exact catalog size differs by source.
- Credentials are stored in the system keyring, not in the config file; profiles live under `~/.config/halo/config.json`.
- Requires Node.js 22 or later and an installed `halo` binary.

## Related

- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup)
- [ZSXQ Skill - Community Operations for Agents](/hermes/skills/catalog/zsxq-skill-setup)
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at `skills/halo-cli/SKILL.md`; it is the router and the fastest way to orient the agent.
- Use `--json` for automation and `--profile <name>` when more than one site is configured.
- Keep `--force` behind an explicit confirmation step for destructive operations.
- Run `halo completion bash` (or zsh) so tab completion guides both you and the agent.
- Treat the index-only listings as unverified names; install the 8 in-tree skills that the README documents.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

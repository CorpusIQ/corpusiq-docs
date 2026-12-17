---
title: "Vibe Notion - Notion Agent CLI and Bot Setup"
description: "devxoul/vibe-notion: 0.4K combined installs across 2 listings; Notion CLI for agents: session-based user identity or official API bot."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devxoul-vibe-notion-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "notion", "cli", "automation"]
---

# Vibe Notion - Setup Guide

**Source:** [devxoul/vibe-notion](https://www.skills.sh/devxoul/vibe-notion) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 64 stars, no LICENSE file (README declares MIT), `main` branch, last pushed 2026-11-19, two skills under skills/ (vibe-notion and vibe-notionbot) plus a full TypeScript CLI tree.
**Category:** Notion automation / workspace CLI for agents
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 2 Warn, 1 Fail.

devxoul/vibe-notion is a Notion automation CLI that ships two Agent Skills. vibe-notion reads the token_v2 your Notion desktop app already holds, so your agent edits, comments and searches as your logged-in account rather than as an integration bot. vibe-notionbot speaks the official Integration API (NOTION_TOKEN) for bot identities in server and CI jobs.

The split is the point: the official API is integration-scoped and bot-attributed by design, while the private-API skill inherits your session and your visibility. Both cover pages, databases, blocks, users, search and comments.

## Installation

```bash
npm install -g vibe-notion
```

This installs both the vibe-notion and vibe-notionbot CLIs. Then add the skills you need:

```bash
npx skills add devxoul/vibe-notion
```

Claude Code plugin route:

```
/plugin marketplace add devxoul/vibe-notion
/plugin install vibe-notion
```

OpenCode plugin route: add "vibe-notion" to the plugins array in opencode.jsonc. Quick start for vibe-notion is `vibe-notion workspace list --pretty`; the extracted token is stored at ~/.config/vibe-notion/credentials.json. For vibe-notionbot, export NOTION_TOKEN and run `vibe-notionbot auth status --pretty`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vibe-notion | 246 | Interact with Notion via the unofficial private API as your logged-in account: pages, databases, blocks, search, users and comments. |
| vibe-notionbot | 171 | Interact with Notion workspaces via the official Integration API for bot identities: manage pages, databases, blocks, users and comments. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

For Notion, automation is easy but acting as you is not. The Notion MCP and official API attribute writes to a bot user, require per-page sharing, and need a workspace owner to create an integration. vibe-notion sidesteps all three by inheriting the desktop session, so edits carry your name and private pages stay reachable.

For Hermes agents, the CLI-over-MCP design matters too: one command per action, loaded through a skill, keeps the tool surface small per prompt. Pick the identity that fits the job: your account for personal work, a bot for shared automation and CI.

## Usage

| You say | What happens |
|---|---|
| "Gather all context from the BUG-1234 page." | Reads the page, its comments and linked pages as your account. |
| "Search our Engineering Wiki for rate limiting." | Workspace search across everything your session can see. |
| "Query the Sprint 24 database for in-progress or blocked tasks." | Queries the database and reports matching rows. |
| "Update INFRA-42 to Done and set the completed date." | Updates the row, attributed to you. |
| "Create a meeting notes page under Team Meetings." | Creates a page under the database with the fields you named. |
| "A new user signed up. Add a row to Leads." | (vibe-notionbot) Adds the row in a server or CI context. |

## Verification

Probe both skills before installing. Each SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/devxoul/vibe-notion/main/skills/vibe-notion/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/devxoul/vibe-notion/main/skills/vibe-notionbot/SKILL.md | head -20
```

After install, run `vibe-notion workspace list --pretty` to confirm the desktop-app token was extracted, or `vibe-notionbot auth status --pretty` to confirm the Integration token.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vibe-notion | Pass | Warn | Fail |
| vibe-notionbot | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. The Fail cell is Snyk on vibe-notion, the private-API skill, which also carries Warn on Socket. vibe-notionbot carries Warn on Snyk with Pass elsewhere.

## Limitations

- Snapshot data, verified 2026-12-16: 417 combined installs across 2 indexed listings; 64 GitHub stars; no LICENSE file; last pushed 2026-11-19. Counts drift over time.
- No LICENSE file in the tree; the README declares MIT. Treat the license as ambiguous until the author clarifies.
- vibe-notion uses Notion's unofficial private API via a token_v2 extracted from the desktop app; it is not Notion-supported and can break when Notion changes internals.
- The extracted token is stored at ~/.config/vibe-notion/credentials.json; guard it like a session token (set VIBE_NOTION_CONFIG_DIR to relocate it).
- vibe-notionbot needs an Integration token and workspace-owner access to create integrations; integration-scoped pages must be explicitly shared.

## Related

- [Notion Plugin - Official Claude Code Integration Setup](/hermes/skills/catalog/notion-plugin-setup)
- [Linear CLI - Issue Tracking from the Terminal](/hermes/skills/catalog/linear-cli-setup)
- [gh-axi - Token-Efficient GitHub CLI for Agents](/hermes/skills/catalog/gh-axi-setup)
- [Apideck API Skills - 146 Connector Unified API Setup](/hermes/skills/catalog/api-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Choose the identity per job: vibe-notion for your own account, vibe-notionbot for shared automation and CI.
- --workspace-id is auto-resolved for most targeted commands; keep it for page list, database list, search and user list.
- Use --pretty for human-readable output from either CLI.
- Set VIBE_NOTION_CONFIG_DIR to move the credential file off the default path.
- Pick one skill per agent context rather than loading both, to keep the tool surface small.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

---
title: "ContentStudio Agent - Social Media CLI and Skill Setup"
description: "contentstudioio/contentstudio-agent: 0.1K combined installs across 1 listing; a CLI and skill for scheduling posts, inbox triage and social analytics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/contentstudioio-contentstudio-agent-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "scheduling", "analytics"]
---

# ContentStudio Agent - Setup Guide

**Source:** [contentstudioio/contentstudio-agent](https://www.skills.sh/contentstudioio/contentstudio-agent) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 8 stars, MIT license, main branch, last pushed 2026-12-31, root SKILL.md mirrored at skills/contentstudio/SKILL.md plus a TypeScript CLI under src/, 64 files.
**Category:** Social media management (post scheduling, inbox triage and analytics across major social platforms)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

ContentStudio Agent packages the ContentStudio social media platform as a single agent skill and a companion CLI. The skill schedules posts, manages the social inbox and pulls performance analytics across Facebook, LinkedIn, Twitter/X, Instagram, YouTube, TikTok, Pinterest, Threads, Tumblr, Bluesky and Google Business Profile through the ContentStudio public API.

The repository doubles as a plugin marketplace for Claude Code, Codex, Cursor and Grok, plus a Gemini CLI extension, and installs the hosted ContentStudio MCP server so the agent can drive a workspace through OAuth rather than a stored API key. skills.sh indexes a single listing.

## Installation

Install the skill for AI agents, or the CLI from npm:

```bash
npx skills add contentstudioio/contentstudio-agent
```

```bash
npm install -g contentstudio-cli
# or
pnpm install -g contentstudio-cli
```

As a Claude Code plugin, add the marketplace and install:

```
/plugin marketplace add contentstudioio/contentstudio-agent
/plugin install contentstudio@contentstudio-agent
```

Then run /mcp and authenticate plugin:contentstudio:contentstudio. For Codex, add the marketplace with codex plugin marketplace add contentstudioio/contentstudio-agent, then codex plugin add contentstudio@contentstudio-agent and codex mcp login contentstudio. Cursor installs the plugin from Customize, and Gemini CLI installs the extension with gemini extensions install https://github.com/contentstudioio/contentstudio-agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| contentstudio | 146 | Schedule social posts, manage the inbox and pull analytics across Facebook, LinkedIn, X, Instagram, YouTube, TikTok and more. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill turns a social media workspace into something an agent can drive deterministically: every command returns a stable JSON envelope with an ok flag, so a Hermes agent can parse results instead of scraping the dashboard. Mutating calls support a dry-run preview, which matters when the agent is publishing, deleting or approving posts and a mistake is public.

The hosted MCP server means the agent signs in through OAuth with read and write scopes rather than holding an API key, and the plugin stores no key. The CLI path keeps the same commands available to bash scripts, CI and n8n workflows, so the same skill serves both agent and automation use.

## Usage

| You say | What happens |
|---|---|
| "Schedule this post for tomorrow" | Loads contentstudio and creates the post with the chosen account and publish type. |
| "List my connected Facebook accounts" | Runs accounts:list filtered by platform and returns the account IDs. |
| "Pull a top-posts report for this week" | Runs the analytics reports and returns engagement and impressions as JSON. |
| "Reply to this customer DM" | Opens the social inbox and drafts the reply for approval. |
| "Generate an image for this post with AI" | Uses the AI image tools to create or edit media for the post. |
| "What's the best time to post?" | Loads the scheduling guidance and finds the optimal window for the account. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/contentstudioio/contentstudio-agent/main/SKILL.md | head -8
```

After installing, check the skill folder is present in the agent's skills directory (for example ~/.claude/skills/contentstudio/SKILL.md) and read its frontmatter for the trigger wording. The root SKILL.md is mirrored at skills/contentstudio/SKILL.md, and CI checks that the two stay in sync.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| contentstudio | Pass | Pass | Fail |

The sample covers the single indexed listing, with 2 Pass, 0 Warn and 1 Fail across the three scanners. The Fail cell is Snyk; Gen Agent Trust Hub and Socket both pass. Because some tools publish, delete or approve posts, review each write action before approving it.

## Limitations

- Snapshot data, verified 2026-12-30: 146 combined installs across 1 indexed listing; 8 GitHub stars; MIT; last pushed 2026-12-31. Counts drift over time.
- The pushed date (2026-12-31) is one day after the snapshot date, so the counts above may already be stale.
- The skill drives a third-party platform over HTTPS and requires a ContentStudio account and workspace; mutating tools can publish to live social accounts.
- The MCP path signs in through OAuth, while the CLI path stores an API key at ~/.config/contentstudio/config.json, so the two paths have different credential models.
- The single skill spans the whole product surface, so the agent needs clear guidance on which action to take for a given request.

## Related

- [Social Content - Multi-Platform Social Media Creation](/hermes/skills/catalog/social-setup)
- [Blacktwist Social Media Skills - 14-Skill Content Suite](/hermes/skills/catalog/blacktwist-social-media-skills-setup)
- [Charlie Hills Social Media Skills - 17-Skill Content System](/hermes/skills/catalog/charlie-hills-social-media-skills-setup)
- [Postiz Agent Skill - Social Media Scheduling CLI Setup](/hermes/skills/catalog/gitroomhq-postiz-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the dry-run flag on mutating commands so the agent previews a publish before it goes live.
- Use --json on every command so the agent parses the stable ok and data envelope instead of human-readable output.
- Authenticate once with auth:login, then verify the stored key with auth:whoami before scheduling real posts.
- Choose the OAuth MCP path when you do not want an API key persisted to disk.
- After editing the root SKILL.md, copy it to skills/contentstudio/SKILL.md so CI and the plugin marketplaces stay in sync.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

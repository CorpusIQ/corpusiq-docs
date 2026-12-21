---
title: "OmniSocials Agent Skills - Social Media Publishing Setup"
description: "omnisocials/omnisocials-agent-skills: 0.2K combined installs across 1 listing; plan, write and publish social media posts across 13 platforms."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/omnisocials-omnisocials-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "publishing", "content calendar"]
---

# OmniSocials Agent Skills - Setup Guide

**Source:** [omnisocials/omnisocials-agent-skills](https://www.skills.sh/omnisocials/omnisocials-agent-skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 32 stars, MIT license, `main` branch, last pushed 2026-12-20, skills under `skills/<name>/SKILL.md` plus a CLI, a `rakazo/` plugin and an MCP server (33 files).
**Category:** Social media publishing
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

OmniSocials Agent Skills lets an agent plan, write, schedule and publish social media posts, stories and reels across 13 platforms: Instagram, Facebook, LinkedIn (profile and company page), YouTube, TikTok, X, Pinterest, Bluesky, Threads, Mastodon, Google Business, Telegram and Discord. The repo also ships five no-credential workflow skills (brand voice, content calendar, content repurposer, analytics and launch campaign), though only the CLI-backed `omnisocials` skill is the indexed listing on skills.sh.

The indexed `omnisocials` skill drives 83 CLI commands covering the full v1 API: posts, media uploads, folders, hashtag sets, saved texts, calendar notes, comment-to-DM automations, accounts, analytics, credits, the social inbox, webhooks and approvals. An optional hosted MCP server exposes the same capabilities to agents that call tools instead of shell commands, with OAuth sign-in instead of an API key.

## Installation

Install the CLI-backed skill, then run its setup command:

```bash
npx skills add OmniSocials/omnisocials-agent-skills --skill omnisocials
```

Copy your API key from Settings > API in the OmniSocials app, then run setup from the install location (or ask your agent to set it up):

```bash
./skills/omnisocials/scripts/omnisocials.js setup
```

The CLI requires Node.js 18+ and an OmniSocials API key. To install the five workflow skills without the CLI:

```bash
npx skills add OmniSocials/omnisocials-agent-skills --skill omnisocials-brand-voice omnisocials-content-calendar omnisocials-content-repurposer omnisocials-analytics omnisocials-launch-campaign
```

For agents that call tools instead of shell commands, add the hosted MCP server in Claude Code:

```bash
claude mcp add --transport http --scope user omnisocials https://mcp.omnisocials.com
claude mcp login omnisocials
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| omnisocials | 165 | Manage social media across 13 platforms: create posts, stories and reels, upload media, read analytics, reply to the social inbox, run comment-to-DM automations and configure webhooks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Social publishing is a task where the agent's value is in the planning and voice work, but the last mile (correct per-platform payloads, media fit, scheduling, inbox replies) is pure integration detail. OmniSocials wraps that detail in a CLI with platform-specific controls, so the agent spends its context on the content rather than on remembering 13 different APIs.

The five workflow skills are a clean separation worth noting: brand voice, content calendar, repurposer, analytics and launch campaign work entirely from notes and exports with no account or credentials, while the `omnisocials` skill adds live data, approvals and publishing through the API. That lets a team use the creative skills without committing to the platform integration.

The approval and automation features matter for builders shipping to production: posts can flow through an approval workflow, and comment-to-DM automations run with per-person tracking. For a Hermes agent that posts on a user's behalf, that guardrail is the difference between a helpful assistant and an unsupervised account.

## Usage

| You say | What happens |
|---|---|
| "Create a post for Instagram and LinkedIn with this image" | `omnisocials` drafts the post and publishes it with per-platform media and options. |
| "Schedule a reel for TikTok tomorrow at 9am" | The skill schedules the reel through the calendar. |
| "How are my posts performing this week?" | The analytics commands return post-level and overview metrics. |
| "Answer my DMs and comments" | The inbox commands read and reply to the social inbox. |
| "Set up a comment-to-DM automation for this post" | The automation is created with keyword, DM message and per-person tracking. |
| "Plan three LinkedIn posts next week" | The `omnisocials-content-calendar` workflow skill plans a calendar around your constraints. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/omnisocials/omnisocials-agent-skills/main/skills/omnisocials/SKILL.md | head -12
```

After installing, run `./skills/omnisocials/scripts/omnisocials.js setup` and confirm your API key is stored, then run `accounts:list` to verify the connected accounts before scheduling anything.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| omnisocials | Pass | Pass | Fail |

The sample covers the single indexed listing: 2 Pass, 0 Warn and 1 Fail across the three scanners. The skill carries a Pass on the Gen Agent Trust Hub and on Socket, with a Fail on Snyk. The README states the plugin only calls OmniSocials services (`api.omnisocials.com/v1` with your API key and `mcp.omnisocials.com` over OAuth) and sends no telemetry, but review the CLI script before granting it publish access to live accounts.

## Limitations

- Snapshot data, verified 2026-12-21: 165 combined installs across 1 indexed listing; 32 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- Only the CLI-backed `omnisocials` skill is indexed on skills.sh; the five workflow skills (brand voice, content calendar, repurposer, analytics, launch campaign) ship in the repo but are not part of the install index.
- Live data, publishing and approvals require an OmniSocials API key (CLI) or OAuth sign-in (MCP); the workflow skills alone need no credentials but also cannot publish.
- Publishing to real accounts is an irreversible action, so the approval workflow should be enabled before granting an agent autonomous post access.
- The repo is young (32 stars), and the skills are tightly coupled to the OmniSocials service rather than a general social toolkit.

## Related

- [Social AI Team - Social Media Skills Setup](/hermes/skills/catalog/stevenflanagan1-social-ai-team-setup)
- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup)
- [Blacktwist Social Media Skills - 14-Skill Content Suite](/hermes/skills/catalog/blacktwist-social-media-skills-setup)
- [Charlie Hills Social Media Skills - 17-Skill Content System](/hermes/skills/catalog/charlie-hills-social-media-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the API key out of chat and source control; the CLI stores it in local config during setup.
- Start with a workflow skill to build the content, then pass the result to the `omnisocials` skill for publishing.
- Use the approval workflow for anything the agent will publish on a schedule without your review.
- Run `media:check` before posting to see how each channel would crop the image.
- Prefer the hosted MCP server with OAuth when the agent calls tools rather than shell commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

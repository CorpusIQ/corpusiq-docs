---
title: "Postiz Agent Skill - Social Media Scheduling CLI Setup"
description: "gitroomhq/postiz-agent: 6.9K combined installs across 1 listing; a social media scheduling CLI and skill that posts to 28+ channels."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gitroomhq-postiz-agent-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "scheduling", "posting"]
---

# Postiz Agent - Setup Guide

**Source:** [gitroomhq/postiz-agent](https://www.skills.sh/gitroomhq/postiz-agent) via skills.sh - 6.9K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 634 stars, AGPL-3.0 license (the README and LICENSE file state AGPL-3.0; GitHub reports NOASSERTION), `main` branch, last pushed 2026-12-28, one skill at skills/postiz/SKILL.md plus a TypeScript CLI in src/, 67 files.
**Category:** Social media scheduling and posting (one postiz skill driving the Postiz CLI across 28+ channels)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

gitroomhq/postiz-agent packages the Postiz Agents CLI as a skill: an agent connects to Claude, OpenClaw, Hermes Agent and other hosts to schedule social media posts across 28+ channels including X, LinkedIn, Reddit, Instagram, YouTube, TikTok, Facebook and Threads. The skill drives the `postiz` CLI, which handles media uploads, scheduling, drafts, analytics and clipping.

The repository ships a single postiz skill at skills/postiz/SKILL.md plus plugin manifests for Claude Code, Cursor, Grok Build, Gemini CLI, Qwen Code and a DeepSeek Harness bundle. The README also lists a Hermes Agent install path.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add gitroomhq/postiz-agent
```

The skill drives the `postiz` CLI for media uploads, so install and authenticate the CLI before asking an agent to post:

```bash
npm install -g postiz
postiz auth:login
```

As a Claude Code plugin, add the marketplace and install:

```text
/plugin marketplace add gitroomhq/postiz-agent
/plugin install postiz@postiz-agent
```

The repository also ships manifests for Cursor, Grok Build, Gemini CLI, Qwen Code and a DeepSeek Harness bundle. The Grok and Gemini plugins register the hosted Postiz MCP server and sign in on first use; Qwen Code installs the Claude Code marketplace directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| postiz | 6,874 | Schedule social media and chat posts to 28+ channels (X, LinkedIn, Reddit, Instagram, YouTube, TikTok and more) through the Postiz CLI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The Postiz CLI is built for agents: every command returns JSON, and the discovery workflow (list integrations, read their settings schemas, trigger provider tools, create the post) lets an agent adapt to each platform without hardcoded knowledge. A Hermes agent can schedule, draft, thread and analyze posts across channels from one authenticated CLI.

Media upload is the part that breaks: TikTok, Instagram and YouTube reject external URLs, so the CLI uploads first and returns a trusted path. The skill encodes that order (upload before posting) so the agent does not publish a post the platform will reject. Clipping turns a long video into short vertical clips with burned-in captions and a draft post per channel.

## Usage

| You say | What happens |
|---|---|
| "Schedule a LinkedIn post for tomorrow morning" | Loads the postiz skill and creates a scheduled post on the LinkedIn integration. |
| "Post this video to TikTok and YouTube" | Uploads the video first, then schedules the post on both channels with platform settings. |
| "Draft a thread for X" | Creates a draft post with comments that become the thread. |
| "Turn my long video into short clips" | Runs a clipping job and drafts one post per clip on the channels you name. |
| "How did my last post do?" | Pulls post analytics and resolves any missing provider ID first. |
| "List my connected accounts" | Enumerates integrations and groups so the agent can pick the right channel IDs. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gitroomhq/postiz-agent/main/skills/postiz/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and that `postiz auth:status` reports valid credentials before scheduling anything.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| postiz | Pass | Warn | Fail |

The sample covers 1 of 1 indexed listing, with 1 Pass, 1 Warn and 1 Fail across the three scanners. The Fail lands on Snyk and the Warn on Socket, so review the dependency tree before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 6,874 combined installs across 1 indexed listing; 634 GitHub stars; AGPL-3.0; last pushed 2026-12-28. Counts drift over time.
- GitHub reports NOASSERTION for the license while the README and LICENSE file state AGPL-3.0, so treat the AGPL-3.0 terms as the operative license.
- Posting needs authentication: OAuth2 via `postiz auth:login` or a `POSTIZ_API_KEY`; media posts require the CLI installed globally.
- Media must be uploaded before posting on most platforms; TikTok, Instagram and YouTube only accept trusted Postiz URLs.
- Only one clipping job runs at a time per account, and clipping spends subscription clipping minutes.

## Related

- [Zernio API Skill - Social Media Scheduling for Agents](/hermes/skills/catalog/zernio-dev-zernio-api-setup)
- [OmniSocials Agent Skills - Social Media Publishing Setup](/hermes/skills/catalog/omnisocials-omnisocials-agent-skills-setup)
- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup)
- [Postiz Docs - Postiz API Skill Setup](/hermes/skills/catalog/gitroomhq-postiz-docs-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Authenticate once with `postiz auth:login`, then check `postiz auth:status` before a scheduling run.
- Upload media first and reuse the returned `path`; do not pass external URLs to the post commands.
- Schedule dates are required and use ISO 8601; pass `-t draft` to stage a post before it goes out.
- Ask the agent to list integrations first so it posts to the right channel IDs rather than guessing.
- Add `--adjust` on video uploads so files are re-encoded to the platform limits before publishing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*

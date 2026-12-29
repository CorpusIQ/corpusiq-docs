---
title: "Postiz Docs - Postiz API Skill Setup"
description: "gitroomhq/postiz-docs: 0.1K combined installs across 1 listing; the Postiz skill for scheduling posts to 28+ social channels via the public API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gitroomhq-postiz-docs-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "postiz", "social media", "public api"]
---

# Postiz Docs - Setup Guide

**Source:** [gitroomhq/postiz-docs](https://www.skills.sh/gitroomhq/postiz-docs) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 56 stars, MIT license, `main` branch, last pushed 2026-12-28, the SKILL.md sits at the repository root with the rest of the tree as Mintlify docs, 278 files.
**Category:** Social media scheduling (Postiz public API for posting to 28+ channels)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

gitroomhq/postiz-docs is the official documentation repository for postiz-app, the source behind docs.postiz.com and built with Mintlify. It ships a single agent skill, postiz, as a SKILL.md at the repository root that documents the Postiz public API for scheduling social media and chat posts to 28+ channels, including X, LinkedIn, Reddit, Instagram, Facebook Page, Threads, YouTube, TikTok, Discord, Slack, Telegram, Bluesky, Mastodon and more.

The SKILL.md is a tool-style skill: it requires a POSTIZ_API_KEY environment variable and walks through the API endpoints for listing channels, finding the next available slot, uploading media and reading the post list. The rest of the repository is the documentation site itself, covering cloud, self-hosting, CLI, MCP and the public API.

## Installation

The GitHub README documents the docs repository itself and carries no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add gitroomhq/postiz-docs
```

The skill needs an API key before it is useful. Get one from platform.postiz.com under Settings, then reveal and export it:

```bash
export POSTIZ_API_KEY="your-api-key"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| postiz | 118 | Scheduling social media and chat posts to 28+ channels via the Postiz public API. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Social scheduling has a hundred little gotchas per channel, from API scopes to the exact shape of a media upload. A single skill that documents the Postiz public API gives an agent a stable path to post, clip and manage content across 28+ channels without improvising endpoint calls.

For a Hermes agent, the value is that the skill is a typed tool contract: it names the endpoints, the auth header and the environment variable, so an agent asked to schedule a post can do the right calls instead of guessing at a vendor API. The parent docs repo adds the deeper reference for per-provider setup when the API is not enough.

The single listing also keeps routing trivial: any request to schedule or manage posts on Postiz maps to this one skill, and its description is written for exactly that trigger.

## Usage

| You say | What happens |
|---|---|
| "Schedule a post to LinkedIn for tomorrow" | Loads postiz and uses the public API to create the scheduled post. |
| "Which channels are connected" | Loads postiz and lists integrations from the public API. |
| "Find the next open slot for this channel" | Loads postiz and queries the find-slot endpoint. |
| "Upload this image for a post" | Loads postiz and uploads the file through the upload endpoint. |
| "List my scheduled posts for this week" | Loads postiz and reads the posts endpoint with a date range. |

## Verification

Confirm the skill file exists at the repository root on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gitroomhq/postiz-docs/main/SKILL.md | head -12
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| postiz | Warn | Warn | Pass |

The single indexed listing was sampled, with 1 Pass and 2 Warn across the three scanners and no Fail. The two Warn cells sit on the Gen Agent Trust Hub and Socket columns, while Snyk reads Pass. Re-check the skills.sh page for postiz before relying on it, and treat the API key as a secret.

## Limitations

- Snapshot data, verified 2026-12-28: 118 combined installs across 1 indexed listing; 56 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- The repository is documentation, not a skills repo; the single SKILL.md sits at the root and the rest of the tree is Mintlify docs.
- The skill requires a POSTIZ_API_KEY from platform.postiz.com; it does nothing without one.
- The SKILL.md covers the public API; self-hosted configuration lives in the docs tree, not in the skill.
- The docs repo enforces its own writing rules (no em dashes, prefix-to-tab matching) that apply to the site, not to the skill.

## Related

- [Postiz Agent Skill - Social Media Scheduling CLI Setup](/hermes/skills/catalog/gitroomhq-postiz-agent-setup)
- [Zernio API Skill - Social Media Scheduling for Agents](/hermes/skills/catalog/zernio-dev-zernio-api-setup)
- [OmniSocials Agent Skills - Social Media Publishing Setup](/hermes/skills/catalog/omnisocials-omnisocials-agent-skills-setup)
- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set POSTIZ_API_KEY before invoking the skill; every endpoint call needs it in the header.
- Ask for the API action, not the skill name, and let the description trigger the right calls.
- Use the docs repo's per-provider pages for channel-specific setup that the skill does not cover.
- Never commit the API key; the skill expects it as an environment variable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
